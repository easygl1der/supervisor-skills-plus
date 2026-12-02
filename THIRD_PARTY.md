# Third-party material

This repository is licensed CC BY-NC-SA 4.0 (`LICENSE`). The material below
comes from other projects under their own licences, which still apply to it.
Licences were read from each project's LICENSE file on the date given
(GitHub API `repos/<owner>/<repo>/license`). Rows marked "ideas" copy no
text; their locations follow the borrow list in `notes/10-reading-sources.md` §14.

| Material | Where in this repo | Source (commit) | Licence | Copyright | Checked |
|---|---|---|---|---|---|
| Quick-read section skeleton, per-section length table, "assess before writing", append-only index rule, three-level Q&A, four reflection questions (ideas, rewritten) | `skills/sv-quickread/`, `skills/sv-study/references/paper-mode.md` | github.com/alaliqing/claude-paper | MIT | (c) 2026 alaliqing | 2026-10-16 |
| Candidate rules for causal inference and statistics (rewritten) | `skills/research-core/references/fields/causal.md`, `stats.md` | github.com/brycewang-stanford/Awesome-Journal-Skills @ 932eb23 | MIT | (c) 2026 Bryce Wang | 2026-10-16 |
| Paper register tokens, figure/node/edge/callout styling, stepper `data-s` idea, delivery checklist, known traps (adapted) | `skills/sv-figure-explain/kit/vendor/ve/`, `skills/sv-figure-explain/references/visuals.md` | github.com/nicobailon/visual-explainer @ 69cd739 (v0.12.0) | MIT (`kit/vendor/ve/LICENSE`) | (c) 2025 Nico Bailon | 2026-10-16 |
| KaTeX 0.19.0 (JS, CSS, fonts), unmodified | `skills/sv-figure-explain/kit/vendor/katex.min.*`, `auto-render.min.js`, `fonts/` | github.com/KaTeX/KaTeX | MIT | (c) 2013-2020 Khan Academy and other contributors | 2026-10-16 |
| rough.js, unmodified | `skills/sv-figure-explain/kit/vendor/rough.js` | github.com/rough-stuff/rough | MIT | (c) 2019 Preet Shihn | 2026-10-16 |
| dagre, unmodified | `skills/sv-figure-explain/kit/vendor/dagre.min.js` | github.com/dagrejs/dagre | MIT | (c) 2012-2014 Chris Pettitt | 2026-10-16 |
| elkjs, unmodified bundle | `skills/sv-figure-explain/kit/vendor/elk.bundled.js` | github.com/kieler/elkjs | **EPL-2.0** (secondary GPL-3.0); notice kept in the file header; source at the URL to the left | Eclipse ELK contributors (see file header) | 2026-10-16 |
| Pattern catalog and editing contract (adapted) | `skills/sv-write/references/humanize/` (`LICENSE-avoid-ai-writing.txt`) | avoid-ai-writing | MIT | (c) Conor Bronsdon | 2026-10-13 |
| Chinese academic de-AI: syntax, claim boundaries, grant columns (ideas, rewritten; no upstream examples copied) | `skills/sv-write/references/humanize/zh.md` | github.com/op7418/Humanizer-zh (SKILL.md, revision 2026-09-23); github.com/Hyacehila/humanizer-zh-next `references/academic-writing.md`, `references/grant-proposals.md` | MIT | upstream authors, as named in those repos | 2026-12-02 |
| Pre-registration discipline and the freeze/audit script `prereg.sh` (vendored; PREREG_DIR, default results paths and a `pwd -P` symlink fix and a `set -e` abort fix changed), template adapted | `skills/sv-experiment-prereg/` (`scripts/LICENSE-science-superpowers.txt`) | github.com/K-Dense-AI/science-superpowers @ main, fetched 2026-10-19 | MIT | (c) 2026 K-Dense, Inc. | 2026-10-19 |
| drawio-reconstruction skill (now sv-figure-drawio) | `skills/sv-figure-drawio/` (`LICENSE`) | sxy1499894281/drawio-reconstruction-skill via upstream | MIT | see the skill's LICENSE | upstream |
| "What can we borrow" relevance section grounded in the user's own files; TeX source as optional input; no-overwrite output names (ideas, rewritten) | `skills/sv-quickread/` (section 9) | github.com/karpathy/nanochat @ 92d63d4 (`.claude/skills/read-arxiv-paper`) | MIT | (c) 2025 Andrej Karpathy | 2026-10-17 |
| Naming-vs-understanding test questions; analogy plus "where it breaks" (ideas, rewritten) | `skills/sv-study/references/options.md` (feynman), `diagnosis.md`, `protocol.md` | github.com/alchaincyf/feynman-skill @ b804a7f | MIT | (c) 2026 Huashu | 2026-10-17 |
| Five answer cases with matching moves; quote the learner's own notes back; running miss log for confused pairs (ideas, rewritten) | `skills/sv-study/references/diagnosis.md`, `options.md` (socratic), `learner-profile.md` | github.com/anthropics/claude-for-legal @ 4a6c651 (`law-student/skills/socratic-drill`) | Apache-2.0 | Anthropic (Apache-2.0 LICENSE, no NOTICE text copied) | 2026-10-17 |
| Repair the missing dependency; equation shown first; equation term-purpose; figure reading from pixels; generated figures labelled not from the paper; preliminary ladder with tiny examples (ideas, rewritten) | `skills/sv-study/references/paper-mode.md`, `protocol.md`, `diagnosis.md`, `visuals.md`; `skills/sv-quickread/` | github.com/ShinyJay2/PaperMentor @ ff52654 | MIT | (c) 2026 PaperMentor contributors | 2026-10-17 |
| Profile grid by modules and headings; confidence by source count; no phrase banks; deterministic style metrics (ideas, rewritten) | `skills/sv-write-style-mine/` | github.com/Wang-Ruibin/paper-alchemist @ aaeca4a | MIT | (c) 2026 Wang-Ruibin | 2026-10-17 |
| Entry format pattern / source / use when; source status full / partial / abstract; dedupe (ideas, rewritten) | `skills/sv-write-style-mine/`, `skills/sv-quickread/` (header) | github.com/Galaxy-Dawn/claude-scholar @ 9037873 (paper-miner, mine-writing-patterns) | MIT | (c) 2026 Gaorui Zhang | 2026-10-17 |
| Claim-evidence check: observed vs interpretation, missing vs not applicable, "not finding prior work is not novelty" (ideas, rewritten) | `skills/sv-quickread/references/template-9.md` (section 7) | github.com/K-Dense-AI/scientific-agent-skills @ a1043ef (`skills/scholar-evaluation`) | MIT (`LICENSE.md`) | (c) 2025 K-Dense Inc. | 2026-10-17 |
| Rhetorical move labels per section; contribution-to-evaluation reading probe (ideas; labels not copied) | `skills/sv-write-style-mine/` (recommended as an external install), `skills/sv-quickread/references/style-mode.md` | github.com/SNL-UCSB/paper-writing-skill @ 676f852 | MIT | (c) 2026 Arpit Gupta | 2026-10-17 |
| Three-pass reading and over-claim checklist (ideas, rewritten) | `skills/sv-quickread/` | github.com/Amey-Thakur/AI-SKILLS @ c8c8420 (`skills/research/reading-papers`) | MIT | (c) 2026 Amey Thakur, Archit Konde | 2026-10-17 |
| Glossary of terms the learner has shown they understand (idea, rewritten) | `skills/sv-study/references/protocol.md` | github.com/kriscard/kriscard-claude-plugins @ b16ba4e (`skills/learning/teach`) | MIT | (c) 2025 Kris Card | 2026-10-17 |
| Restatement scored on coherence / completeness / misconception risk; novice question types (ideas only, no text) | `skills/sv-study/references/diagnosis.md` | github.com/GarethManning/claude-education-skills @ 6bbbce4 (`teach-back-evaluator`) | CC BY-SA 4.0 (share-alike: ideas only) | (c) 2026 Gareth Manning | 2026-10-17 |
| Claim tags proved / empirical / conjectured; assumption list (ideas only, no text) | `skills/sv-quickread/references/template-9.md` | github.com/michaelrizvi/claude-config @ 42ff01e (`skills/paper`) | none (no LICENSE; all rights reserved) | the repo author | 2026-10-17 |
| Common-pitfalls slot; restart-safe phase record; implicit difficulty signals (ideas only, no text) | `skills/sv-study/references/protocol.md` | github.com/mordor-forge/study-skill @ 4a2ae45 | none (no LICENSE; all rights reserved) | the repo author | 2026-10-17 |
| Elaboration framework solid / imprecise / missing; calibrate, probe, explain again, close (ideas only, no text) | `skills/sv-study/references/diagnosis.md`, `protocol.md` | github.com/lfnovo/open-cognition @ bd95d6f | none (no LICENSE; all rights reserved) | the repo author | 2026-10-17 |
| Probabilistic Machine Learning: An Introduction (draft PDF 2025-04-18), chapter 4: formulas and equation numbers quoted in eval notes, no long passages | `skills/sv-study/evals/study-vault/books/murphy-pml1/` | probml.github.io/pml-book/book1.html (MIT Press, 2022) | CC BY-NC-ND (as stated on the book page) | the book's author and MIT Press | 2026-10-17 |
| Public funder guidance (NSF merit review, NIH specific aims and review framework, ERC evaluation, NSFC application guidance) and the DARPA Heilmeier catechism: paraphrased, no text copied | `skills/sv-proposal/` (sources cited inline as `[src: guide:<url>]`) | the URLs cited in `skills/sv-proposal/` | Heilmeier catechism: US government work (DARPA); funder pages: their own terms, used as cited facts only | the publishing agencies | 2026-10-17 |
| sv-write-style-mine (formerly style-mine, before that journal-adapt), the owner's own skill | `skills/sv-write-style-mine/` (`README.md`) | owner | MIT | the owner | 2026-10-16 |
| Bullet/box/overlay density rules, outline gate, visual-check loop (ideas, rewritten) | `skills/sv-slides/` | github.com/Noi1r/beamer-skill | MIT | (c) 2026 Noi1r | 2026-10-17 |
| Speaker-note fields, CJK Beamer + latexmk idea (rewritten) | `skills/sv-slides/references/speaker-notes.md`, `scripts/build.sh` | github.com/moyoo0/paper-to-latex-ppt | MIT | (c) 2026 moyoo0 | 2026-10-17 |
| Separate visual/pedagogy/claims passes; spacing before font size; never strengthen claims (ideas, rewritten) | `skills/sv-slides/references/quality-gates.md` | github.com/pedrohcgs/claude-code-my-workflow | MIT | (c) 2026 Pedro H. C. Sant'Anna | 2026-10-17 |
| Harvest paper macros; generate-lint-compile loop (ideas, rewritten) | `skills/sv-slides/` | github.com/takashiishida/paper2slides | MIT | (c) 2024 Takashi Ishida | 2026-10-17 |
| Rebuild the paper section tree then map to slides; audit in small batches (ideas only, rewritten) | `skills/sv-slides/references/paper-talk.md` | github.com/Master-cai/Arxiv2beamer | none (no LICENSE) | the repo author | 2026-10-17 |
| SimplePlus Beamer theme, unmodified | `skills/sv-slides/templates/simpleplus-cjk/*.sty` | github.com/pm25/SimplePlus-BeamerTheme (CTAN beamertheme-simpleplus) v1.1 | Unlicense | Pin-Yen Huang | 2026-10-17 |
| Optional replication-segment time split (structure only) | `skills/sv-slides/references/paper-talk.md` | github.com/rphilipzhang/Reading-Group-2026 | MIT | (c) 2026 Philip R. Zhang | 2026-10-17 |
| Default potential-outcome notation (adapted) | `skills/sv-slides/references/causal-slides.md` | Ding P., arXiv:2305.18793 v2 | CC BY 4.0 | Peng Ding | 2026-10-17 |
| Talk density and sentence titles (paraphrase, no text) | `skills/sv-slides/references/slide-rules.md` | Ramdas Stat-ML talk checklist PDF | none stated (all rights reserved) | Aaditya Ramdas | 2026-10-17 |
| Paper-card field names (paraphrase) | `skills/sv-slides/references/causal-slides.md` | methodatlas.vercel.app/guides/reading-papers | all rights reserved | Saerom (Ronnie) Lee / Method Atlas | 2026-10-17 |
| Estimand/identification/estimation split (paraphrase) | `skills/sv-slides/references/causal-slides.md` | Petersen and van der Laan, Epidemiology 2014; Lundberg et al., ASR 2021 | publisher copyright | the authors and publishers | 2026-10-17 |
| Results vs causal-reading slide split (paraphrase) | `skills/sv-slides/references/causal-slides.md` | Hernan, AJPH 2018, "The C-Word" | (c) APHA | Miguel A. Hernan | 2026-10-17 |

This repository is Yihua Yue's (`easygl1der`) skill library, licensed
CC BY-NC-SA 4.0 (`LICENSE`). It is not a product of HKUST(GZ) DIAL.

**Included curriculum (attribution required).** `handbook/` and
`handbook-en/` (except the library's own chapter 6.4) come from
HKUSTDial/PhD.Skills and were bundled with HKUSTDial/Supervisor-Skills,
CC BY-NC-SA 4.0, copyright Yuyu Luo (methodology) and contributors. Some
`sv-*` procedures still cite those chapters (`up:handbook-en/...`). Skills
are maintained in this repo and are not synced from that project.

`sv-study-bridge` borrows no code or text; it only cites literature.

Not bundled on purpose:

- **dagitty** (GPL-2.0): adjustment sets and backdoor paths in the browser.
  It may be loaded from its own site by the user; it is never copied into
  this repo.
- **visual-explainer** as a whole: recommended as a separate install for
  diff and plan reviews; `study` does not depend on it.
- Code from claude-paper (PDF parsing, web reader, demos): not used; PDF
  input goes through MinerU only.
- **Moloch** (CC-BY-SA-4.0, jolars/moloch): not vendored; `group-beamer`
  depends on the installed TeX Live package. The CJK wrapper contains no
  Moloch code.
- **yxnchen/sysu-beamer-template**: not vendored (licence conflict and
  university logos). `templates/sysu-like/` is an own colour look-alike.

Files moved by ADR 0021 keep their original licence in a `Moved from`
header or in skill frontmatter. See `LICENSE` for the ShareAlike terms that
apply to the handbook material.
