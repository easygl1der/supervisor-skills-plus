---
name: sv-prove
description: >-
  Entry point for mathematical and statistical theory work: framework design
  with literature anchoring, structured proof drafting, adversarial proof
  auditing with cloud Lean 4 checks, repair ladders, assumption sharpening,
  and content-preserving exposition polish. Routes to one sv-prove
  sub-command and says which. Use when designing theorems, drafting, checking,
  repairing, sharpening, or polishing proofs.
license: CC-BY-NC-SA-4.0
---

# sv-prove

Router of the theory and proof group (ADR 0022). Picks one sub-command, says
so in one line ("Routing to `sv-prove-audit`: adversarial proof check."),
loads that sub-command's SKILL.md, and follows it. Sub-commands can also be
called directly; they are not auto-selected.

## Routing table

| The user says | Sub-command |
|---|---|
| design a theoretical framework, anchor theory to literature, choose theorem structure | `sv-prove-design` |
| prove this theorem or lemma, write a proof package, build an obligation ledger | `sv-prove-draft` |
| audit or check this proof, find gaps, test assumptions, verify in cloud Lean 4 | `sv-prove-audit` |
| repair proof gaps, fix S0 or S1 findings, add assumption or weaken claim safely | `sv-prove-repair` |
| relax assumptions, tighten rates, sharpen theorem conditions | `sv-prove-sharpen` |
| improve proof readability, polish exposition after verification without changing math | `sv-prove-readability` |

## Shared references and scripts

All group protocols live in `references/` and stdlib-only checks live in
`scripts/` (`proof_gap_scan.py`, `lean_cloud_verify.py`).

See: references/theory-design.md
See: references/proof-drafting.md
See: references/audit-protocol.md
See: references/assumption-audit.md
See: references/repair-ladder.md
See: references/relaxation-pathways.md
See: references/readability-pass.md
See: references/bound-verification.md
See: references/cloud-lean-protocol.md

## Hand-offs outside this group

- Monte Carlo bound and rate verification suite: `sv-experiment-numbers` and
  `sv-experiment-prereg`.
- Whole-paper pre-submission review and kill-argument gate: `sv-review-once`
  and `sv-review-loop`.
- Paper prose drafting and de-AI polish outside proofs: `sv-write-section`
  and `sv-write-polish`.
- Recording major theorem or assumption forks: `sv-supervisor-records`.
