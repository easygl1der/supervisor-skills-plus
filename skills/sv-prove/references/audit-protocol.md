# Adversarial proof audit protocol

## Contents

1. Statement gate, Cheap-Fatal-First funnel, and restatement drift
2. S0-S3 computed severity matrix
3. Five canonical failure certificates
4. Dual-mode critic: K-round reset and Forced-Fresh Promotion
5. Erratic genius cross-model triage
6. Compute Node numerical and CAS falsification
7. Anti-agreeableness and 3-round escalation
8. Honest verification labels and Dual-Axis decoupling
9. Sources

## 1. Statement gate, Cheap-Fatal-First funnel, and restatement drift

Before inspecting line-by-line algebra, follow the **Cheap-Fatal-First
Verification Funnel** on one theorem or tight lemma cluster at a time (never
20+ pages in one context):

1. **Toy counterexample & reduction first:** Test a 3-4 unit exact-arithmetic
   instance to kill broken claims early and run a 5-line algebraic reduction
   check against incumbent baselines.
2. **Statement gate & 6-type restatement drift check:** Verify every
   hypothesis, domain, norm, constant dependence, and quantifier order is
   explicit inside the theorem statement (PR-01), and verify prose/abstract
   restatements introduce none of the six drift types: (a) dropped quantifier
   or regime qualifier, (b) strengthened conclusion, (c) unproved primitive
   condition advertised as proved, (d) estimand-to-estimator conflation,
   (e) rate or scaling mismatch, (f) wrapper/reduction labeled end-to-end.
3. **Provability triage:** Classify the theorem before deep checking:
   - `PROVABLE AS STATED`: statement appears true; proceed to full line check.
   - `PROVABLE AFTER WEAKENING`: likely false as stated, true under an
     identifiable extra condition or weaker bound.
   - `NOT CURRENTLY JUSTIFIED`: counterexample found or core mechanism
     absent.
4. **Lean Checkpoint A (blind back-translation):** Before investing proof
   effort in Lean 4, have a blind reader back-translate `stmt.lean` into
   informal mathematics to catch hidden vacuous hypotheses or mismatched
   definitions early.

## 2. S0-S3 computed severity matrix

Severity is computed deterministically from **Axis A (Defect Type)** and
**Axis B (Graph Scope)** rather than reviewer intuition.

- **Axis B (Scope):**
  - `GLOBAL`: sits on the dependency chain of a frozen main theorem, main
    bound, or headline abstract claim.
  - `LOCAL`: isolated to an auxiliary remark, non-critical corollary, or
    self-contained sub-case not consumed by the main chain.

| Axis A (Defect Type) | `GLOBAL` scope | `LOCAL` scope |
|---|---|---|
| `INVALID` (false claim / counterexample / broken core implication) | `S0` | `S1` |
| `UNJUSTIFIED` (missing proof obligation / unmet cited hypothesis / cycle) | `S0` | `S1` |
| `OVERSTATED` (proved weaker than frozen statement) | `S0` | `S1` |
| `UNDERSTATED` (missing side condition required by proof) | `S1` | `S2` |
| `UNCLEAR` (ambiguous notation or step requiring expansion) | `S2` | `S3` |
| `COSMETIC` (exposition, typo, formatting) | `S3` | `S3` |

## 3. Five canonical failure certificates

Every `S0`, `S1`, or `INVALID` finding MUST attach at least one canonical
certificate. Assertions without a certificate are downgraded to `CANDIDATE`:

1. **Exact-arithmetic counterexample:** Explicit object/parameters (rational,
   symbolic, or integer arithmetic; never unverified float noise) satisfying
   every stated hypothesis while violating the conclusion.
2. **Failing step certificate:** Exact line/equation, stated premise,
   claimed conclusion, and the specific mathematical rule that fails to
   apply.
3. **Unmet theorem hypothesis certificate:** Exact cited theorem (author,
   year, theorem number), the exact hypothesis clause required by that
   theorem, and where the local proof fails to establish it.
4. **Explicit cycle path:** Ordered sequence of labels `L_1 -> L_2 -> ... -> L_1`
   exhibiting circular dependency.
5. **Statement diff certificate:** Side-by-side quote of the frozen theorem
   statement vs. what the proof actually establishes.

## 4. Dual-mode critic: K-round reset and Forced-Fresh Promotion

Long multi-round author-critic threads suffer from sycophancy and anchoring.
Enforce both rules from Proof Council:

1. **K-round context reset (`K=2` default, max `K=3`):**
   - Round 0 runs `fresh` (read-only subagent, zero author commentary).
   - Round `k` with `k mod K == 0` MUST discard prior thread history and
     run `fresh`.
   - Intermediate rounds may run `stateful` to check whether prior findings
     were closed and whether fixes introduced regressions.
2. **Forced-Fresh Promotion (anti-sycophancy gate):**
   - When the author signals ready AND a `stateful` critic signals
     approval, **never clear the theorem on that approval alone**.
   - Spawn an immediate blind `fresh` critic with
     `omit_author_thinking=True`: pass ONLY the theorem statement, proof
     text, and checklists. Strip author "looks fixed" commentary, prior
     round logs, and fix summaries.
   - Only a blind `fresh` critic pass clears the theorem. If the blind fresh
     critic rejects, feed both the stateful and fresh critiques back to the
     author/repair step.

## 5. Erratic genius cross-model triage

When running dual-model audits (e.g., Claude + Codex in parallel on
load-bearing theorems):

- Treat every cross-model objection as a **lead, not a verdict**.
- Triage each lead into:
  1. `REAL CATCH`: verifiable via one of the 5 Failure Certificates.
  2. `CONVENTION DRIFT`: difference in notation or implicit domain; check
     whether a referee would share the confusion.
  3. `FALSE POSITIVE`: critic misread an equation or applied an inapplicable
     condition; document the one-line refutation and move on.

## 6. Compute Node numerical and CAS falsification

Maintain an out-of-band scratch compute workspace for numerical and symbolic
stress testing:

```text
scratch/compute/<theorem-id>/
  problem_documents_readonly/   # frozen copy of statement & proof
  code/                         # falsification & vertex-enumeration scripts
  data/                         # exact counterexample witnesses
  responses/                    # round logs (response_round_N.md)
```

- Probe available tools non-interactively (`python3` with `sympy`, `mpmath`,
  `numpy`, `scipy`; plus `sage`, `gap`, `singular`, `gp` if installed).
- Run boundary-case checks, small-$n$ exhaustive search, polytope vertex
  enumeration (for integrality or total unimodularity claims), and Monte
  Carlo sanity checks on variance formulas.
- **Exactness discipline:** Floating-point or random-search violations stay
  tagged `CANDIDATE` until confirmed in exact symbolic or rational
  arithmetic (`sympy.Rational`, exact fractions, or analytic derivation).

## 7. Anti-agreeableness and 3-round escalation

- **Anti-agreeableness rule:** Approving a proof to be polite or to avoid
  another round is strictly forbidden. Every `APPROVE`, `REQUEST_CHANGES`,
  or `REJECT` verdict must cite exact lines or equations.
- **3-round escalation cap:** Persist durable round logs
  (`docs/log/proof-audit-<id>-r<N>.md`). If a theorem remains unresolved
  after 3 rounds, set status to `BLOCKED` and write an escalation memo
  (`docs/log/proof-audit-<id>-escalation.md`) summarizing the exact
  disputed step for the human owner.
- **Single-shot compile gate:** Never let a model silently alter an approved
  proof to silence a LaTeX warning; any edit after approval invalidates the
  audit pass.

## 8. Honest verification labels and Dual-Axis decoupling

- Keep **Proof Soundness** and **Empirical/Applied Validity** strictly
  decoupled on two independent axes: passing Monte Carlo simulations never
  upgrades an unproved claim, and a clean formal reduction under strong
  hypotheses never proves empirical realism.
- A passing non-formal audit is labelled **`AUDIT_PASS (non-formal)`** (and
  capped at **`Conditionally verified`** if any Obligation Ledger row has
  `unverified-source`).
- Never label a non-formal review `"proved"` or `"formally verified"`.
- Label **`FORMALLY VERIFIED (Lean 4)`** ONLY when Checkpoint A
  back-translation and a Lean 4 kernel run (e.g., AXLE `verify_proof`) exit
  0 with zero `sorry`, standard axioms only, and a verified statement-match
  against the informal theorem.

## 9. Sources

- `guide:STS/proof-audit-schema@018420f` (`gyf9712/stat-theory-skills`, MIT)
- `guide:PC/ac_workflow@1fcd5e5` and `guide:PC/critic@1fcd5e5`
  (`eth-sri/proof-council`, MIT)
- `guide:TTB/codex-math@d074468` and `guide:TTB/paper-reviewer@d074468`
  (`morankor/theorist-toolbox`, MIT)
