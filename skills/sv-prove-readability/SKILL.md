---
name: sv-prove-readability
description: >-
  Polishes the exposition of an already verified mathematical or statistical
  proof across six layers (architecture, signposting, line-level
  justification, notation hygiene, intuition, and sentence/formula grammar)
  while enforcing a strict content-preserving invariant that never modifies
  the mathematics and aborts back to audit on any suspected gap. Use when
  a proof passes verification and needs journal-ready clarity.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-prove-readability

Post-approval exposition polish for proofs. Clarity improves; mathematics
never changes.

## Step 0: Verification gate and context

Confirm that the target proof is already verified (`sv-prove-audit` pass,
green cloud Lean 4 check, or explicitly user-vouched). If unverified, stop
and route to `sv-prove-audit` first.

Load `research-core` (`references/checklists/proofs.md` PR-10, `fields/math.md`)
and `../sv-prove/references/readability-pass.md`.

## Prime invariant

Never alter hypotheses, quantifiers, domains, inequalities, constants, or
logical dependencies. If editing uncovers a suspected missing step or hidden
case split, **stop editing that proof immediately**, record the exact line
and gap, and route back to `sv-prove-audit` or `sv-prove-draft`.

## Passes 1 to 4: Six-layer exposition pass

Execute the six layers from `../sv-prove/references/readability-pass.md`:

1. **Architecture and signposting:** State the proof strategy upfront
   (top-down derivation: target first, then immediate subgoals and
   recombination), and announce each major transition explicitly.
2. **Line-level justification:** Cite the exact equation, assumption label,
   or lemma behind every nontrivial inequality or equality; replace banned
   filler words (`clearly`, `trivially`, `easily`) using the replacement
   table.
3. **Notation hygiene and intuition:** Define every symbol before first use,
   eliminate one-use abbreviations where inline expressions are clearer, and
   add brief one-sentence geometric or statistical intuition before dense
   blocks.
4. **Grammar, read-aloud test, and mechanical lint:** Verify formulas read
   as grammatical sentences with proper punctuation, pass the "blah"
   substitution test, and run the 7-point mechanical lint.

## Contested edits policy

Structural rewrites (contradiction to direct proof, lemma re-chunking,
assumption bundling, or chain reordering) are listed as proposals only and
never applied unilaterally without user approval.

See: ../sv-prove/references/readability-pass.md

## Hand-offs

- Suspected logical gap discovered: `sv-prove-audit` or `sv-prove-draft`.
- Whole-paper prose and de-AI polish: `sv-write-polish` or `sv-review-loop`.
