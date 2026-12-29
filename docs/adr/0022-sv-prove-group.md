# ADR 0022: Add `sv-prove` group, adversarial proof and review gates, ideation/feasibility sub-commands, and optional PreToolUse guardrails

Status: accepted
Date: 2026-12-29
Deciders: owner (2026-12-29 academic skills fusion review), autonomous worker (drafted)

## Context

ADR 0021 reorganized the library into twelve `sv-` groups plus `sv-help` and `research-core`. While writing, empirical software engineering, reading, and slides were well covered, four research gaps remained for statistical theory, design-based causal inference, and mathematical proof work:

1. **No dedicated theorem-and-proof lifecycle group.** Theory design, proof drafting, adversarial proof checking, structured gap repair, assumption relaxation, and post-approval exposition lived only as brief notes in `fields/math.md` and `sv-idea/references/empirical-and-theory-routes.md`.
2. **Sycophancy and verification gaps in multi-round checking.** Stateful reviewers can drift into polite approval after author revisions, and non-formal reviews risked over-claiming verification without a machine-checked Lean 4 kernel or exact arithmetic falsification. Meanwhile, cloud Lean 4 verification via AXLE (`https://axle.axiommath.ai`) and Mathlib search via LeanExplore (`https://www.leanexplore.com/mcp`) now allow sub-second formal verification with zero local Lean installation.
3. **Divergent ideation, feasibility benchmarking, and anomaly root-causing were missing.** `sv-idea` started at evaluation (killing ideas too early on proximity alone) and `sv-experiment` jumped straight from freeze to pre-registration without an opt-in feasibility-first mode or an anomaly root-cause gate.
4. **Lightweight project records and guardrails.** Heavy architectural forks belong in `docs/adr/`, but everyday research micro-decisions, three-tier consensus tags (`consensus` / `sourced` / `contested`), and opt-in PreToolUse edit checkpoints and append-only log guards were absent.

## Decision

1. **Add a 13th `sv-` group `sv-prove` with six slash-only sub-commands** (`disable-model-invocation: true`, obeying ADR 0021 line and word caps):
   - `sv-prove` (auto-invocable entry, routing table)
   - `sv-prove-design` (paper-type split `THEORY` / `METHODOLOGY` / `APPLICATION` + mandatory literature anchoring)
   - `sv-prove-draft` (AlphaProof 5-stage pipeline, strict `\unproven{}` / `\leanproved{}` discipline, named-class-attribution gate, obligation ledger)
   - `sv-prove-audit` (S0-S3 computed severity, 5 canonical failure certificates, T1-T4 assumption load-bearing audit, Compute Node CAS/numerical falsification, K-round critic reset + Forced-Fresh Promotion, Cloud Lean 4 via AXLE + PaperLib Axiom Ledger)
   - `sv-prove-repair` (Phase A L1-L3 exhaustion before Phase B L4-L5 semantic edits, change logs, Repair Closure Matrix)
   - `sv-prove-sharpen` (`[Data | Framework | Regime]` relaxation pathways paired with the Original Assumption Challenge Ledger)
   - `sv-prove-readability` (post-approval 6-layer exposition pass with Prime Invariant: never alter mathematics)
   - Shared `skills/sv-prove/references/` (including `bound-verification.md` shared with `sv-experiment-numbers` via sibling pointer) and MIT stdlib-only scripts `proof_gap_scan.py` and `lean_cloud_verify.py`.

2. **Expand `sv-idea` and `sv-experiment` with three slash-only sub-commands**:
   - `sv-idea-brainstorm` (5-lens parallel fan-out, blind A/B/C comparison, creative operators, Type-A/Type-B split, anti-packaging) plus shared `novelty-verdict-limits.md`, `ideation-operators.md`, `kill-argument.md`, and a clean-room Causal Design Card + 7-line Notation Gate.
   - `sv-experiment-feasibility` (opt-in only, Two Iron Laws, minimal E2E runner, 3 scaling probes with fired kill criteria, human exit gate) and `sv-experiment-anomaly` (root-cause before adjustments, convenient-anomaly rule, 3-failure stop), plus `exploration-tree.md`.

3. **Upgrade `research-core`, `sv-litreview`, `sv-review`, `sv-supervisor`, and `sv-help`**:
   - `research-core`: fix `stats.md`/`causal.md` `stub` -> `partial` table drift; add `checklists/proofs.md` (`PR-01`..`PR-10`), `T`/`E`/`TL` bound verification ledger, JASA/AoS/JRSS-B design-based causal rules (including interference randomization-vs-clustering warning), 3-tier epistemic consensus tags (`consensus` / `sourced` / `contested`), micro-decision ownership ledger (`you decided` / `AI decided`), and A3 multi-agent dispatching conventions.
   - `sv-review`: add K-round critic reset, Forced-Fresh Promotion (`omit_author_thinking=True`), 3-round escalation, and conditional theory/simulation audit gate.
   - `sv-supervisor`: add micro-decision ledger, 3-tier consensus cards, and opt-in MIT PreToolUse hook `sv_guard.py` reading CC-BY-NC-SA-4.0 checkpoint prose from `writing-guardrails.md`.
   - `sv-litreview`: add 4-tier Academic MCP retrieval hierarchy (`openalex`, `semantic-scholar`, `arxiv`).
   - `sv-help`: register `sv-prove` and add Recipe 7 (Theory Breakthrough) and Recipe 8 (Stats and Causal Journal Submission).

4. **Strict licence boundaries**:
   - MIT sources (`stat-theory-skills`, `theorist-toolbox`, `proof-council`, `Auto-claude-code-research-in-sleep`, `AI-Research-SKILLs`, `science-superpowers`, Ducktor code) are attributed in `THIRD_PARTY.md` with MIT licence files beside adapted Python scripts.
   - Ducktor text (`CC-BY-NC-SA-4.0`) matches this repository's licence; hook prose stays in Markdown references, never hardcoded in MIT scripts.
   - `Auto-Empirical-Research-Skills` (`CC-BY-SA-4.0`, share-alike incompatible with `CC-BY-NC-SA-4.0`) is strictly ideas-only clean-room rewritten with zero copied text or code.

## Consequences

- Always-visible entries grow by exactly one (`sv-prove`, from 12 to 13 groups plus `research-core` and `sv-help`). Sub-commands grow from 54 to 63 (all `disable-model-invocation: true`, so they do not crowd auto-selection).
- Zero local Lean installation is needed on laptops; `lean_cloud_verify.py` verifies Lean 4 proofs against AXLE in under a second and enforces `okay and not failed_declarations` plus standard axioms.
- All new checklist items start at `Status: candidate` per `precedence.md` section 5 until confirmed across projects.

## Do not

- Do not copy text or Python code from CC-BY-SA-4.0 repositories (`Auto-Empirical-Research-Skills`).
- Do not claim formal verification without a zero-`sorry`, statement-matched Lean 4 kernel pass.
- Do not bypass `sv-prove-audit` or `sv-review-loop` Forced-Fresh Promotion on stateful approval alone.

## Sources

- `gyf9712/stat-theory-skills@018420f` (MIT)
- `morankor/theorist-toolbox@d074468` (MIT)
- `eth-sri/proof-council@1fcd5e5` (MIT)
- `HKUSTDial/Ducktor@79b0716` (CC-BY-NC-SA-4.0 text / MIT code)
- `wanshuiyin/Auto-claude-code-research-in-sleep` (MIT)
- `Orchestra-Research/AI-Research-SKILLs` (MIT)
- `K-Dense-AI/science-superpowers` (MIT)
- `brycewang-stanford/Auto-Empirical-Research-Skills` (CC-BY-SA-4.0, ideas only, clean-room)
- `AxiomMath/axiom-lean-engine` (AXLE, MIT client) and LeanExplore MCP
