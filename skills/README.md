# Skills：13 个组，每类任务只记一个名字

[English](README.en.md)

ADR 0021 与 ADR 0022 之后，本库按 13 个**组**组织。每组有一个总入口 `sv-<组>`，agent 可以自动选中它；组内有若干**子命令** `sv-<组>-<名>`，只有点名时才运行。所有组共用的规则放在 `research-core`。

| 你想 | 怎么说 |
|---|---|
| 让 agent 自己挑 | 直接描述任务；对应的 `sv-<组>` 会路由，并告诉你选了哪个子命令 |
| 精确指定 | `/sv-write-polish`、`/sv-study-paper`、`/sv-figure-plot` …… |

Claude Code 和 Cursor 里名字完全一样。agent 的 skill 列表里只有 13 个总入口、`research-core` 和 [`sv-help`](sv-help/SKILL.md)（问该用哪个 sv skill，或把一件事排成计划表、你确认后再做，输入 `sv help` 即可）；67 个子命令不进列表，所以拆得再细也不会让列表变挤。

## 本文件的位置

| 入口 | 给谁看 |
|---|---|
| [`../README.md`](../README.md) | 本库是谁的、装什么、怎么装 |
| [`../handbook/`](../handbook/) / [`../handbook-en/`](../handbook-en/) | 技能仍在引用的来源课程（不是本库品牌） |
| **本文件** | 某个任务该用哪个组、哪个子命令 |
| 各目录的 `SKILL.md` | 给 agent 执行的规格 |
| [`../docs/adr/0021-sv-skill-groups.md`](../docs/adr/0021-sv-skill-groups.md) | 为什么这样分组，以及新旧名字对照 |

## 13 个组

| 组 | 子命令 | 覆盖什么 |
|---|---|---|
| [`sv-supervisor`](sv-supervisor/SKILL.md) | `-brief` `-init` `-records` `-harvest` `-mode` `-twin` | 会话简报与路由、选哪个技能、把已有技能接起来做一步研究、项目初始化、STATUS / TODO / ADR / 微决策账本 / PreToolUse 护栏 / 日志、经验沉淀进 research-core、项目级导师/PI 追问孪生模板 |
| [`sv-quickread`](sv-quickread/SKILL.md) | `-card` `-style` | 一篇论文的九段式五分钟速读卡；可选风格卡 |
| [`sv-study`](sv-study/SKILL.md) | `-quick-explain` `-paper` `-chapter` `-visual-explain` `-drill` `-bridge` | 理解优先的学习：复述、诊断、纠正；接回项目 |
| [`sv-idea`](sv-idea/SKILL.md) | `-brainstorm` `-evaluate` `-fatal-flaws` | 五透镜盲法发散构思与重构算子、完整 idea 评估（含因果设计卡与符号门/kill-argument）、致命缺陷早筛（防误杀上限） |
| [`sv-prove`](sv-prove/SKILL.md) | `-design` `-draft` `-audit` `-repair` `-sharpen` `-readability` | 理论框架设计与文献锚定、五阶段严谨证明起草、对抗式证明审计与云端 Lean 4（AXLE + 公理账本）、L1-L6 修复阶梯、假设放松、审后六层可读性润色 |
| [`sv-litreview`](sv-litreview/SKILL.md) | `-survey` `-map` | 综述级文献调研（Academic MCP 优先检索与批量核验）；已读文献地图 |
| [`sv-proposal`](sv-proposal/SKILL.md) | `-kaiti` `-grant` `-statement` | 开题报告、基金申请、研究陈述 |
| [`sv-experiment`](sv-experiment/SKILL.md) | `-feasibility` `-freeze` `-prereg` `-runs` `-anomaly` `-numbers` `-replication` | 可选可行性探针、冻结输入、预注册确证性分析（git 可审计）、运行日志与探索树 DAG、异常根因排查、可追溯数字与 `T`/`E`/`TL` 界核验、复现包 |
| [`sv-write`](sv-write/SKILL.md) | `-skeleton` `-intro` `-section` `-polish` `-translate` `-critique` `-check` `-source-audit` `-humanize-paper` `-humanize-zh` `-humanize-report` `-humanize-slides` `-humanize-letter` `-humanize-audit` `-panel` `-style-mine` `-style-apply` | 一切与文字有关的事：搭骨架（含全集报告活文档）、起草、润色、中译英、只挑毛病、按项目规则检查、亲笔手稿逐字一手溯源核查、中英去 AI 味、三路合稿、期刊风格 |
| [`sv-figure`](sv-figure/SKILL.md) | `-design` `-drawio` `-plot` `-tikz` `-html` `-poster` `-explain` | 各种图：设计建议、draw.io 重建、代码画图、TikZ、HTML、海报、讲解图 |
| [`sv-review`](sv-review/SKILL.md) | `-once` `-loop` `-panel` | 只读的投稿前终审；有轮数上限的多轮检查；反 Slop 四人格冷启动盲审 + 钢人变种自我怀疑 + 反乐观偏差领域专家闸门 |
| [`sv-feedback`](sv-feedback/SKILL.md) | `-revise` `-guidance` `-rebuttal` | 意见逐条修改并核实、专家指导记录、rebuttal 规划 |
| [`sv-slides`](sv-slides/SKILL.md) | `-weekly` `-talk` | 组会 Beamer：周报与论文讲解 |
| [`research-core`](research-core/SKILL.md) | （不是命令） | 核心规则、领域与会议 profile、checklist、AI 协作守则、模板 |

## 常见链路

**技术类或 Benchmark 论文**：`sv-idea-evaluate` → `sv-write-skeleton` → `sv-write-intro` → `sv-write-section` → `sv-figure-design` → `sv-write-polish` → `sv-review-loop` → `sv-review-once`。

**任意领域的实证研究**：`sv-supervisor-init` → `sv-experiment-feasibility`（可选）→ `sv-experiment-freeze` → `sv-experiment-prereg` → `sv-experiment-runs`（异常走 `sv-experiment-anomaly`）→ `sv-experiment-numbers` → `sv-write-section`（实证骨架）→ `sv-figure-plot` → `sv-review-loop` → `sv-experiment-replication` → `sv-review-once`。

**统计/因果理论与证明突破**：`sv-idea-brainstorm` → `sv-idea-evaluate`（因果设计卡/符号门）→ `sv-prove-design` → `sv-prove-draft` → `sv-prove-audit`（对抗审查 + AXLE 云端 Lean 4）→ `sv-prove-repair` / `sv-prove-sharpen` → `sv-prove-readability` → `sv-experiment-numbers`（`T`/`E`/`TL` 界核验）→ `sv-review-loop`（Forced-Fresh 门）→ `sv-review-once`。

**从阅读到研究**：`sv-quickread-card` → `sv-study-paper` → `sv-study-bridge` → `sv-idea-evaluate` 或 `sv-experiment-freeze`；多张卡片 → `sv-litreview-map`；形成计划 → `sv-proposal`。

**审稿回合**：`sv-feedback-revise`（回复表）→ `sv-feedback-rebuttal` → `sv-write-humanize-letter` → `sv-review-loop`。

**组会**：`sv-supervisor-brief` → `sv-slides-weekly` → `sv-write-humanize-slides` → `sv-supervisor-records`（会议记录）。

**把论文和研究关联起来**：`sv-help` 先列计划表，你回 go 之后由 `sv-supervisor-mode` 按行执行。默认计划加载 `sv-study-paper`、`sv-study-bridge` 和 `sv-write-panel`。其他任务的计划表模板在 [`sv-help/references/recipes.md`](sv-help/references/recipes.md)。

**文章语言**：中文稿要变成英文时先 `sv-write-translate`，否则保持原文语言。然后 `sv-write-panel`（语言、挑错、研究可能性三路同时，风格档只进语言那一路）。最后 `sv-write-humanize-audit`。细则在 `sv-write/references/writing-panel.md`。中文规则在 `sv-write/references/humanize/zh.md`。

## 与手册的对应

| 手册章节 | 组 |
|---|---|
| 第一章 宏观认识 | `sv-review-once` |
| 第二章 Idea 构思 | `sv-idea`、`sv-litreview` |
| 第三章 论文写作 | `sv-write`（skeleton、intro、section、polish）、`sv-review` |
| 第四章 科研作图 | `sv-figure` |
| 第五章 Vibe Research | `research-core`（`core/ai-collaboration.md`） |
| 第六章 案例 | `sv-write-skeleton`、`sv-experiment`、`sv-review` |

## 安装

见 [`../INSTALL.md`](../INSTALL.md)。用 agent-sync 的机器跑 `scripts/sync_agent_links.py`，其他情况用 `scripts/install.sh`。
