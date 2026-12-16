# 从直播原片核对到能自己动手试

沿用用户提供的 [B 站剪辑](https://www.bilibili.com/video/BV1TnCXzQE5G/) 的时间。引用的分钟数可以超过 60。以画面能确认的操作为主，发言用中文概括。以下将实际发出的资源、口头建议和我们自己的补充拆开。无须观看整场直播才能使用。

## 实际展示与交付

| 时间与发言人 | 能确认的事 | 怎么找到或使用 |
|---|---|---|
| [19:14 Lauren](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=1154) | xQc 先找到视觉案例。Lauren 建议把截图和画面对应的网页一起交给助手。画面显示 Thomas Ricouard 的帖子。 | [作者原帖](https://x.com/Dimillian/status/2131676819099361417) · [Afterlight 网页](https://afterlight-piscine-des-ormes.openai.chatgpt.site/)。这是浏览器演示。没有证据表明对方提供了可分发的 UE 工程、源码包或资产许可。 |
| [39:58 Lauren](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=2398) → [48:02 xQc](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=2882) | Lauren 说已发私信。xQc 在输入框粘贴了 GitHub 的 pstack/skills 目录链接、一起使用 reframe 和 sharpen 的要求及原话占位符。 | [画面中的公开目录](https://github.com/cursor/plugins/tree/main/pstack/skills) · [reframe](reframe.md) · [sharpen](sharpen.md)。下方有可以直接换原话使用的中文写法。没有声称拿到了私信全文。 |
| [51:52 Lauren](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=3112) | 先看改写是否保留原意。镜头能看到助手准备读取这两项技能。 | 先看改写时到确认点停下。若已经明确授权打样，按原任务范围继续。 |
| [75:39 Thariq](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4539) | 展示自制动画编辑器，对照两种动作，在时间轴上观察差异。 | [本人演示一](https://x.com/trq212/status/2105849295580889208) · [本包自制的对照台](../assets/workspace.html)。用自己的两个短片试同步定位、变速和按时间批注。 |
| [76:30 Thariq](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4590) | 展示角色方案、分镜与评论画布，可以选方向、指出局部问题。 | [本人演示二](https://x.com/trq212/status/2122438328079524159) · [协作思路](https://x.com/trq212/status/2122438326431154210) · [手工反馈板](../assets/review-board.md)。截至核对时未找到这两件自制工具由作者发布的源码包或再分发许可。 |
| [79:51 Thariq](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4791) → [80:35 xQc](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4835) | Thariq 推荐 Lauren 的整套 pstack，举了记录工作和教学的例子。xQc 打开目录。不能据此认定现场已安装全部插件。 | [整包原件](../assets/pstack-0.15.51.zip) · [全部中文索引](pstack-index.md) · [show-me-your-work](pstack/skills/show-me-your-work/guide.md) · [teach](pstack/skills/teach/guide.md)。 |

## 可以直接发给 Agent 的中文写法

> 用 $idea-to-pilot，按直播里 Lauren 的组合处理下面的原话。依次借用 reframe 和 sharpen 的做法。先分清它可能指的不同问题，再用专业人士能执行的描述改写，原目标、硬限制和我想保留的部分不要丢。补上最原始的资料、做法、验证依据。先给我看改写稿，别动项目。我的原话是「在这里贴上描述」。

把最后一句换成你的想法。上例明确要求先看改写稿，所以停在那里。如果用户已经要求试做，方向和范围清楚就继续。若要求完整方法，按授权查证术语出处和跨领域例子，查不到就列缺口。只需日常简版时，优先保留能改变做法的少数词。用户已经给了足够信息，就不必再问同一件事。

> 用 $idea-to-pilot，按刚才确认的目标做一次最小试验。先给结论和理由。只有存在真实取舍时才比较版本。列出哪些观察会推翻建议，保留一条修改记录和可以复查的证据。

## 现场教的做法，逐项接进工作流

| 什么时候用 | 当时的建议 | 在其他岗位怎么用 |
|---|---|---|
| 想得到效果但不知道词 | [02:10](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=130) 先做带例子的词汇对照 | 按[用例模板](../assets/session.md)收集原话、可能含义、正反例、区别和出处。让用户从例子里选，避免拿猜测当结论。 |
| 一直优化表面 | [22:48](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=1368) 先验证好玩的部分，[24:10](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=1450) 分开探索视觉和操作 | 先看游戏是否想再玩、包装能否分清型号、流程能否少一次误报。再做[投入判断](value.md)。若目标本身是质感，就直接测质感。 |
| 需要他人协作 | [38:39](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=2319) 可以让不同人分块贡献，由负责人审核取舍 | 用[共同样稿](collaboration.md)注明每人负责哪份证据、谁决定合并。直播里谈到公开协作，本包不会替人公开内部项目。 |
| 一次改动等待太久 | [72:09](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4329) 为试验留一个可调面板，F5 是举例 | 让 Agent 把最影响结果的参数外露，给初值、范围、单位和恢复办法。一次只动一个参数，检查差异。对照台能调回看速度，不改变原片。 |
| 口头很难定位问题 | [73:26](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4406) 录屏时指着画面讲 | 记录版本、时间、位置、要保留和想改变的部分。能处理视频才分析原片，否则用截帧与文字，不能声称听过录音。 |
| 新对话需要重新解释 | [74:01](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4441) 把风格、剧本、参考、机制、小样放到同一份持续更新的记录里 | 用[项目记录](../assets/project-note.md)和对照台导出的文字交接。Notion、Spaces、Figma 是聊天中提到的可选环境，没赠送账号或系统集成。 |
| 不确定选哪种做法 | [77:44](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4664) 可以先做多个粗样，[78:19](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4699) 只有互相独立的才适合并行 | 见[原型做法](pstack/skills/poteto-mode/playbooks/prototype.md)和[swarm](pstack/skills/swarm/guide.md)。五个是举例。用户允许且环境支持时才分派，分别保存产物。只有一个助手时可顺序试，明确实际方式。 |
| 反复纠正同样的事 | [80:50](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=4850) 将反复有效的纠正保存成自己的技能 | 用[纠正记录](../assets/session.md)写原错误、适用条件、正例和反例。先在另一个样本上复核。经授权再纳入个人或团队规则。 |

## 原件的范围

- 现场公开的 AI 工作流技能包能定位到 Lauren Tan 的 pstack。目录版本、文件清单和许可见[来源说明](../NOTICE.md)。Thariq 推荐的是同一套，也展示了两个自己写的界面。没有证据证明他另外交付了一个能公开下载的第二套技能仓库。
- [33:27](https://www.bilibili.com/video/BV1TnCXzQE5G/?t=2007) 提到的模型试用只是谈话。模型用量、额度、运行环境和商业软件不在开源包中。影片、贴图、人物资产、网页作品及私有工作区未被复制。
- 本包原创的对照台、模板、投入判断与公司岗位示例都可单独修改。它们用于验证相似的工作方式，不代表原作者的实现或公司制度。
