# 从想法到试样 · Idea to Pilot

**内部试用版 0.2.0**　给一句还没想清楚的话，先判断是否值得投入，再看用什么办法最容易验证。需要时请 Agent 做一份小样，换个例子检验它能否复用。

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

## 在办公室安装

用有此私有仓库访问权限的账号登录，在能读取 GitHub 的 Codex 中发送下面这句话。链接固定到本次试用版本。

> 请用 $skill-installer 通过 Git 方式安装 https://github.com/a305052167-beep/idea-to-pilot/tree/v0.2.0/skills/idea-to-pilot 。只安装这个技能，已有同名版本时先比较，不覆盖。装好后告诉我版本和怎么试。

[直接打开技能目录](https://github.com/a305052167-beep/idea-to-pilot/tree/v0.2.0/skills/idea-to-pilot) · [本版下载页](https://github.com/a305052167-beep/idea-to-pilot/releases/tag/v0.2.0) · [Codex 技能说明](https://developers.openai.com/codex/skills/)

- 只安装一个 `idea-to-pilot`。包内有阅读材料、离线网页和 pstack 原包。安装无需运行仓库脚本或解开内层原包，无需另外装 pstack。原包包含第三方脚本和配置，默认不启用。技能本身不接管账号，没有自带 API、额度或数据访问权限。
- 能看到网页不代表本机安装工具已有读取权限。私库读取失败时，先核对当前账号和仓库授权。Git 已获授权时可让安装器改用 Git 模式。不要把访问令牌、验证码或密码发到聊天中。
- 新对话里输入 `$idea-to-pilot`。若未出现，检查是否装在当前用户对应的技能目录，必要时重启 Codex。
- 其他支持 [Agent Skills](https://agentskills.io/specification) 的工具可以按各自的说明导入同一文件夹。安装方式和调用语法可能不同。本版的安装验证针对 Codex。

### 同事没有 GitHub 权限时

经允许后，可在受控的内部渠道提供发布附件 `idea-to-pilot-v0.2.0.zip`。这是单技能包，和 GitHub 自动生成的完整源码压缩包不同。把压缩包和可信的 SHA256 校验值给本地 Agent，附上下面这段话。

> 这是内部提供的技能包。请先核对 SHA256 和目录内容，再按本机 Agent 的规范安装里面的 idea-to-pilot 文件夹。保留现有同名目录，不运行额外脚本，不修改业务系统。若当前环境不支持安装，直接阅读 SKILL.md 并按需参考随包资料，用本次对话试用。

校验不符或包内出现未说明的脚本时停止。若只能聊天，可先尝试[免安装起步](#免安装起步)。没有获准处理内部材料的环境只用虚构例子。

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

> 帮我把口头想法整理成一个可以验证的方案。方向不清时，把能独立回答的关键问题编号一起问，给出建议。依赖前面答案的问题留到下一轮，方向已清楚就往下做。明确后判断要改变谁的什么决定、不做的后果、既有约定和更便宜的替代。大投入时考虑增量价值、机会成本和是否值得做。优先看我给的材料，再按需要找可核对的参考，说明它改变了哪个决定。若值得继续，推荐最省力的一次尝试，告诉我第一版能看到什么、如何判断有用、再换一个案例要改什么。分开写已知、推测和待验证内容。只要方案时到此为止，要求试做时再给可用小样。不要擅自接入系统、改正式数据或发给他人。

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
