"""Offline audit for the pstack snapshot. Reads files only, never extracts or runs them."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

# Git tree for cursor/plugins/pstack at the public commit shown on the stream.
TREE = "defc4895e1ba72b7192d051a9560ee9d0c6ad363"
PATH_COMMIT = "aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb"
ARCHIVE = "assets/pstack-0.15.51.zip"


def require(condition, note):
    if not condition:
        raise ValueError(note)


def git_id(kind, content):
    header = ("%s %d\0" % (kind, len(content))).encode("ascii")
    return hashlib.sha1(header + content).digest()


def tree_id(node):
    parts = []
    # Git sorts a directory as if its name had a trailing slash.
    for name in sorted(node, key=lambda n: (n + ("/" if isinstance(node[n], dict) else "")).encode()):
        item = node[name]
        mode, digest = ("40000", tree_id(item)) if isinstance(item, dict) else item
        parts.append(mode.encode() + b" " + name.encode() + b"\0" + digest)
    return git_id("tree", b"".join(parts))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(root):
    manifest = json.loads((root / "assets/pstack-inventory.json").read_text("utf-8"))
    require((manifest["git_tree"], manifest["path_commit"], manifest["archive"]) ==
            (TREE, PATH_COMMIT, ARCHIVE), "Unexpected snapshot")
    require(manifest["version"] == "0.15.51", "Wrong version")
    package = root / ARCHIVE
    require(sha(package.read_bytes()) == manifest["sha256"], "ZIP SHA256 mismatch")
    files = manifest["files"]
    expected = {"pstack/" + item["path"]: item for item in files}
    require(len(expected) == len(files) == 643, "Unexpected or duplicate manifest paths")
    tree, readers, entries = {}, set(), {}
    index = (root / "references/pstack-index.md").read_text("utf-8")
    with zipfile.ZipFile(package) as z:
        require(len(z.namelist()) == len(expected) and set(z.namelist()) == set(expected),
                "Archive differs from inventory")
        require(sum(k.file_size for k in z.infolist()) == 6598249, "Unexpected content size")
        for item in z.infolist():
            row = expected[item.filename]
            name = row["path"]
            require(re.fullmatch(r"[a-zA-Z0-9_./-]+", name) and
                    not any(x in ("", ".", "..") for x in name.split("/")), name)
            mode = "%o" % (item.external_attr >> 16)
            require(mode == row["mode"] and mode in ("100644", "100755"), "Mode " + name)
            data = z.read(item)
            oid = git_id("blob", data)
            require(len(data) == row["size"] and sha(data) == row["sha256"] and
                    oid.hex() == row["blob"], "Content " + name)
            parent = tree
            *dirs, leaf = name.split("/")
            for d in dirs:
                parent = parent.setdefault(d, {})
            parent[leaf] = (mode, oid)
            if "reader" in row:
                path = row["reader"]
                target = (root / path).resolve()
                require(target.is_relative_to((root / "references/pstack").resolve()) and
                        path not in readers and target.suffix in (".md", ".tsv"), path)
                rendered = target.read_bytes()
                require(sha(rendered) == row["reader_sha256"], "Reader digest " + name)
                # Reader copies change local Markdown link destinations only.
                def body(raw):
                    return re.sub(rb"\]\([^()\n]+\)", b"]()", raw)
                require(body(data) == body(rendered), "Reader content " + name)
                readers.add(path)
            if name.endswith("/SKILL.md"):
                entry = PurePosixPath(name).parent.name
                path = "references/pstack/" + name[:-8] + "guide.md"
                require(row.get("reader") == path and "(" + path[11:] + ")" in index, "Index " + name)
                entries[entry] = name
        require(tree_id(tree).hex() == TREE, "Git tree mismatch")
        require(z.read("pstack/LICENSE") == (root / "references/pstack-LICENSE.txt").read_bytes(),
                "License differs")
        for short, original in (("reframe", "reframe"), ("sharpen", "sharpen"),
                                ("experience-first", "principle-experience-first"),
                                ("attack-the-premise", "principle-attack-the-premise")):
            require((root / ("references/" + short + ".md")).read_bytes() ==
                    z.read("pstack/skills/" + original + "/SKILL.md"), "Main reference " + short)
    main = sum(p.startswith("skills/") for p in entries.values())
    extra = sum(p.startswith("automations/benny/skills/") for p in entries.values())
    require((main, extra) == (manifest["skills"], manifest["automation_skills"]) == (60, 3),
            "Unexpected skills count")
    require(len(readers) == 105 and
            {p.relative_to(root).as_posix() for p in (root / "references/pstack").rglob("*")
             if p.is_file()} == readers, "Offline reference set differs")
    print("OK | %s | %s files | %s + %s skills | %s readable files" %
          (TREE, len(files), main, extra, len(readers)))


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("skill", type=Path, nargs="?",
                     default=Path(__file__).resolve().parents[1] / "skills/idea-to-pilot")
    verify(arg.parse_args().skill.resolve())
