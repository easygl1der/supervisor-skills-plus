---
name: sv-prove-audit
description: >-
  Runs a read-only adversarial proof audit using S0-S3 computed severity,
  five canonical failure certificates, T1-T4 assumption load-bearing tests,
  numerical and CAS falsification in a scratch compute workspace, K-round
  critic resets with forced-fresh blind promotion, and cloud Lean 4 kernel
  verification via AXLE with an axiom ledger. Use when verifying proofs,
  hunting counterexamples, or checking theorem statements before repair or
  submission.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-prove-audit

Read-only adversarial verifier. Never edits the manuscript or proof source.

## Step 0: Load context

Load `research-core` (`references/checklists/proofs.md` PR-01 to PR-11) and
the protocol references below. Run
`python3 skills/sv-prove/scripts/proof_gap_scan.py` first to catch structural
gaps, unverified sources, and hand-waving mechanically.

## Step 1: Statement gate and provability triage

1. Check that every hypothesis, domain, norm, and quantifier is explicit in
   the theorem statement (PR-01).
2. Classify each claim before deep line checking: `PROVABLE AS STATED`,
   `PROVABLE AFTER WEAKENING`, or `NOT CURRENTLY JUSTIFIED`.

## Step 2: Unit-by-unit adversarial check and T1-T4 audit

Audit one theorem or tight lemma cluster per unit (never 20 pages in one
pass). Run:

- **Assumption load-bearing audit (T1-T4)** on critical-chain assumptions
  (`T1` conclusion restatement, `T2` verification target assumed, `T3`
  central difficulty pre-emption, `T4` comparative axis reversal).
- **Named-class-attribution** and **Lean statement-match** checks (PR-05,
  MT-10).

## Step 3: Compute Node falsification and Cloud Lean 4 check

- In an isolated scratch workspace, run Python (`sympy`, `numpy`, `mpmath`)
  or local CAS to hunt counterexamples, test boundary cases, and enumerate
  polytope vertices. Float or random hits stay `CANDIDATE` until confirmed in
  exact arithmetic.
- For Lean 4 claims, verify via AXLE using
  `python3 skills/sv-prove/scripts/lean_cloud_verify.py --statement stmt.lean proof.lean`,
  inspect the PaperLib Axiom Ledger (only `propext`, `Quot.sound`,
  `Classical.choice`; zero `sorry`; zero custom axioms), and audit
  `stmt.lean` parameters per `PR-11` so zero-axiom external-premise wrappers
  are labeled `REDUCTION VERIFIED`, never end-to-end theorem proofs.

## Step 4: Dual audit, K-round reset, and Forced-Fresh Promotion

- Invoke an independent fresh reviewer with file paths only (no author
  verdict or framing). Treat every cross-model finding as a lead, not a
  verdict (Erratic Genius triage).
- Reset the critic to `fresh` every `K=2` rounds. Never clear a theorem on a
  stateful critic's approval alone: require a blind Forced-Fresh Promotion
  critic with `omit_author_thinking=True`. Cap unresolved loops at 3 rounds
  (`BLOCKED` plus escalation report).

## Step 5: Certificates and honest label

Compute S0-S3 from `Axis A x Axis B`. Every `S0`, `S1`, or `INVALID` finding
requires one of the five Failure Certificates. Report `AUDIT_PASS (non-formal)`
unless a zero-`sorry`, statement-matched Lean 4 kernel run passed.

See: ../sv-prove/references/audit-protocol.md
See: ../sv-prove/references/assumption-audit.md
See: ../sv-prove/references/cloud-lean-protocol.md
See: ../sv-prove/references/bound-verification.md

## Hand-offs

- Fix confirmed gaps: `sv-prove-repair`.
- Relax surviving assumptions: `sv-prove-sharpen`.
- Polish verified proofs: `sv-prove-readability`.
