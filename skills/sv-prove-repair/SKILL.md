---
name: sv-prove-repair
description: >-
  Repairs confirmed proof gaps from an sv-prove-audit report following a
  strict priority ladder: exhausts claim-preserving and assumption-preserving
  Phase A fixes (L1-L3) with a written exhaustion record before allowing
  gated Phase B semantic edits (L4 add-assumption, L5 weaken-claim) with
  change logs, downstream propagation checks, and a Repair Closure Matrix.
  Use when resolving S0-S2 proof findings without silent theorem drift.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-prove-repair

Structured, proposal-first proof repair that prevents silent theorem drift.

## Step 0: Preconditions and context

Require a completed `sv-prove-audit` report with numbered issue IDs and
S0-S3 severities. Load `research-core` (`references/checklists/proofs.md`
PR-07) and `../sv-prove/references/repair-ladder.md`.

Hard invariant: original S0-S3 severities from the audit are immutable and
may never be downgraded inside repair.

## Step 1: Dependency analysis and Repair Priority Ladder

Map every downstream theorem, corollary, remark, and abstract claim that
consumes the broken lemma, then climb the ladder strictly in order:

1. **Phase A (claim- and assumption-preserving, mandatory first):**
   - `L1`: internal algebraic or logical fix within the current proof.
   - `L2`: new supporting lemma proved strictly from existing assumptions.
   - `L3`: alternative proof technique under existing assumptions.
   Before leaving Phase A, write a **Phase A Exhaustion Record** explaining
   why `L1`, `L2`, and `L3` cannot close the gap.
2. **Phase B (semantic edits, gated behind explicit author approval):**
   - `L4` Add-Assumption: emit an **Assumption-Extension Change Log** with
     a *"Natural weaker variant considered"* local-minimality defense and
     downstream consumer audit.
   - `L5` Weaken-Claim: emit a **Weaken-Claim Change Log** with verbatim
     before/after diff and a downstream propagation contract. Any
     unpropagated downstream consumer creates a `NEW-S0`.
3. **Phase C (honest stop):**
   - `L6`: mark `BLOCKAGE` / `NOT CURRENTLY JUSTIFIED` and escalate.

## Step 2: Proposal and Repair Closure Matrix

Write a proposal-only `REPAIR_PROPOSAL_<date>.md` containing:

- A **Repair Closure Matrix** mapping every audit issue ID (`DESIGNED`,
  `DEFERRED`, or `BLOCKAGE`, later updated post-audit to `CLOSED-VERIFIED`,
  `CLOSED-WEAKENED`, `CLOSED-BLOCKAGE`, `STILL-OPEN`, or `WAIVED`).
- Drafted repair proofs (optional, via `sv-prove-draft`) explicitly stamped
  `Verification: Not checked`.

## Step 3: Post-repair convergence gate

After the user approves and applies the proposal, hand off to
`sv-prove-audit` for a blind post-repair verification pass. Cap repair
cycles at 2; if gaps persist after cycle 2, stop and escalate to the user.

See: ../sv-prove/references/repair-ladder.md

## Hand-offs

- Draft candidate lemmas: `sv-prove-draft`.
- Blind post-repair check: `sv-prove-audit`.
- Record accepted assumption or claim changes: `sv-supervisor-records`.
