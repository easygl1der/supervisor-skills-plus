# Proofs checklist

## Contents

1. Statement, obligations, and attribution (`PR-01` to `PR-06`)
2. Repair, anti-sycophancy, verification labels, and exposition (`PR-07` to `PR-11`)

Every item starts as `candidate` per `references/core/precedence.md` section 5.

## 1. Statement, obligations, and attribution (`PR-01` to `PR-06`)

### PR-01 Statement gate passed
- [ ] Check: Every hypothesis, domain, norm, constant dependence, and
  quantifier order is explicit inside the theorem, lemma, or proposition
  statement, not hidden in surrounding prose.
- Why: Hidden assumptions make a theorem uncheckable and cause silent scope
  drift across lemmas.
- Status: candidate
- Scope: core
- Owner: sv-prove-audit, sv-review-once
- Src: guide:STS/proof-audit-schema@018420f; skill:paper

### PR-02 No hidden proof obligations or banned hand-waving
- [ ] Check: Every theorem-class environment ends in `\begin{proof}`,
  `\leanproved{...}`, or `\unproven{...}`, and banned hand-waving phrases
  (`clearly`, `trivially`, `obviously`, `similarly`, `omitted`) do not
  appear outside `\unproven{}`.
- Why: Hand-waving phrases hide missing case splits and broken steps that
  referees catch immediately.
- Status: candidate
- Scope: core
- Owner: sv-prove-draft, sv-prove-audit, sv-review-loop
- Src: guide:TTB/prover@d074468; guide:STS/proof-closure@018420f

### PR-03 Failure certificates attached to S0/S1/INVALID findings
- [ ] Check: Every `S0`, `S1`, or `INVALID` audit finding attaches one of
  the five canonical Failure Certificates (exact-arithmetic counterexample,
  failing step, unmet theorem hypothesis, explicit cycle path, or statement
  diff); float/random hits remain `CANDIDATE` until confirmed exactly.
- Why: Uncertified objections waste repair cycles on false positives.
- Status: candidate
- Scope: core
- Owner: sv-prove-audit, sv-review-once
- Src: guide:STS/proof-audit-schema@018420f

### PR-04 Assumption load-bearing audit (T1-T4) completed
- [ ] Check: Critical-chain assumptions are audited against `T1` (conclusion
  restatement), `T2` (verification target assumed), `T3` (central difficulty
  pre-emption), and `T4` (comparative axis reversal), with flagged items
  logged in the Original Assumption Challenge Ledger.
- Why: A mathematically valid proof under an assumption that assumes away
  the paper's claimed difficulty is still editorially fatal.
- Status: candidate
- Scope: core
- Owner: sv-prove-audit, sv-review-once
- Src: guide:STS/assumption-loadbearing-audit@018420f

### PR-05 Named-class-attribution and reduction gate passed
- [ ] Check: Every claim that a problem reduces to a named class (matching,
  TU LP, convex program, martingale, U-statistic) supplies an explicit
  reduction map, verified structural/matrix check (plus vertex enumeration
  for integrality/TU claims), and smallest structural difference.
- Why: Output agreement with brute force does not certify a structural
  reduction or complexity claim.
- Status: candidate
- Scope: core
- Owner: sv-prove-draft, sv-prove-audit
- Src: guide:TTB/prover@d074468; guide:TTB/paper-reviewer@d074468

### PR-06 Cited theorems verified at source
- [ ] Check: Every `CLOSED-CITED` obligation records `source-status` in
  `{checked-now, local-excerpt, unverified-source}`; any `unverified-source`
  caps the proof package at `Conditionally verified`.
- Why: Recalled theorem hypotheses routinely miss subtle moment, support, or
  independence side conditions.
- Status: candidate
- Scope: core
- Owner: sv-prove-draft, sv-prove-audit
- Src: guide:STS/proof-closure@018420f

## 2. Repair, anti-sycophancy, verification labels, and exposition (`PR-07` to `PR-11`)

### PR-07 Repair Priority Ladder respected
- [ ] Check: Phase A (`L1`-`L3`) is exhausted with a written Phase A
  Exhaustion Record before any Phase B (`L4` Add-Assumption or `L5`
  Weaken-Claim) edit, and every Phase B edit carries its Change Log and
  downstream propagation contract.
- Why: Jumping straight to adding assumptions or weakening theorems creates
  silent drift and unpropagated `NEW-S0` contradictions downstream.
- Status: candidate
- Scope: core
- Owner: sv-prove-repair, sv-review-once
- Src: guide:STS/proof-closure-machinery@018420f

### PR-08 Forced-fresh blind critic sign-off
- [ ] Check: Multi-round proof or manuscript checks reset the critic to
  `fresh` every `K=2` rounds and require a blind Forced-Fresh Promotion
  review (`omit_author_thinking=True`, no author fix framing) before clearing.
- Why: Stateful reviewers drift toward sycophantic approval over repeated
  revision turns.
- Status: candidate
- Scope: core
- Owner: sv-prove-audit, sv-review-loop
- Src: guide:PC/ac_workflow@1fcd5e5; guide:PC/critic@1fcd5e5

### PR-09 Honest verification label and axiom ledger
- [ ] Check: Non-formal audits report `AUDIT_PASS (non-formal)` (never
  "proved" or "formally verified"); formal verification claims point to a
  zero-`sorry`, statement-matched Lean 4 kernel run with `#print axioms`
  audited against the PaperLib Axiom Ledger.
- Why: Conflating LLM review with machine-checked kernel verification
  misleads co-authors and referees.
- Status: candidate
- Scope: core
- Owner: sv-prove-audit, sv-review-once
- Src: guide:STS/proof-audit-schema@018420f; guide:TTB/paper-reviewer@d074468

### PR-10 Exposition pass strictly content-preserving
- [ ] Check: Post-approval readability polish (`sv-prove-readability`) leaves
  theorem statements byte-identical, never patches suspected gaps silently,
  and lists structural rewrites as proposals only.
- Why: Polishing prose after verification must never invalidate an already
  checked mathematical argument.
- Status: candidate
- Scope: core
- Owner: sv-prove-readability, sv-review-loop
- Src: guide:TTB/proof-readability@d074468

### PR-11 Four-bucket proof honesty (end-to-end vs external-premise wrapper)
- [ ] Check: Every formal verification summary inspects the frozen statement
  hypotheses to separate true end-to-end kernel proofs from zero-axiom
  **parameterized logic-reduction wrappers** (which pass unformalized lemmas
  or asymptotic theorems as function parameters), labels wrappers as
  `REDUCTION VERIFIED (conditional on explicit hypotheses)`, and lists
  audited paper proofs separately from unproved numerical-only gaps.
- Why: A zero-sorry, zero-axiom Lean wrapper around external hypotheses can
  be misread as an end-to-end machine proof of an asymptotic theorem.
- Status: candidate
- Scope: core
- Owner: sv-prove-audit, sv-review-panel, sv-review-once
- Src: user:2026-12-30
