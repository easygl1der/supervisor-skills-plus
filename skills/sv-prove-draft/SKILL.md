---
name: sv-prove-draft
description: >-
  Drafts rigorous mathematical and statistical proofs using an AlphaProof
  five-stage pipeline (formalize, retrieve, decompose, mechanistically
  verify, iterate), strict unproven-marker discipline, named-class
  attribution checks, an obligation ledger tracking local and cited steps,
  and optional cloud Lean 4 skeleton checks via AXLE and LeanExplore. Use
  when proving a theorem or lemma from scratch or turning a sketch into a
  checkable proof package.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-prove-draft

Produces a checkable proof package without silent hand-waving.

## Step 0: Load context

Load `research-core` (`references/checklists/proofs.md`, `fields/math.md`,
and `fields/stats.md` or `fields/causal.md` when applicable), plus
`../sv-prove/references/proof-drafting.md` and
`../sv-prove/references/cloud-lean-protocol.md`.

## Steps 1 to 5: Five-stage drafting pipeline

1. **Formalize.** Rewrite the statement with bulleted hypotheses, explicit
   domains, quantifiers, and symbol definitions before writing a single line
   of proof. Apply the top-down derivation rule: state target and immediate
   subgoals first.
2. **Retrieve.** Inventory every cited theorem, concentration inequality, or
   Mathlib lemma before algebra. When formalizing in Lean 4, query
   LeanExplore MCP or Loogle first rather than guessing lemma names.
3. **Decompose.** Attack the hardest step first. Factor reusable steps into
   standalone lemmas in acyclic order.
4. **Mechanistic verify.** Every inference step must be encodable in formal
   logic. When formalizing in Lean 4, follow the Plan -> Work -> Checkpoint
   -> Review -> Replan craft in `cloud-lean-protocol.md`, lock the signature
   in `formal_statement.lean`, verify `#print axioms` against the PaperLib
   Axiom Ledger, and run `python3 skills/sv-prove/scripts/lean_cloud_verify.py`.
5. **Iterate.** When a step fails, diagnose the exact failed implication and
   redesign; never patch over a broken step with hand-waving prose.

## Hard rules

- **Strict mode default:** Every theorem, lemma, proposition, or corollary
  ends in `\begin{proof}...\end{proof}`, `\leanproved{id}`, or an explicit
  `\unproven{<gap>}`. Banned hand-waving phrases (`clearly`, `trivially`,
  `obviously`, `similarly`, `omitted`) are forbidden outside `\unproven{}`.
- **Named-class-attribution gate:** No reduction or complexity claim
  ("reduces to matching / TU LP / convex program") without an explicit
  reduction map, verified constraint matrix check, and smallest structural
  difference.
- **Obligation ledger:** Emit a ledger row per proof obligation with status
  `CLOSED-LOCAL`, `CLOSED-CITED`, or `BLOCKED`, and `source-status` in
  `{checked-now, local-excerpt, unverified-source}`. Stamp every freshly
  drafted package `Verification: Not checked`.
- **Structural scan:** Run
  `python3 skills/sv-prove/scripts/proof_gap_scan.py` on the drafted proof
  package and TeX file before hand-off.

See: ../sv-prove/references/proof-drafting.md
See: ../sv-prove/references/cloud-lean-protocol.md

## Hand-offs

- Independent adversarial check: `sv-prove-audit`.
- Post-approval exposition polish: `sv-prove-readability`.
