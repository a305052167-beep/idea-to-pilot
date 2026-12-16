# 开源技能选录 · 2026-12-15 快照

选入 36 项技能条目，来自 11 个至少 100 星的公开仓库。其中 5 项同时收在 [完整 pstack](pstack-index.md) 中，另有 2 份分轮澄清原文在包内。其余 29 项只附定版链接、选用建议和限制。选录里的 5 项与整包重复，不应累加。grill-me 是 grilling 的入口，两份文件配合使用。正常使用无需再安装任何一项。

- 星数来自 GitHub API 的仓库 stargazers_count。同一仓库共享该数字。此筛选条件只适用于外部技能，案例、官方文档和内部原创内容不按星数筛选。
- 22 个条目在 skills.sh 查到了对应的 Installs 显示值。它们是按名称统计的目录数据，可能跨版本、包括整包安装或重复安装，不表示付费、活跃人数或有用程度。未核实不代表无人使用。
- 已核对定版文件、技能名称、用途和列出的许可。没有逐项运行或审计可选软件。链接是阅读入口，不能假定单独复制 SKILL.md 就能工作。安装前按需要另查依赖、请求的权限、数据流与许可，尤其是可写入系统的组件。
- 同一需求先选最贴近关键疑问的一项。简道云和小满未在本轮找到同时满足星数、用途与许可条件的专用技能，可先用[行业案例](cases.md)和[系统核对方法](systems.md)。不拿通用 CRM 工具冒充已可直接连接。

## 想法、取舍与原型

| 技能原文 | 来源与仓库星数 | 单项安装显示 | 可以借用 | 使用提示 |
|---|---|---|---|---|
| [grill-me](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grill-me/SKILL.md) | mattpocock/skills ★347,852 | [1.7M](https://skills.sh/mattpocock/skills/grill-me) | 启动澄清访谈，具体规则见下一项。 | 内附原文 |
| [grilling](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/productivity/grilling/SKILL.md) | mattpocock/skills ★347,852 | [1.3M](https://skills.sh/mattpocock/skills/grilling) | 同轮问互不依赖的关键问题，根据回答决定后续问题。 | 内附原文 |
| [reframe](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/reframe/SKILL.md) | cursor/plugins ★25,185 | 未核实 | 把模糊感受转成可检查的专业词。只学改变方案的词即可。 | 内附原文 |
| [sharpen](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/sharpen/SKILL.md) | cursor/plugins ★25,185 | 未核实 | 深入目标、原始证据和判断条件，避免无谓扩展。 | 内附原文 |
| [principle-attack-the-premise](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/principle-attack-the-premise/SKILL.md) | cursor/plugins ★25,185 | 未核实 | 反复返工仍无进展，找出几次失败共同依赖的假设。 | 内附原文 |
| [principle-experience-first](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/principle-experience-first/SKILL.md) | cursor/plugins ★25,185 | [6.1K](https://skills.sh/cursor/plugins/principle-experience-first) | 删掉不服务关键体验的功能。面向最终使用者。 | 内附原文 |
| [prototype](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/skills/engineering/prototype/SKILL.md) | mattpocock/skills ★347,852 | [1.2M](https://skills.sh/mattpocock/skills/prototype) | 只做一个能回答设计问题的原型。 | 一次性实验代码未必适合生产 |
| [swarm](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/skills/swarm/SKILL.md) | cursor/plugins ★25,185 | 未核实 | 把可独立验证的方向拆开比较。 | [包内原文](pstack/skills/swarm/guide.md)，并行时考虑用量和权限 |

## 销售、外贸与展会

| 技能原文 | 来源与仓库星数 | 单项安装显示 | 可以借用 | 使用提示 |
|---|---|---|---|---|
| [b2b-inquiry-training](https://github.com/chefroger/smart-trade-ai/blob/99625ec750734b6882dcc1fa64d3df94d50de60e/skills/b2b-inquiry-training/SKILL.md) | chefroger/smart-trade-ai ★121 | 未核实 | 用虚构买家练习追问和回复。 | 练习得分不能当成成交证据。[AGPL-3.0](#仓库和许可)，改造、部署或转发前核实许可范围 |
| [b2b-exhibition](https://github.com/chefroger/smart-trade-ai/blob/99625ec750734b6882dcc1fa64d3df94d50de60e/skills/b2b-exhibition/SKILL.md) | chefroger/smart-trade-ai ★121 | 未核实 | 检查展前准备和展后分级跟进。 | 不自动群发，不上传客户名单。[AGPL-3.0](#仓库和许可)，改造、部署或转发前核实许可范围 |
| [call-prep](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/sales/skills/call-prep/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [3.4K](https://skills.sh/anthropics/knowledge-work-plugins/call-prep) | 把下一次会议要确认的事整理成提纲。 | 日历、录音或 CRM 需授权 |
| [crm-hygiene-check](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/sales/skills/crm-hygiene-check/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | 未核实 | 检查缺项、失效日期和商机阶段矛盾。 | 不假定支持小满，先用脱敏导出 |
| [deal-review](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/sales/skills/deal-review/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | 未核实 | 核对商机风险、决策人和下一步。 | 上游评分不等于净利润或成交概率 |
| [handle-objection](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/sales/skills/handle-objection/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | 未核实 | 从压价或定制诉求中找出真实顾虑。 | 只引用已核实的证据和承诺 |

## 财务、行政与人力

| 技能原文 | 来源与仓库星数 | 单项安装显示 | 可以借用 | 使用提示 |
|---|---|---|---|---|
| [reconciliation](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/finance/skills/reconciliation/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [4.1K](https://skills.sh/anthropics/knowledge-work-plugins/reconciliation) | 把账面余额、流水和未达差异拆开。 | 只做核对建议，核销需另行确认 |
| [variance-analysis](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/finance/skills/variance-analysis/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [3.9K](https://skills.sh/anthropics/knowledge-work-plugins/variance-analysis) | 从价格、数量等因素解释差异。 | 先核实币种、期间和分摊口径 |
| [capacity-plan](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/operations/skills/capacity-plan/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [3.2K](https://skills.sh/anthropics/knowledge-work-plugins/capacity-plan) | 检查插单、可用时间与被推迟的工作。 | 以真实排期为准 |
| [policy-lookup](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/human-resources/skills/policy-lookup/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [3.1K](https://skills.sh/anthropics/knowledge-work-plugins/policy-lookup) | 把当前有效的制度解释成办事指引。 | 仅用有权限的适用版本 |
| [onboarding](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/human-resources/skills/onboarding/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | 未核实 | 整理上岗前准备和首周学习任务。 | 不自动开账号或发邀请 |
| [process-doc](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/operations/skills/process-doc/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [3.5K](https://skills.sh/anthropics/knowledge-work-plugins/process-doc) | 把口头流程写成动作、责任和交接点。 | 岗位和审批顺序由现场确认 |
| [process-optimization](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/operations/skills/process-optimization/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [3.6K](https://skills.sh/anthropics/knowledge-work-plugins/process-optimization) | 找重复动作、等待和可省略的环节。 | 保留必要的控制与复核 |

## 平面、内容、视频与模型

| 技能原文 | 来源与仓库星数 | 单项安装显示 | 可以借用 | 使用提示 |
|---|---|---|---|---|
| [canvas-design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/canvas-design/SKILL.md) | anthropics/skills ★208,304 | [154.3K](https://skills.sh/anthropics/skills/canvas-design) | 做静态海报或视觉探索。 | 需核对字体和素材许可，印刷另校 |
| [ad-creative](https://github.com/coreyhaines31/marketingskills/blob/913b9028f33948979784d5fe012f604d42eb9b7c/skills/ad-creative/SKILL.md) | coreyhaines31/marketingskills ★66,464 | [170.0K](https://skills.sh/coreyhaines31/marketingskills/ad-creative) | 同一卖点试不同标题、开场和表达角度。 | 不能替代事实审查或效果实测 |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft/blob/16e66b021d9d33096c06a45afcfe5615e581dc72/SKILL.md) | Vincentwei1021/video-shotcraft ★27,211 | [15.7K](https://skills.sh/vincentwei1021/video-shotcraft/video-shotcraft) | 为网页或软件演示规划镜头和节奏。 | 依赖 Remotion 等环境，不代替实机实拍 |
| [solidworks-engineering-drawing](https://github.com/wzyn20051216/solidworks-automation-skill/blob/da7e254d531fb3b259eb43ccbcbf2b13ba4e6eee/subskills/solidworks-engineering-drawing/SKILL.md) | wzyn20051216/solidworks-automation-skill ★3,286 | 未核实 | 审视工程图、尺寸、孔表和物料清单。 | 依赖上游主技能、Windows、SolidWorks 与 Python |
| [blender-lighting-lookdev](https://github.com/EL4CTEO/blender-skills/blob/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills/blender-lighting-lookdev/SKILL.md) | EL4CTEO/blender-skills ★6,250 | [2.5K](https://skills.sh/el4cteo/blender-skills/blender-lighting-lookdev) | 同一材质在固定照明下看差别。 | 需 Blender 环境和相应工具 |
| [blender-asset-qa](https://github.com/EL4CTEO/blender-skills/blob/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills/blender-asset-qa/SKILL.md) | EL4CTEO/blender-skills ★6,250 | [2.9K](https://skills.sh/el4cteo/blender-skills/blender-asset-qa) | 检查展示模型的面、贴图和几何缺陷。 | 不能据此确认工程精度 |
| [blender-video-editing](https://github.com/EL4CTEO/blender-skills/blob/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills/blender-video-editing/SKILL.md) | EL4CTEO/blender-skills ★6,250 | 未核实 | 检查渲染序列、镜头与音频如何拼接。 | 面向 Blender 视频编辑器，按现有工具取舍 |

## 数据、流程与系统

| 技能原文 | 来源与仓库星数 | 单项安装显示 | 可以借用 | 使用提示 |
|---|---|---|---|---|
| [validate-data](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/data/skills/validate-data/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [4.4K](https://skills.sh/anthropics/knowledge-work-plugins/validate-data) | 核对分析方法、遗漏和偏差。 | 先确定统计对象与时间范围 |
| [data-context-extractor](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/data/skills/data-context-extractor/SKILL.md) | anthropics/knowledge-work-plugins ★38,086 | [3.4K](https://skills.sh/anthropics/knowledge-work-plugins/data-context-extractor) | 把业务口径、字段含义和例外整理为数据字典。 | 别把真实数据写进通用包 |
| [clean-core-data](https://github.com/SAP/ai-skills-library/blob/e2f5d450d52a7fc791ac98ee5821f7e56a095f92/plugins/clean-core-skills/skills/clean-core-data/SKILL.md) | SAP/ai-skills-library ★165 | 未核实 | 理解 SAP 数据管理与治理问题。 | 只作方法参考，需核对实际产品版本 |
| [clean-core-integration](https://github.com/SAP/ai-skills-library/blob/e2f5d450d52a7fc791ac98ee5821f7e56a095f92/plugins/clean-core-skills/skills/clean-core-integration/SKILL.md) | SAP/ai-skills-library ★165 | 未核实 | 比较 SAP 接口或事件驱动的集成思路。 | 不含系统凭据，也不验证本地接口 |
| [lark-base](https://github.com/larksuite/cli/blob/ed1250820a5838b150a94488a8ecde50a0bdf009/skills/lark-base/SKILL.md) | larksuite/cli ★18,404 | [518.2K](https://skills.sh/larksuite/cli/lark-base) | 梳理多维表格字段、记录和视图。 | 依赖 lark-cli 和共享技能，可能写入 |
| [lark-sheets](https://github.com/larksuite/cli/blob/ed1250820a5838b150a94488a8ecde50a0bdf009/skills/lark-sheets/SKILL.md) | larksuite/cli ★18,404 | [514.2K](https://skills.sh/larksuite/cli/lark-sheets) | 处理电子表格和公式。 | 需授权，注意覆盖已有数据 |
| [lark-approval](https://github.com/larksuite/cli/blob/ed1250820a5838b150a94488a8ecde50a0bdf009/skills/lark-approval/SKILL.md) | larksuite/cli ★18,404 | [480.2K](https://skills.sh/larksuite/cli/lark-approval) | 了解审批定义和实例的操作边界。 | 能触发真实审批，先只读 |
| [lark-workflow-meeting-summary](https://github.com/larksuite/cli/blob/ed1250820a5838b150a94488a8ecde50a0bdf009/skills/lark-workflow-meeting-summary/SKILL.md) | larksuite/cli ★18,404 | [505.6K](https://skills.sh/larksuite/cli/lark-workflow-meeting-summary) | 从获准的会议材料整理待确认项。 | 依赖会议技能，注意参会人可见范围 |

## 仓库和许可

许可链接指向此次核对的版本。若复制代码、素材或重新分发，需检查具体文件和依赖的条款。[随包的完整 pstack 与分轮澄清原文及许可](../NOTICE.md)单独列出。

- [cursor/plugins](https://github.com/cursor/plugins) · ★25,185 · [MIT](https://github.com/cursor/plugins/blob/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack/LICENSE)
- [mattpocock/skills](https://github.com/mattpocock/skills) · ★347,852 · [MIT](https://github.com/mattpocock/skills/blob/4cf254eb8ad1036500595515332f8b3030c25cce/LICENSE)
- [chefroger/smart-trade-ai](https://github.com/chefroger/smart-trade-ai) · ★121 · [AGPL-3.0](https://github.com/chefroger/smart-trade-ai/blob/99625ec750734b6882dcc1fa64d3df94d50de60e/LICENSE)
- [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · ★38,086 · [Apache-2.0](https://github.com/anthropics/knowledge-work-plugins/blob/f25a35d97b8f776bae5361a19172c4d23b7694d6/LICENSE)
- [anthropics/skills](https://github.com/anthropics/skills) · ★208,304 · [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/canvas-design/LICENSE.txt)
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · ★66,464 · [MIT](https://github.com/coreyhaines31/marketingskills/blob/913b9028f33948979784d5fe012f604d42eb9b7c/LICENSE)
- [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) · ★27,211 · [Apache-2.0](https://github.com/Vincentwei1021/video-shotcraft/blob/16e66b021d9d33096c06a45afcfe5615e581dc72/LICENSE)
- [wzyn20051216/solidworks-automation-skill](https://github.com/wzyn20051216/solidworks-automation-skill) · ★3,286 · [MIT](https://github.com/wzyn20051216/solidworks-automation-skill/blob/da7e254d531fb3b259eb43ccbcbf2b13ba4e6eee/LICENSE)
- [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) · ★6,250 · [MIT](https://github.com/EL4CTEO/blender-skills/blob/ab56338e2c785a959d99fbaf31424e3dbae301fd/LICENSE)
- [SAP/ai-skills-library](https://github.com/SAP/ai-skills-library) · ★165 · [Apache-2.0](https://github.com/SAP/ai-skills-library/blob/e2f5d450d52a7fc791ac98ee5821f7e56a095f92/plugins/clean-core-skills/LICENSE)
- [larksuite/cli](https://github.com/larksuite/cli) · ★18,404 · [MIT](https://github.com/larksuite/cli/blob/ed1250820a5838b150a94488a8ecde50a0bdf009/LICENSE)
