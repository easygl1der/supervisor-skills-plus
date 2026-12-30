# Adversarial Multi-Persona Review Panel

## Table of contents

1. Purpose and design principles
2. Two pre-draft self-skepticism laws
3. Step -1: Beyond-seed L1-L5 elevation and coupling stress test
4. Step 0: Negative-results firewall and equal-depth alignment
5. Round 1: Four cold-start incompatible-incentive personas
6. Immutable issue ledger and controlled rework
7. Round 2: Dual-track exit gate and hard stop
8. Thinking-process authenticity checklist
9. Sources

## 1. Purpose and design principles

This workflow replaces optimistic single-pass reviews and endless circular
revisions with a monotone, auditable adversarial review loop. Use it before
delivering a research framework, multi-route comparison, paper outline,
rebuttal, or major theoretical conclusion.

Core invariants:

1. **Self-skepticism before delivery.** Surface flaws and test strong rescue
   variants before handing work to an advisor, co-author, or venue referee.
2. **No premature death sentences.** Never bury an idea or method after
   testing only its naive version.
3. **No narrative deltas.** Every claim of improvement or regression requires
   paired, reproducible same-seed evidence and a mutation check.
4. **No oscillation.** An immutable issue ledger, fixed edit order, and span
   guard prevent circular churn across rounds.
5. **No score averaging.** Personas pursue incompatible incentives and
   report separate findings instead of a mushy composite score.

## 2. Two pre-draft self-skepticism laws

### Law 1: Steelman-variant ladder (`A -> A' -> A''`)

Before labeling any method, prior work, or candidate direction as "dead",
"impossible", or "strictly worse than B":

1. Name the exact naive version `A` that failed (for example, unregularized
   estimator, nominal design probability, or fixed-bandwidth surrogate).
2. Construct and execute at least one or two strongest natural rescue
   variants `A'` and `A''` (for example, ridge regularization, exact
   conditional assignment weights, adaptive bandwidth, or post-treatment
   exact randomization test).
3. Allow only two honest conclusions:
   - *Naive fails, strong variant survives*: document the exact operating
     regime where `A'`/`A''` works and the new boundary where it still breaks.
   - *`A`, `A'`, and `A''` all fail*: record an executable counterexample and
     the root mathematical mechanism in the project negative-results log.

### Law 2: Paired evidence-delta rule

Whenever claiming that a revision or new method helps (or that a bottleneck
hurts performance):

- Run Before and After inside the same script, with the same fixed random
  seed, data-generating process, or benchmark split.
- Report the full diagnostic suite rather than a single favorable scalar
  (for statistical inference: bias, SD/RMSE, mean and median variance ratio,
  empirical coverage, interval width, and negative-variance rate; never use
  expectation-level conservatism as a substitute for coverage).
- Pair every exact finite enumeration or algebraic identity check with an
  **able-to-fail mutation test**: intentionally perturb one term and verify
  that the checker fails loudly.

## 3. Step -1: Beyond-seed L1-L5 elevation and coupling stress test

Do not trap framing inside an assigned reading pack or local patches around
prior drafts:

1. **Classify innovation altitude (L1-L5):**
   - **L1 (Paradigm or causal architecture):** reshapes the problem
     definition, identification architecture, or experimental mechanism.
   - **L2 (New estimand and structural theory):** introduces a sharp causal
     decomposition, uncovers a fundamental structural barrier, and provides
     matched theory (typical top-journal sweet spot).
   - **L3 (Core inference or algorithmic tool):** improves CLT, optimal
     conservative variance, cross-fitting, or estimator efficiency under a
     fixed estimand and design.
   - **L4 (Incremental patch or special case):** tweaks weights, closes a
     single-parameter edge case, or generalizes an index without a new
     barrier (rarely carries a top venue alone).
   - **L5 (Engineering tweak):** swaps kernels, adds heuristic pruning, or
     tunes hyperparameters.
2. **Out-of-seed scouting:** if every candidate sits at L3-L4, dispatch an
   independent fresh scout to scan recent top venues (past 5 years) and
   current preprints for genuine L1-L2 alternatives, returning at least one
   executable minimal check.
3. **Coupling stress test and neighbor check:** whenever combining two
   modules that look sound in isolation, run a joint stress test for harmful
   interactions (for example, centering versus conservative variance, or
   negative correlation versus cross-term bias). Check the exact theorem or
   experiment boundaries of the closest 3 to 5 neighboring papers before
   entering blind review.

## 4. Step 0: Negative-results firewall and equal-depth alignment

- Scan the project's negative-results log (if present, such as
  `knowledge/NEGATIVE-RESULTS.md`) and run the early fatal-flaws gate
  (`sv-idea-fatal-flaws`) to avoid repeating falsified paths.
- **Equal-depth alignment:** when comparing candidate routes (such as Route A,
  B, and C), bring every route to comparable mathematical and executable
  verification depth first. Never pit a fully drafted favorite against a
  two-sentence sketch.
- **Exploratory research cluster vs converged manuscript:** when the owner asks
  for a divergent research plan or idea map, keep parallel branches radiating
  from the core problem with equal visibility and open sub-questions; present
  Paper 1 / Paper 2 cuts as a reference table rather than silently collapsing
  the workspace into a single converged manuscript draft.

## 5. Round 1: Four cold-start incompatible-incentive personas

Spawn four physically isolated read-only reviewers with
`omit_author_thinking=True` (no chat transcript, no author rationale, no
prior review threads). **Never average their verdicts.**

| Persona | Incompatible incentive | Required output |
|---|---|---|
| **P1: Minimalist paradigm breaker** | Cut bloat, split composite papers, ask which simpler baseline makes the proposal redundant | Minimal split plan plus one killer simpler-baseline rebuttal |
| **P2: Proof and assumption auditor** | Catch line-level algebra bugs, hidden regularity conditions, and cross-module assumption clashes | Exact line citations, formula gap, or runnable counterexample |
| **P3: Subfield historian judge** | Prevent repackaging and missing citations (**hard rule:** no CRITICAL novelty veto without naming a published paper) | Exact prior work names, differing axis, and unread-source list |
| **P4: Applied reality, provenance, and authenticity auditor** | Stress-test under realistic sparse/skewed regimes; audit 3-tier data provenance (pure math / pure synthetic / public-topology semi-synthetic, zero real-data overclaiming, deterministic seeding, zero scratch paths, JSON-driven plots); audit thinking-process authenticity | One decisive regime falsification, data-provenance & reproducibility audit, plus cut-only authenticity list |

Log every finding in an immutable ledger (`LEDGER.md`) using id
`CL-r<round>-p<persona>-<nn>`, severity `BLOCKER`, `MAJOR`, or `MINOR`, exact
location (`file:line` or equation/table label), and a falsifiable acceptance
criterion.

## 6. Immutable issue ledger and controlled rework

1. **Fixed edit order:**
   `(1) mathematical and logical errors` -> `(2) literature attribution and
   scope splitting` -> `(3) cut-only de-AI pass (output length <= input
   length; reject expansion)` -> `(1R) regression check on edited spans` to
   confirm no hedge or regularity condition was accidentally dropped.
2. **Anti-oscillation lock:** run `sv-review-loop/scripts/span_guard.py` (or
   an equivalent word-level diff guard) to block patches that revert locked
   fixes from an earlier round. If two same-level rules conflict, halt
   automatic edits and mark `ESCALATED_BLOCKED` for the human owner.
3. **Ledger status updates:** mark each item `FIXED_VERIFIED` (with new code
   or proof evidence), `DEFERRED_TO_PAPER2`, or `DISPUTED_FOR_HUMAN`. Never
   delete or rewrite prior ledger entries.

## 7. Round 2: Dual-track exit gate and hard stop

- **Track A (stateful regression auditor):** inspect `LEDGER.md` and the
  `v1 -> v2` diff to confirm every `BLOCKER` and `MAJOR` item is resolved
  substantively (not masked by softer wording) with zero regressions.
- **Track B (brand-new cold-start area chair):** set `FORCED_FRESH_PENDING`
  and spawn a fresh reviewer with `omit_author_thinking=True`. Pass ONLY the
  current draft (`draft_v2.md`), stripped of logs, fix lists, and author
  commentary. Never allow a stateful reviewer to declare `CLEAN_PASS` alone.
- **Track C (cold-start outsider visual, terminology, and reading-order gate,
  required whenever figures or multi-document research clusters are
  delivered):** without author context, inspect every rendered figure image
  visually, verify zero internal archive IDs or machine-translated jargon,
  verify self-explanatory axes/captions/provenance, and confirm that reading
  guides follow cognitive climbing order (core problem and main methods first,
  exhaustive literature tables and compliance/DGP appendices after).
- **Allowed verdicts:** `CLEAN_PASS`, `REVISE`, or `ESCALATED_BLOCKED`.
- **Hard stop:** `max_rounds = 3`, with a fresh critic reset every 2 rounds.
  Surface **at most 3 irreducible decision forks** to the human owner, each
  with default recommendation, upside, and cost.

## 8. Thinking-process authenticity checklist

Experienced referees spot synthetic drafts less by vocabulary than by
unnatural reasoning structure. Check every item before release:

1. **Break `1:1:1:1` symmetry:** real research is uneven; avoid mapping every
   motivation to exactly one theorem, one subsection, and one table row.
2. **Asymmetric stance test:** reject false balance; state plainly which idea
   carries the main contribution and which parts play supporting roles.
3. **Cut phantom self-defense:** keep only objections a referee would ask on
   first read and answer with evidence (at most two inline defenses in the
   body). Delete unprompted defensive disclaimers.
4. **Paragraph-shuffle and information-gain test:** if two paragraphs can be
   swapped without breaking the argument, they form a list rather than a
   proof or narrative. Cut transition filler and preview/recap echoes.
5. **Human-presence quartet:** retain at least one rejected design choice
   with its concrete reason, one mechanism-level failure, one dead end that
   redirected the project (linked to the negative-results log), and one
   falsifiable judgment call owned by the authors.
6. **Cut-only rule:** the de-AI pass must tighten the prose; revert any pass
   that increases total length.

## 9. Sources

- `user:2026-12-30` (generalized cross-domain synthesis of a multi-persona
  adversarial review workflow)
- `up:skills/sv-review-loop/references/anti-sycophancy-gate.md`
- `up:skills/sv-review-loop/references/round-procedure.md`
- `up:skills/sv-idea/references/fatal-flaws.md`
