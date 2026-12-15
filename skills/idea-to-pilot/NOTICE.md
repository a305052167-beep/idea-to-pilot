# 方法来源与使用范围

本包为内部研究、讨论与试用整理。岗位、角色、代号和业务样例用于启发讨论，不代表已批准的制度或实际系统配置。原创内容的公开许可尚未确定，现阶段请在获准范围内使用。第三方材料保留各自许可。

## Lauren Tan · pstack

[直播 80:35](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4835) 的 GitHub 目录显示提交短号 aa9d1df。对应的[上游提交](https://github.com/cursor/plugins/commit/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb)和下列固定版本的 pstack 子目录 Git 树均为 `defc4895e1ba72b7192d051a9560ee9d0c6ad363`。

- [完整原包](assets/pstack-0.15.51.zip)保留 pstack/ 的 643 个文件、原路径、文件内容和 Git 文件模式，含说明、图片、脚本、测试材料、2 份助手定义和 Benny 自动化模板。版本来自 [.cursor-plugin/plugin.json](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/.cursor-plugin/plugin.json)。原包是按目录生成的存档，不含作者 Git 历史或仓库内其他插件。
- [中文索引](references/pstack-index.md)可直接访问 60 个主技能和 3 个配套技能。为避免自动注册同名技能，105 份可读副本中将 SKILL.md 命名为 guide.md，部分 Markdown 目标路径随之调整。脚本和可执行示例只保留在原包。未执行或逐项审计所有上游程序。
- [逐文件清单](assets/pstack-inventory.json)记录原始 Git 对象、文件模式、SHA256 及阅读副本路径。压缩包的 SHA256 是 `ccb279a631cb3753d99aaa1f7018a2e5ed20d500371bf8b70b365adc03ff6db5`。原包可离线检查。只有当前主技能作为使用入口，第三方依赖与服务没有自动配置。

沿用旧版的以下四个直接入口，来自 [cursor/plugins 的 pstack](https://github.com/cursor/plugins/tree/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack)，固定版本 `f99500fad55ea7f3fd1e54fc392364c0762321bc`。文件改用普通参考文件名，正文及原文件头随附，安装时只注册主技能。

| 包内 | 上游 | 适合何时读 |
|---|---|---|
| [reframe.md](references/reframe.md) | [reframe/SKILL.md](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/reframe/SKILL.md) | 感觉难以描述，想学习专业词和邻近领域的解法 |
| [sharpen.md](references/sharpen.md) | [sharpen/SKILL.md](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/sharpen/SKILL.md) | 想完善原材料、工作方法和判断标准 |
| [attack-the-premise.md](references/attack-the-premise.md) | [principle-attack-the-premise](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/principle-attack-the-premise/SKILL.md) | 多次改动还不奏效，检查共同假设 |
| [experience-first.md](references/experience-first.md) | [principle-experience-first](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/principle-experience-first/SKILL.md) | 权衡核心体验与额外功能 |

Copyright (c) 2026 Lauren Tan。保留了 [MIT 许可全文](references/pstack-LICENSE.txt)和[上游许可入口](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/LICENSE)。主流程借鉴了这些材料并做了中文适配。前两项在演示里使用过，后两项由本包另行选取。投入判断与演算是本包的应用示例。参考原文中的命令名称沿用上游写法。

研究并行探索可查阅 [swarm 本地副本](references/pstack/skills/swarm/guide.md)。能否实际调度多个助手取决于使用工具及授权。

## Matt Pocock · 分轮澄清

选用 [mattpocock/skills 固定版本](https://github.com/mattpocock/skills/tree/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity)。能独立回答的关键问题可以同轮提出，取决于其他答案的问题留到下一轮。[中文问法](references/questions.md)可独立使用。原文中的工具调用和访谈结束条件按本包的主技能与用户授权调整。

- [原始入口](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grill-me/SKILL.md) 对应 [grill-me.md](references/grill-me.md)。
- [实际访谈方法](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grilling/SKILL.md) 对应 [grilling.md](references/grilling.md)。
- Copyright (c) 2026 Matt Pocock。[随附 MIT 许可](references/matt-LICENSE.txt) · [上游许可](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/LICENSE)。

## Thariq · 工作区思路

参考 [Thariq 对协作工作区的公开讨论](https://x.com/trq212/status/2122438326431154210)，以及 [访谈里关于录屏、项目记录与可视化协作的片段](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4406)。

可分别查看 [Thariq 的动画编辑器演示](https://x.com/trq212/status/2105849295580889208)与[角色画布演示](https://x.com/trq212/status/2122438328079524159)。参考作品 Afterlight 来自 [Thomas Ricouard](https://x.com/Dimillian/status/2131676819099361417)。以上为原始公开链接，不再分发演示媒体、著作素材或私人工程。网络、地区和账号可能影响访问，直播时间点备查见[资源对照](references/stream-kit.md)。

本包用自己编写的[离线对照台](assets/workspace.html)、[反馈板](assets/review-board.md)与[项目记录](assets/project-note.md)实践“把候选方案放到一起、指着样稿反馈、保留决定”的想法。未包含其私人工具、账号、源码、演示媒体或任何模型额度。没有假定作者为本包背书。
