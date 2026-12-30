# Skills: thirteen groups, one name to remember per task

[中文](README.md)

Since ADR 0021 and ADR 0022 the library is organised as thirteen **groups**. Each group
has one entry skill `sv-<group>` that the agent may pick on its own, and
several **sub-commands** `sv-<group>-<name>` that run only when you call
them by name. A shared library, `research-core`, holds the rules every
group loads.

| You want to | Say or type |
|---|---|
| let the agent pick | describe the task; the matching `sv-<group>` routes it and tells you which sub-command it chose |
| choose exactly | `/sv-write-polish`, `/sv-study-paper`, `/sv-figure-plot`, ... |

Names are the same in Claude Code, Codex, Cursor, and Antigravity/Orca. Only the 13 entries,
`research-core` and [`sv-help`](sv-help/SKILL.md) (which sv skill fits, or a
plan table for a task that runs after you confirm; type `sv help`) sit
in the agent's skill list; the 67 sub-commands do not, so adding
precision does not crowd the list.

## Where this file sits

| Entry point | For |
|---|---|
| [`../README.en.md`](../README.en.md) | Who maintains this library, what to install |
| [`../handbook/`](../handbook/) / [`../handbook-en/`](../handbook-en/) | Source curriculum that skills still cite (not this repo's brand) |
| **This file** | Which group and sub-command fits a task |
| `SKILL.md` in each folder | The executable spec for the agent |
| [`../docs/adr/0021-sv-skill-groups.md`](../docs/adr/0021-sv-skill-groups.md) | Why the library is grouped this way, and the old-to-new name map |

## The thirteen groups

| Group | Sub-commands | What it covers |
|---|---|---|
| [`sv-supervisor`](sv-supervisor/SKILL.md) | `-brief` `-init` `-records` `-harvest` `-mode` `-twin` | Session brief and routing, which-skill help, a mode that carries out one research step, project start-up, STATUS / TODO / ADRs / micro-decisions ledger / PreToolUse guardrails / logs, lessons into research-core, project-local PI/advisor research-twin template |
| [`sv-quickread`](sv-quickread/SKILL.md) | `-card` `-style` | Nine-section five-minute card of one paper; optional style card |
| [`sv-study`](sv-study/SKILL.md) | `-quick-explain` `-paper` `-chapter` `-visual-explain` `-drill` `-bridge` | Understanding-first study with restatement and diagnosis; bridge to the project |
| [`sv-idea`](sv-idea/SKILL.md) | `-brainstorm` `-evaluate` `-fatal-flaws` | Five-lens blind brainstorming with creative operators, full idea evaluation (with causal design card, notation gate, kill-argument), or calibrated fatal-flaws early gate |
| [`sv-prove`](sv-prove/SKILL.md) | `-design` `-draft` `-audit` `-repair` `-sharpen` `-readability` | Theory design and literature anchoring, five-stage proof drafting, adversarial and cloud Lean 4 (AXLE + Axiom Ledger) audits, L1-L6 repair ladder, assumption sharpening, post-approval 6-layer readability pass |
| [`sv-litreview`](sv-litreview/SKILL.md) | `-survey` `-map` | Survey-grade literature review (Academic MCP retrieval and batch verification); map of what you have read |
| [`sv-proposal`](sv-proposal/SKILL.md) | `-kaiti` `-grant` `-statement` | Thesis proposal, grant application, research statement |
| [`sv-experiment`](sv-experiment/SKILL.md) | `-feasibility` `-freeze` `-prereg` `-runs` `-anomaly` `-numbers` `-replication` | Opt-in feasibility probes, frozen inputs, pre-registered confirmatory analyses, runs log and exploration tree DAG, anomaly root-causing, traceable numbers and `T`/`E`/`TL` bound verification, replication artifact |
| [`sv-write`](sv-write/SKILL.md) | `-skeleton` `-intro` `-section` `-polish` `-translate` `-critique` `-check` `-source-audit` `-humanize-paper` `-humanize-zh` `-humanize-report` `-humanize-slides` `-humanize-letter` `-humanize-audit` `-panel` `-style-mine` `-style-apply` | Everything about prose: plan (including living compendium outlines), draft, polish, translate, critique, primary-source word-by-word audit of author prose, de-AI in English or Chinese, a three-reviewer panel, venue style |
| [`sv-figure`](sv-figure/SKILL.md) | `-design` `-drawio` `-plot` `-tikz` `-html` `-poster` `-explain` | Every kind of figure, from design advice to draw.io reconstruction and code plots |
| [`sv-review`](sv-review/SKILL.md) | `-once` `-loop` `-panel` | Read-only pre-submission audit; bounded multi-round check; anti-slop multi-persona blind panel with Steelman-Variant self-doubt and anti-optimism referee gate |
| [`sv-feedback`](sv-feedback/SKILL.md) | `-revise` `-guidance` `-rebuttal` | Tracked revisions from comments, expert guidance records, rebuttal plans |
| [`sv-slides`](sv-slides/SKILL.md) | `-weekly` `-talk` | Beamer decks for group meetings |
| [`research-core`](research-core/SKILL.md) | (not a command) | Core rules, field and venue profiles, checklists, AI-collaboration rules, templates |

## Typical chains

**Technique or benchmark paper.** `sv-idea-evaluate` → `sv-write-skeleton`
→ `sv-write-intro` → `sv-write-section` → `sv-figure-design` →
`sv-write-polish` → `sv-review-loop` → `sv-review-once`.

**Empirical study, any field.** `sv-supervisor-init` → `sv-experiment-feasibility` (opt-in) → `sv-experiment-freeze`
→ `sv-experiment-prereg` → `sv-experiment-runs` (with `sv-experiment-anomaly` on surprises) → `sv-experiment-numbers` → `sv-write-section`
(empirical skeleton) → `sv-figure-plot` → `sv-review-loop` →
`sv-experiment-replication` → `sv-review-once`.

**Statistical / causal theory and proofs.** `sv-idea-brainstorm` → `sv-idea-evaluate` (Causal Design Card / Notation Gate) → `sv-prove-design` → `sv-prove-draft` → `sv-prove-audit` (adversarial audit + AXLE cloud Lean 4) → `sv-prove-repair` / `sv-prove-sharpen` → `sv-prove-readability` → `sv-experiment-numbers` (`T`/`E`/`TL` bound ledger) → `sv-review-loop` (Forced-Fresh Promotion) → `sv-review-once`.

**Reading into research.** `sv-quickread-card` → `sv-study-paper` →
`sv-study-bridge` → `sv-idea-evaluate` or `sv-experiment-freeze`; many
cards → `sv-litreview-map`; a plan → `sv-proposal`.

**Review round.** `sv-feedback-revise` (response table) →
`sv-feedback-rebuttal` → `sv-write-humanize-letter` → `sv-review-loop`.

**Group meeting.** `sv-supervisor-brief` → `sv-slides-weekly` →
`sv-write-humanize-slides` → `sv-supervisor-records` (meeting log).

**Associating papers with the research.** `sv-supervisor-mode`. It loads `sv-study-paper`, `sv-study-bridge`, and `sv-write-panel`.

**Article language.** `sv-write-translate` only when a Chinese draft must become English. Then `sv-write-panel` (language, critique, and open research moves at once; a mined style binds only the language reviewer). Then `sv-write-humanize-audit`. The order is `sv-write/references/writing-panel.md`. Chinese rules are `sv-write/references/humanize/zh.md`.

## Handbook cross-reference

| Handbook chapter | Groups |
|---|---|
| 1 Preliminary | `sv-review-once` |
| 2 Idea generation | `sv-idea`, `sv-litreview` |
| 3 Paper writing | `sv-write` (skeleton, intro, section, polish), `sv-review` |
| 4 Scientific plotting | `sv-figure` |
| 5 Vibe research | `research-core` (`core/ai-collaboration.md`) |
| 6 Case studies | `sv-write-skeleton`, `sv-experiment`, `sv-review` |

## Installing

See [`../INSTALL.md`](../INSTALL.md). With an agent-sync tree, use
`scripts/sync_agent_links.py`; otherwise `scripts/install.sh`.
