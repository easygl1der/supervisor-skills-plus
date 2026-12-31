# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added & Refined (Phase-0 Kill Gate, Cheap-Fatal-First Proof Funnel, HERO Scope Lock & Zero-Sum Harvest, 2027-01-01)
- `rules/AGENTS.md`: added 3-tier assurance split (`explore | advisor-brief | submission`), Conditioned Negative Memory preflight, clean-room blind refereeing, and `same-family / provisional` transparency rule.
- `sv-idea`: added Phase-0 Exploratory Kill Gate (10-line Proof/Idea Contract, 5-line Baseline Reduction Test, Toy Counterexample First, Anti-Epicycle Occam Rule, Anti-Claim-Narrowing `NOT READY`, 2-line VoI gate, and Valid Negative Termination).
- `sv-prove`: added Cheap-Fatal-First Verification Funnel, Lean Checkpoint A blind back-translation before proving, Dual-Axis Proof-vs-Empirical decoupling, and 6-type restatement drift check.
- `sv-review`: gated `sv-review-panel` to `submission` / major locks; embedded HERO 2-line Scope Lock (no forced defect quotas, first-class `waive`), `same-family / provisional` label, single-paragraph `<= 200`-word kill-argument, and `UNRESOLVED_DISAPPEARANCE` anti-washout check.
- `sv-supervisor-harvest`: added `--quick` (Explicit vs. Tentative inbox capture + capture-antipatterns) and `--prune` (zero-sum deduplication and budget enforcement along `Code > Hooks > Thin Rules > Skills > Data Packs`).
- `research-core/references/fields/causal.md`: added Eight Causal Inference Blocker Sanity Checks, Standard 6-Step Causal Draft Skeleton, and checklists `CI-14` and `CI-15`.
- Tightened all 15 auto-invocable hub descriptions to 44-46 words for zero-eviction context budgets.

### Added (ADR 0022: `sv-prove` group, Cloud Lean 4, ideation/feasibility/anomaly sub-commands, and PreToolUse guardrails, 2026-12-29)
- New 13th group `sv-prove` with six slash-only sub-commands (`sv-prove-design`,
  `sv-prove-draft`, `sv-prove-audit`, `sv-prove-repair`, `sv-prove-sharpen`,
  `sv-prove-readability`), nine shared references (`theory-design.md`,
  `proof-drafting.md`, `audit-protocol.md`, `assumption-audit.md`,
  `repair-ladder.md`, `relaxation-pathways.md`, `readability-pass.md`,
  `bound-verification.md`, `cloud-lean-protocol.md`), and two MIT stdlib-only
  scripts (`proof_gap_scan.py` and zero-dep `lean_cloud_verify.py` supporting
  AXLE primary, `AXLE_API_KEYS` rotation, `KIMINA_LEAN_URL` /
  `LEAN_FALLBACK_URL` failover, `#print axioms` PaperLib Axiom Ledger, and
  `--test-mutation` Able-to-Fail smoke testing).
- `research-core`: fixed `stats.md` and `causal.md` `stub` -> `partial` table
  drift; added `references/checklists/proofs.md` (`PR-01`..`PR-10`), `ST-10`..`ST-12`,
  `CI-08`..`CI-09` (JASA/AoS/JRSS-B design-based finite-population causal
  rules including Rubin outcome-blinding, Peng Ding 2024 notation alignment,
  and interference randomization-vs-clustering warning), `MT-10`, `T`/`E`/`TL`
  Bound & Rate Verification Ledger, three-tier epistemic consensus tags
  (`consensus`/`sourced`/`contested`), micro-decision ledger template
  (`decisions-ledger.md`) with ownership tags, and A3 multi-agent dispatching
  conventions in `ai-collaboration.md`.
- `sv-idea`: added `sv-idea-brainstorm` (5-lens blind A/B/C fan-out,
  Abstraction Ladder, 6 Reformulation Operators, Gentner/Boden, Type-A/Type-B
  split, anti-packaging), `ideation-operators.md`, `novelty-verdict-limits.md`,
  `kill-argument.md`, and clean-room Causal Design Card + 7-line Notation Gate
  in `empirical-and-theory-routes.md`.
- `sv-experiment`: added `sv-experiment-feasibility` (opt-in feasibility-first
  mode with Two Iron Laws, 3 scaling probes, fired kill criteria, human exit
  gate), `sv-experiment-anomaly` (4-phase root-cause investigation and
  3-failure stop), `exploration-tree.md` (`docs/exploration_tree.yaml` DAG
  with 4 provenance tags), and wired `bound-verification.md` + Box 4-gate into
  `sv-experiment-prereg` and `sv-experiment-numbers`.
- `sv-litreview`: added 4-tier Academic MCP retrieval hierarchy (`openalex`,
  `semantic-scholar`, `arxiv`), pattern-to-tool routing matrix, Stats/Causal
  discipline row, and batch `openalex.resolve_references` verification.
- `sv-review`: added `anti-sycophancy-gate.md` (K-round critic reset,
  Forced-Fresh Promotion with `omit_author_thinking=True`, 3-round escalation)
  to `sv-review-loop` and Step 7c Theory/Proof/Simulation Audit Gate to
  `sv-review-once`.
- `sv-supervisor`: added `decisions-ledger.md`, `writing-guardrails.md`,
  `consensus-cards.md`, and opt-in MIT PreToolUse hook `sv_guard.py`
  (`edit-checkpoint`, `append-only`, `tex-strict`).
- `sv-help`: registered `sv-prove` in `skill-map.md` and added Recipe 7
  (Theory breakthrough) and Recipe 8 (Statistics and causal journal submission)
  to `recipes.md`. Total: 13 groups, 64 sub-commands (79 skill directories).

### Added
- `sv-write-check`: checks one draft against the project's own writing
  rules. The rule files come from a new `writing:` block in `research.yaml`
  (`rules` for every draft, `by_path` per draft path, `checks` as shell
  commands, `record` for where new rules go). Mechanical checks run first;
  then a fresh reviewer subagent that sees only the rules, the draft and its
  sources returns findings, each naming the rule it breaks and its dated
  source, plus rule conflicts and candidate rules. Only the fixes the user
  picks are applied. Routed from `sv-write`; added to the "Review before
  sending" recipe. Generalised from the vault skill `write-check` in the
  Hanzhong Liu research vault (2026-12-13).

### Changed
- `sv-help` has two modes. A which-skill or map question still gets names,
  a recipe, one example prompt, and a link. A task now gets a plan table
  (step, skill, main thread or subagent, input and output, what the user
  decides) with checkpoint rows, and nothing runs until the user replies
  in chat. On go, `sv-supervisor-mode` runs the confirmed rows (new step 0)
  and stops at each checkpoint. Recipes moved from `skill-map.md` into
  `skills/sv-help/references/recipes.md` as plan-table templates: written
  report to an advisor, understanding papers before a deadline, review
  before sending, weekly report, connect papers to the project.
- `sv-supervisor-help` is renamed `sv-help`: one model-visible skill that
  owns the procedure and `references/skill-map.md`, no longer a slash-only
  sv-supervisor sub-command. The sub-command count is 54.

### Added
- `sv-supervisor-help` and `sv-supervisor-mode`, slash-only sub-commands.
  Help answers which skill and does not start the work. Mode fuses
  existing skills to carry out a research step and does not restate them.
  The sub-command count is 53.
- `sv-write-humanize-zh` and `sv-write-panel`. Chinese academic de-AI rules
  live in `skills/sv-write/references/humanize/zh.md` (syntax, claim
  boundaries, grants, and a mined style). The panel starts three reviewers
  that do not see each other, then merges one draft. Article order: translate
  only when Chinese must become English, then the panel, then
  `sv-write-humanize-audit`. The sub-command count is 55.

### Added (plugin packaging, version 3.1.0)
- Repo is installable as the `sv-skills` plugin: root `plugin.json` (Agent
  Plugins), `.cursor-plugin/plugin.json`, `.claude-plugin/plugin.json` and a
  one-plugin `.claude-plugin/marketplace.json`. Skills stay in `skills/`
  with ADR 0021 flat names. INSTALL.md documents Claude, Cursor and Codex.
- Codex plugin: `.codex-plugin/plugin.json` and a local marketplace at
  `.agents/plugins/marketplace.json` (`codex plugin add
  sv-skills@supervisor-skills-plus`) for machines without agent-sync. Codex
  skips skills under a folder with `.claude-plugin/`, so the old per-skill
  symlinks never loaded there.
- `scripts/sync_agent_links.py` now keeps one agent-sync link to the repo
  (`skills/sv-skills`), which Claude Code and Codex both load as the
  `sv-skills` plugin, and removes the per-skill links.

### Changed (identity: this library, not an upstream product page)
- Root docs present the repo as Yihua Yue / `easygl1der`'s `sv-*` skill
  library. HKUSTDial / SuperY / 港科广 marketing, WeChat QR codes, and
  install prompts that pointed at `HKUSTDial/Supervisor-Skills` are gone.
  Required attribution for the included handbook curriculum and vendored
  third-party code stays in `LICENSE`, `THIRD_PARTY.md`, and
  `handbook/README.md`.
- Removed unused bulk that no skill loaded: `docs/handoff/` archives
  except the three files cited as `up:docs/handoff/...`, `docs/plans/`,
  `notes/09-implementation-conventions.md` (durable bits folded into
  `CONTRIBUTING.md`), the unused companion lecture PDF, unused WeChat
  images, and unused `.webp` duplicates under `assets/`.

### Changed (ADR 0021: skill groups)
- The 26 skills are regrouped into twelve `sv-` groups plus `research-core`.
  Each group has one auto-invocable entry `sv-<group>` that routes and says
  which sub-command it chose, and slash-only sub-commands
  `sv-<group>-<name>` (`disable-model-invocation: true`), 50 in all. Names
  are identical in Claude Code and Cursor. Old SKILL.md bodies are kept
  verbatim as `references/procedure.md` files with a `Moved from` header;
  references duplicated across skills now live once per group.
- Old to new names: `research-supervisor`, `research-records`,
  `lessons-harvest` -> `sv-supervisor` (`-brief`, `-init`, `-records`,
  `-harvest`); `paper-quickread` -> `sv-quickread` (`-card`, `-style`);
  `study`, `research-bridge` -> `sv-study` (`-quick-explain`, `-paper`,
  `-chapter`, `-visual-explain`, `-drill`, `-bridge`); `idea-evaluator` ->
  `sv-idea` (`-evaluate`, `-fatal-flaws`); `deep-research` ->
  `sv-litreview` (`-survey`, `-map`); `proposal-writer` -> `sv-proposal`
  (`-kaiti`, `-grant`, `-statement`); `experiment-workflow` ->
  `sv-experiment` (`-freeze`, `-runs`, `-numbers`, `-replication`);
  `paper-writer`, `intro-drafter`, `tech-paper-template`,
  `benchmark-paper-template`, `paper-polish`, `deai-writing`, `style-mine`
  -> `sv-write` (`-skeleton`, `-intro`, `-section`, `-polish`,
  `-translate`, `-critique`, `-humanize-paper`, `-humanize-report`,
  `-humanize-slides`, `-humanize-letter`, `-humanize-audit`, `-style-mine`,
  `-style-apply`); `figure-designer`, `drawio-reconstruction` and the study
  visual kit -> `sv-figure` (`-design`, `-drawio`, `-plot`, `-tikz`,
  `-html`, `-poster`, `-explain`); `pre-submission-reviewer`, `check-loop`
  -> `sv-review` (`-once`, `-loop`); `feedback-to-revision`,
  `rebuttal-guidance` -> `sv-feedback` (`-revise`, `-guidance`,
  `-rebuttal`); `group-beamer` -> `sv-slides` (`-weekly`, `-talk`);
  `vibe-research-workflow` -> `research-core`
  `references/core/ai-collaboration.md` and `references/vibe/`.
- `research-core` is hidden from the slash menu (`user-invocable: false`)
  and stays model-invocable. The eleven always-visible descriptions are at
  most 60 words.
- `sv-figure-plot`, `sv-figure-html` and `sv-figure-poster` only combine
  existing rule files; the poster sub-command says that no poster-specific
  rules exist yet.
- Skills are maintained in this repository (not synced from another org).
  `handbook/` remains as cited source curriculum (see `handbook/README.md`).

### Added
- `sv-experiment-prereg`: pre-registration of confirmatory analyses (estimand,
  hypotheses, exact primary analysis, decision rule, stopping, multiplicity)
  frozen as a git commit, with an audit (FROZEN, STAMP, INTEGRITY,
  CHRONOLOGY, DATA) before any confirmatory claim; unregistered analyses are
  exploratory. Vendors `prereg.sh` from K-Dense-AI/science-superpowers (MIT).
  Implements research-core IN-09 and, for causal work, CI-01. Chosen after a
  2026-10-19 survey of external hot skills (the survey file was later removed).
- `scripts/sync_agent_links.py`: plans (dry run by default) or applies the
  committed relative links in an agent-sync tree plus a per-machine
  `external/` link; never touches entries it did not create.
- `scripts/lint_skills.py` group rules: entry descriptions at most 60 words
  and bodies at most 120 lines; sub-commands slash-only, at most 100 lines
  (`sv-figure-drawio` exempt), listed in their entry's routing table; every
  routed name exists; `See: ../<skill>/references/...` pointers resolve.
- `scripts/install.sh` removes links into this repo whose skill no longer
  exists.
- `group-beamer` (now `sv-slides`): Beamer decks for group meetings in two modes, `weekly-report`
  (with the `progress` variant; loads last week's next steps from the
  research-records log and marks them done / partial / dropped) and a critical
  `paper-talk` (paper card, ranked identifying assumptions, results without
  causal verbs, reproducibility slide, closing discussion question); advisor
  or peer audience; Moloch (installed), vendored SimplePlus and an own
  SYSU-like theme; `build.sh`, `check_log.py` (boxes mapped to pages,
  undefined citations and references), `lint_deck.py`, `render_pages.sh`,
  `export_notes.py`. ADR 0020. `research-records` Task 8 and the research-core
  `group-meeting-log.md` template store each meeting.
- `group-beamer` evals compiled with TinyTeX (`evals/2026-10-17-weekly/`,
  `evals/2026-10-17-paper-talk-sdid/`). Fixes found by the run: scripts were
  not executable; `check_log.py` reported warnings on the previous page;
  `export_notes.py` numbered notes by order instead of by frame and kept
  LaTeX escapes; `build.sh` picked a theme from comments; the Moloch wrapper
  now fills blocks so decision questions show as a box; the weekly skeleton
  gained a kill-criterion column and lost an unsourced number;
  `render_pages.sh` uses `pymupdf` instead of the deprecated `fitz`.
  `lint_deck.py` exempts frames marked `% gb:text-ok <reason>` from the
  text-only share, and the sample decks lost their filler formulas.
- `deai-writing` `slides` profile: Beamer detection, a `slides` column in the
  tolerance matrix, and protected deck elements in the editing contract.
- `style-mine` intake without MCP: `scripts/intake_search.py` (Crossref +
  OpenAlex; Semantic Scholar with a key) searches the top-4 statistics
  journals or an author and filters a publication list into exemplars;
  append-only queue, human-gated promotion. Author profiles and the
  author/venue conflict table (`references/author-profile.md`). ADR 0018.
- Light polish of `research-bridge` and `proposal-writer` (architecture
  unchanged): process/pipeline common breaks; a non-estimator bridge eval
  (`evals/general-process/`); `references/zh-kaiti-register.md` for Chinese
  kaiti sentence frames; Evals sections and ADR 0016 cross-links.
- Plan for causal style mining and top-4 stats journal monitoring (working
  notes later removed from the tree; ADR 0018 remains): ranked intake
  (Crossref + OpenAlex recommended; Apify not default), external style-skill
  borrow list. Promote gate unchanged. No skill rewrites; no daily auto-merge
  into research-core.

- Reading-and-learning layer that works without `research.yaml`:
  `paper-quickread` (nine-section quick read, `--style` style card,
  `check_quickread.py`, append-only `index_append.py`), `study`
  (understanding-first protocol, three-layer diagnosis, learner profile in a
  separate study vault via `vault.py`, paper / book / concept modes, HTML
  visual kit with steppers and a render checker), `research-bridge`, and a
  literature-map mode in `deep-research`.
- `proposal-writer` for thesis proposals, research plans and grant
  applications.
- `research-core` `inputs-mineru.md` (MinerU-only input, precision CLI route,
  stop on failure, table readability gate) and filled `fields/causal.md` and
  `fields/stats.md` candidate rules.
- Eval runs with real outputs in `skills/study/evals/` (SDID paper, Murphy
  PML1 ch. 4, Lomuto partition stepper, literature map) and, after the
  2026-10-17 polish, bridge/proposal cards under each skill's `evals/`.
- `THIRD_PARTY.md` at the root; ADRs in `docs/adr/`.

### Removed
- `skills/journal-adapt/` pointer stub; `style-mine` is the only name (ADR 0019).

### Changed
- Bridge and proposal eval cards moved from `skills/study/evals/{bridge,proposal}/`
  to `skills/research-bridge/evals/` and `skills/proposal-writer/evals/`;
  old paths keep README pointers. Shared SDID reading notes stay under
  `skills/study/evals/reading/`.
- NSFC 2026 three-part body cited from official NSFC pages (2026-10-17);
  NSF/ERC/NIH page counts treated as examples to verify against the current
  PAPPG / Information for Applicants / FOA. Heilmeier re-checked on the
  DARPA page the same day.
- Bridge literature entries marked confirmed where a DOI or publisher page
  was checked; Cartwright and Hardie remains candidate (book, full text not
  verified).
- `journal-adapt` merged into `style-mine` (Dissect / Accumulate / Apply);
  `skills/journal-adapt/` is now a pointer.
- `research-supervisor` routes reading and learning requests by intent before
  stage.
- Study kit `drawDAG`: edge labels as layout nodes (`labelsAsNodes`), per-node
  radius and `fitLabels`, `spacing`, and arrowheads spread around a node that
  many edges enter.

## [3.0.0-plus] - 2026-10-13

Supervisor-Skills Plus, private fork of HKUSTDial/Supervisor-Skills.

### Upstream sync

- Forked from upstream `main` at `5f9432d` (2026-10-12).
- `sv-figure-drawio` takes upstream branch `chore/sync-drawio-reconstruction`
  (`090587e`, still unmerged upstream as PR #13): separate fresh producer and
  reviewer agents, icon and reconstruction repair loops,
  `validate_review_result.py`, contract tests and four new example cases.
  The hard-coded `~/.codex` helper paths are replaced with `$SKILL_DIR`; the
  fork's name, `disable-model-invocation`, Step 0 and layout/icon-sourcing
  steps are kept.

### Added

- `research-core`: core rules (claims and evidence, body text, de-AI
  contract, feedback loop, figures, records, integrity, precedence and source
  formats), field profiles (`se` evidenced; `ai-ml`, `math` partial; `stats`,
  `causal` stubs), venue profiles (`fse` draft, template), nine checklists
  with sourced items and a candidate/confirmed/deprecated lifecycle, expert
  notes store, project templates (`research.yaml`, STATUS, TODO, ADR, log,
  guidance record, response table, claim ledger, runs log, data manifest).
- New skills: `research-supervisor`, `experiment-workflow`, `journal-adapt`
  (vendored from the owner's skill, MIT), `deai-writing` (merge of three de-AI
  skills; includes MIT text from avoid-ai-writing by Conor Bronsdon),
  `check-loop`, `feedback-to-revision`, `research-records`,
  `lessons-harvest`.
- Scripts: `check_checklists.py`, `check_sources.py` (resolves every
  `[src: ...]` against notes, upstream files and the private evidence
  archive), `install.sh` (symlink install for Claude Code, Codex, Cursor with
  backup of retired local skills), and per-skill scripts (PDF comment
  extraction, marker listing, guidance review, sync guard, span guard,
  numbers check, anonymity grep, data manifest, icon index, TikZ render,
  rule-candidate finder, session brief, paper scaffold).
- Handbook case 6.4 (zh/en): anonymized process case of an empirical SE paper.
- `INSTALL.md`, `DESIGN.md`, `PROGRESS.md`, evidence notes in `notes/`.

### Changed

- Strengthened upstream skills: `paper-writer`, `intro-drafter`,
  `paper-polish`, `pre-submission-reviewer`, `rebuttal-guidance`,
  `idea-evaluator`, `figure-designer`, `drawio-reconstruction`; descriptions
  of `tech-paper-template` and `benchmark-paper-template` now state their
  AI/ML and systems scope. `vibe-research-workflow` links to records and
  experiments.
- `paper-polish/references/ai-tone-guardrails.md` (canonical) now includes
  the extra words flagged by `pre-submission-reviewer`; copies re-synced.
- `CONTRIBUTING.md`: this fork allows a `Co-Authored-By` trailer in commits;
  sourcing and anonymization rules for research-core.

## [2.1.0] - 2026-07-10

### Added

- Added `drawio-reconstruction`, an MIT-licensed skill adapted from
  `sxy1499894281/drawio-reconstruction-skill`, for reconstructing
  reference images into editable Draw.io files with PNG previews and
  visual audits.
- Three skills ported back from our Doubao adaptation practice, where
  they were built and field-tested (all original content):
  - `paper-writer`: evidence-gated drafting of any section or a full
    manuscript. Factual claims trace to the user's materials, verified
    retrieval, or field common knowledge; model memory is never a
    source; delivered prose carries zero placeholder tags; citations
    pass an independent verification ladder (fresh-context sub-agent,
    same-context API grounding, or closed book with disclosure).
  - `paper-polish`: meaning-preserving language polish with a hard
    faithfulness rule (meaning-risk edits are flagged, never silent),
    AI-tone removal, claim calibration, and Chinese-to-English
    rewriting.
  - `deep-research`: survey-grade literature investigation with frozen
    research questions, multi-perspective search, per-citation
    verification (grey zone means unused), MECE synthesis with
    in-sentence cross-comparison, and six internal quality gates.
- `idea-evaluator`: substitute evaluation frameworks for non-STEM
  paradigms (`references/domain-evaluation-frameworks.md`), scoring
  discipline (data-or-mechanism grounds, mechanism-based high scores
  with a named validation experiment), attribution discipline, a
  retrieval-grounded novelty check, and a data-refuted-mechanism
  short-circuit rule.
- `scripts/check_shared_sync.py`: shared reference files are duplicated
  per consuming skill with a canonical header; this checker enforces
  parity.

### Changed

- Repository layout flattened: skills moved from
  `plugins/phd-research/skills/` to top-level `skills/` (the plugin
  nesting was vestigial; no plugin manifest ever existed), the English
  handbook mirror moved from `docs/en/handbook/` to top-level
  `handbook-en/`, and images moved from `assets/images/` to `assets/`.
  All links, the linter, and the sync checker updated; the
  handbook-resync image-rewrite convention now targets `../../assets/`.
- `intro-drafter` now outputs six paragraphs of Introduction prose by
  default (the flowchart becomes an internal scaffold; the classic
  outline remains available on explicit request), never fabricates
  running examples, and inherits the shared evidence discipline.
- `pre-submission-reviewer` gains a paradigm-and-venue-fit step
  (review emphasis switches across STEM, humanities, empirical social
  science, finance/economics, and law), retrieval-grounded novelty and
  citation-completeness checks, an attribution-isolation check, and a
  severity-honesty rule; the integrity gate runs silently.
- `vibe-research-workflow` stance precisified: fabrication is
  forbidden, drafting is not. Drafting requests route to the drafting
  skills under the shared evidence discipline, with disclosure and
  author-verification duties restated.
- Delivery philosophy across evaluator skills: integrity gates run
  silently and surface as findings instead of printed gate reports.

### Fixed

- Restored `## Integrity gate` sections in six SKILL.md files
  (`intro-drafter`, `pre-submission-reviewer`, `figure-designer`,
  `idea-evaluator`, `tech-paper-template`, `vibe-research-workflow`)
  byte-for-byte from commit `6527860~1`; forward references from each
  Step body now resolve.
- Removed orphan closing triple-backtick at EOF of those six files.
- Neutralised eleven references to the nonexistent
  `disruptive-innovation-scout` skill by redirecting to
  `handbook/02_Idea_Generation/2.3`.
- Corrected three stale `../../1_Guide/...` hyperlinks in
  `handbook/03_Paper_Writing/3.2` to use relative `../06_Case_Studies/`.

## [2.0.1] - 2026-04-20

Curriculum re-sync per upstream methodology author. The `handbook/` tree
is re-aligned with the current `HKUSTDial/PhD.Skills/1_Guide/` master,
which had drifted since v2.0.0 (new passages, new figures, renamed PDF).

### Changed

- All 18 handbook MD files re-synced verbatim from upstream. The only
  local edit is an image-path rewrite `../../images/` ->
  `../../assets/images/` to preserve the Supervisor `assets/` layout;
  chapter-local refs (`./assets/5.1_vibe_research/...`,
  `./assets/5.2_meeting_notes/...`) remain as upstream.
- Companion PDF renamed
  `handbook/01_Preliminary/博士生科研入门辅导_2023年8月.pdf` ->
  `博士生科研入门辅导.pdf` to match upstream. All references in
  `README.md` and `README.en.md` updated.
- `assets/images/intro_flowchart_board.png` updated to the current
  upstream revision.

### Added

- 10 image assets under `assets/images/`: `aflow_existing_vs_ours.png`,
  `alpha_sql_solution_overview.png`, `dense_body_layout_example.png`,
  `experiment_canvas_bad.png`, `experiment_canvas_good.png`,
  `lead_solution_overview.png`, `performance_teaser_example.png`, plus
  `.webp` variants for `aflow_solution_overview`,
  `intro_flowchart_alpha_sql`, `intro_flowchart`.
- 11 chapter-local assets for Chapter 5:
  `handbook/05_Vibe_Research/assets/5.1_vibe_research/image1..10.png`
  and `handbook/05_Vibe_Research/assets/5.2_meeting_notes/foundation_agents_vibe_research_overview.png`.

### Unchanged

- `plugins/phd-research/skills/` (seven anchor skills, per v2.0.0
  Guide/Skill decoupling rule).
- `docs/en/handbook/` (English mirror; content-level re-translation
  tracked separately).
- `scripts/`, `.claude-plugin/`, `CONTRIBUTING.md`, `LICENSE`, `llms.txt`.

## [2.0.0] - 2026-04-20

Structural reset per upstream methodology author. The human-readable
curriculum is restored to the original wording and layout from
`HKUSTDial/PhD.Skills` (master branch); the rewritten intermediate docs
shipped in v1.0.0 are removed.

### Changed

- `README.md` reverted to the master-branch narrative of PhD.Skills, with
  a project logo added and the file tree updated to reflect the new
  Supervisor-Skills layout.
- Chinese curriculum promoted from `archive/v1-source/1_Guide/` to the
  top-level `handbook/` directory, preserved verbatim.
- English curriculum re-translated from the restored Chinese handbook
  into `docs/en/handbook/`, replacing the v1.0.0 English overviews.
- License changed from CC BY 4.0 to **CC BY-NC-SA 4.0** to match the
  upstream methodology.

### Removed

- `docs/zh/foundations/`, `docs/zh/skills/*/overview.md`,
  `docs/zh/case-studies/`, `docs/zh/README.md` (intermediate Chinese
  documentation rewritten by the v1.0.0 maintainers).
- `docs/en/foundations/`, `docs/en/skills/*/overview.md`,
  `docs/en/case-studies/`, `docs/en/README.md` (English mirror of the
  removed Chinese docs).
- `archive/v1-source/` (content promoted to `handbook/` or obsolete).
- `README.en.md` v1.0.0 version (replaced by a new English mirror of the
  restored root README).

### Unchanged

- `plugins/phd-research/skills/` (seven anchor skills and their
  `references/`, `SKILL.md`, `HOW-TO-USE.md`).
- `scripts/lint_skills.py`.
- `.claude-plugin/` manifests.

## [1.0.0] - 2026-04-19

Initial public release of `Supervisor-Skills · 博导科研技能包`.

### Included

- Seven anchor skills under `plugins/phd-research/skills/` covering the full
  paper lifecycle:
  - `idea-evaluator`: five-dimension potential analysis, lifecycle-capability
    matching, fatal-flaws audit, paradigm-shift probing.
  - `vibe-research-workflow`: Vibe Coding / Figure / Writing tool choice and
    six behavioural rules.
  - `intro-drafter`: six-paragraph Introduction outline.
  - `tech-paper-template`: technical-paper thinking table plus four
    consistency checks.
  - `benchmark-paper-template`: five-pillar audit, six-part Introduction
    logic chain, Section 2-7 skeleton, and pre-submission checklist.
  - `figure-designer`: paradigm guidance for motivated, overview, and
    experimental figures, plus a universal quality checklist.
  - `pre-submission-reviewer`: five-dimension reviewer self-check with
    severity-tagged findings.
- Bilingual reader guides under `docs/en/` and `docs/zh/` covering paper
  quality foundations, per-skill long-form overviews, and three accepted-paper
  case studies (Alpha-SQL at ICML 2025, AFlow at ICLR 2025, LEAD at VLDB 2026).
- Preserved original Chinese curriculum at `archive/v1-source/`.
- SKILL.md structural linter at `scripts/lint_skills.py`.
- Chinese-primary `README.md` with English mirror `README.en.md`.
- CC BY 4.0 license.
