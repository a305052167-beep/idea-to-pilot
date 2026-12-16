# 核对随附的参考资料

更新第三方资料时，在仓库根目录用 Python 3.9 或更高版本运行以下命令。日常使用技能无需运行。

```powershell
py -X utf8 .\tools\verify_pstack.py
```

脚本离线读取 [pstack 存档](../skills/idea-to-pilot/assets/pstack-0.15.51.zip)，核对其中的文件、目录结构、许可、[清单](../skills/idea-to-pilot/assets/pstack-inventory.json)及[阅读索引](../skills/idea-to-pilot/references/pstack-index.md)。它不会将存档解压到磁盘或运行里面的代码。

输出 `OK` 表示所检查的内容与固定版本一致。这个检查不涉及安装效果或第三方脚本的运行安全。来源和许可见 [NOTICE.md](../skills/idea-to-pilot/NOTICE.md)。
