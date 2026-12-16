# 从想法到试样 · Idea to Pilot

**内部试用版 [v0.2.1-rc.1](https://github.com/a305052167-beep/idea-to-pilot/releases/tag/v0.2.1-rc.1)**　给一句还没想清楚的话，先判断是否值得投入，再看用什么办法最容易验证。需要时请 Agent 做一份小样，换个例子检验它能否复用。

可以拿一封询盘、一份流程说明、一张校样、一段视频或几行脱敏记录开始。不用先选岗位、学提示词或开通业务系统。

## 先看一个例子

> 客户采购量很大，想让我们拍一条铰链测试视频。要占用几天排期，值得接吗？

先看客户打算拿它做什么决定，是否已约定交付，以及现成证据能不能满足要求。若只是想看懂动作，旧片加标注也许就够。若验收要求真实测试，先确认同型号的实测记录。若是独家宣传，可比较增量贡献、收费、复用条件和被挤掉的工作。**暂缓定制也是有效结论。**

这一点来自第一性原理。先找出决定成败的事实，用最少投入检验它。要看的是玩家会不会再玩、新人能否选对文件、客户能否完成选型。遇到纯视觉诉求，就直接用视觉小样判断。

[投入判断卡](skills/idea-to-pilot/assets/value-card.md) · [视频取舍与试算](skills/idea-to-pilot/references/value.md) · [九个行业案例](skills/idea-to-pilot/references/cases.md) · [开源技能选录](skills/idea-to-pilot/references/catalog.md)

技能选录只收 GitHub 来源仓库达到 100 星的外部技能。2026-12-15 共选 11 个仓库、36 项条目，22 项另列 skills.sh 的单项安装显示值。星数属于仓库。选录中有 5 项收在完整 pstack 中，2 项为 Matt Pocock 的访谈入口与方法，其余 29 项提供定版链接，均不额外安装。

## 直播提到的资源在哪

[逐项看原片时间与对应文件](skills/idea-to-pilot/references/stream-kit.md) · [全部 63 项中文索引](skills/idea-to-pilot/references/pstack-index.md) · [下载 pstack 完整原包](skills/idea-to-pilot/assets/pstack-0.15.51.zip)

- **Lauren 的原包**　录像中打开的 pstack 目录为 0.15.51。完整打包了 643 个文件，含 60 个主技能和 3 个配套技能。安装本包后，助手可以直接读各项说明。通常只需说“先用 reframe 和 sharpen 改写，等我看过再动手”。
- **Thariq 的演示**　保留两个作者原帖和直播定位。没有找到作者公开分发的这两件工具源码。我们另写了[离线对照台](skills/idea-to-pilot/assets/workspace.html)，支持同屏比较、同步查看两段视频、定位反馈并导出给下一轮。下载后在浏览器打开，详见[使用说明](skills/idea-to-pilot/references/workspace.md)。
- **自己的方法**　可用[一次试用记录](skills/idea-to-pilot/assets/session.md)留下词汇例子、可调参数和反复纠正的做法。投入判断、岗位案例和对照台是本包扩展。

## 在办公室安装或试用

用能读取此私有仓库的账号登录 GitHub。在有仓库读取权限的 Codex 中发送下面这句话。

> 请用 $skill-installer 通过 Git 方式安装 https://github.com/a305052167-beep/idea-to-pilot/tree/v0.2.1-rc.1/skills/idea-to-pilot 。只安装这个技能，已有同名版本时先比较并保留个人修改，不自动覆盖。装好后告诉我版本和怎么试。

也可以从 [本版下载页](https://github.com/a305052167-beep/idea-to-pilot/releases/tag/v0.2.1-rc.1) 获取单技能包，核对摘要后解压到独立目录。在能读取本地文件的空白对话中指定解压目录里的 [SKILL.md](skills/idea-to-pilot/SKILL.md) 即可试用。手动指定入口能试工作流程，无法检验工具能否自动选中它。

> 请在本次对话中按我指定的候选目录里的 SKILL.md 处理下面的需求，按需阅读同一目录的资料。不安装、不改设置、不执行第三方脚本。

### 试用包和原包怎样区分

- 发布页的单技能包文件名为 `idea-to-pilot-v0.2.1-rc.1.zip`。同名 `.zip.sha256` 文件放在压缩包旁。对外提供前，由维护者通过获准的独立渠道确认版本和摘要。只比对同一来源的两个文件，只能帮助发现传输损坏。
- 在 Windows 的压缩包所在目录，用普通 PowerShell 运行 `Get-FileHash -Algorithm SHA256 -LiteralPath '.\idea-to-pilot-v0.2.1-rc.1.zip'`，将 Hash 一栏与可信摘要逐字核对，大小写不影响结果。文件名或摘要不匹配时先停下核实。
- `assets/pstack-0.15.51.zip` 是内层原件。安装时保留其压缩状态。日常只使用一个主入口，无需执行其中的脚本。包里没有账号、额度或业务系统访问权限。
- 需要核对已发布的旧版时，在 [v0.2.0 发布页](https://github.com/a305052167-beep/idea-to-pilot/releases/tag/v0.2.0) 读取完整单技能包摘要，或选附件 `idea-to-pilot-v0.2.0.zip.sha256`。不要拿内层原包或 GitHub 自动生成的源代码包作比较。

### 团队分发建议

个人私库目前用于维护。小范围试用时，建议通过获准的内部只读位置提供单技能包和版本说明，无需邀请试用者成为源码协作者。待公司选定长期发布渠道后再提供一键安装链接。没有明确数据使用范围时只用虚构材料。实际安装、升级或回退需保留同名旧版，不自动覆盖。

## 第一次试用

想法还很模糊时，先用这一句。

> $idea-to-pilot 我想给客户做一套特别好的产品资料，但不知道从哪里入手。先帮我理清目标，能一起问的关键问题可以一起问。

技能会把能独立回答的问题放在同一轮，比如用途、已有材料和交期。需要前一个答案才能判断的细节留到下一轮。只答一部分也可以，方向已明确就继续。可查看[分轮提问示例](skills/idea-to-pilot/references/questions.md)。

已经知道问题时，可以直接提出本轮要的结果。

> $idea-to-pilot 新人常拿错资料版本。先帮我判断问题可能在哪，给一个今天就能试的办法。只看方案，不动系统。

如果建议值得验证，下一轮可以这样继续。

> 就用刚才的方案，拿一条正常的和一条版本有冲突的虚构记录，做一份能直接试的样稿。告诉我哪里需要人判断。

同事也可以直接说“这段我没看懂”“保留上一版的标题，换一套图”“这个例外你没算”。反馈越能定位到具体位置，下一版越容易核对。

## 免安装起步

把下面一段和你的想法一起交给任何能理解文本的助手。这里只包含简化方法。

> 帮我把口头想法整理成一个可以验证的方案。只想听想法时，先给不同方向。已明确要做的事情，直接在授权范围内完成。只有分歧会改变交付时，把能独立回答的关键问题编号一起问，给出建议。依赖前面答案的问题留到下一轮，方向已清楚就往下做。明确后判断要改变谁的什么决定、不做的后果、既有约定和更便宜的替代。大投入时考虑增量价值、机会成本和是否值得做。优先看我给的材料，再按需要找可核对的参考，说明它改变了哪个决定。若值得继续且还在选方向，推荐最省力的一次尝试，告诉我第一版能看到什么、如何判断有用、再换一个案例要改什么。分开写已知、推测和待验证内容。只要方案时到此为止，要求草稿、小样或成品时按约定交付。不要擅自接入系统、改正式数据或发给他人。

## 从自己的难题开始

| 你可能这样说 | 可以先看什么 | 示例 |
|---|---|---|
| 客户只说要便宜一点，怎么回才有用？ | 客户草稿与内部核对项 | [外贸与财务](skills/idea-to-pilot/references/commercial.md) |
| 这笔收款差在哪里？ | 按币种列出的待核差异 | [试算例子](skills/idea-to-pilot/references/commercial.md) |
| 每次领资料都有人问，新人也容易拿错 | 办事指引、版本判断练习或状态卡 | [行政与人力](skills/idea-to-pilot/references/people.md) |
| 想把卖点讲清楚，先看海报、包装还是视频？ | 一页、一面或一个关键镜头 | [设计与多媒体](skills/idea-to-pilot/references/creative.md) |
| 这份模型是为了验证装配还是做展示？ | 关键配合或关键视图 | [工业和影视建模](skills/idea-to-pilot/references/creative.md) |
| 报表数字不一致，或者大家反复问进度 | 同一条记录的两种算法或一个异常流程 | [数据与系统](skills/idea-to-pilot/references/systems.md) |
| 同一个新品需要业务、产品和设计一起确认 | 一份共同样稿，标出谁确认什么 | [跨岗实例](skills/idea-to-pilot/references/collaboration.md) |

以上是选用思路，实际分工与系统设置以业务现场为准。跨项目记录放在各自获准的工作区，避免将客户、员工或财务材料提交到这个技能仓库。

## 给维护者

在仓库根目录用 Python 3.9 或更新版运行 `py -X utf8 .\tools\verify_pstack.py`，无需管理员权限或网络。它从 ZIP 中的原始路径、文件模式与内容重新计算 Git 目录指纹，并核对清单和 63 个阅读入口。脚本只读，不解压或执行第三方内容。输出 `OK` 表示与本次固定版本的目录一致，不代表每个上游工具都能在当前电脑运行。

- [内部试用建议](PILOT.md) · [总控指令](skills/idea-to-pilot/SKILL.md) · [方法与第三方许可](skills/idea-to-pilot/NOTICE.md)
- 当前为个人私有仓库。按 [GitHub 个人仓库权限说明](https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository)，受邀协作者会有写权限。若团队主要需要只读安装，可评估受控文件下载，或使用能区分[只读与写入角色的组织仓库](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization)。
- 试用期间以固定版本分发。升级先对比已安装版，保留本地修改。需要回退时，将新版本文件夹移出技能搜索目录并恢复之前保留的版本，勿同时启用两个同名副本。项目稿单独保存。
