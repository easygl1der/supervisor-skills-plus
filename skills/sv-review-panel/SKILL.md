---
name: sv-review-panel
description: >-
  Runs an anti-slop, non-oscillating multi-persona blind review panel with
  beyond-seed L1-L5 elevation, Steelman-Variant self-doubt, paired
  evidence-delta verification, four incompatible-incentive cold-start
  personas, an immutable issue ledger with span-guard rework, and an
  anti-optimism domain-expert referee gate ending in a blind cold-start
  exit verdict. Use when vetting a research framework, multi-route
  comparison, contribution table, paper outline, or major conclusion before
  sharing it.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-review-panel

Bounded, non-oscillating adversarial review panel combining self-skepticism
gates, four cold-start blind personas, immutable ledger rework, and an
anti-optimism domain-expert referee pass.

## Sequence

1. **Pre-draft self-skepticism:** apply the Steelman-Variant ladder
   (`A -> A' -> A''`) and the paired evidence-delta rule (same script, same
   fixed seed, full diagnostics, able-to-fail mutation check).
2. **Step -1 (elevation and coupling):** classify candidates on L1-L5
   innovation altitude, scout out-of-seed top-venue neighbors if trapped at
   L3-L4, and stress-test coupled modules jointly.
3. **Step 0 (firewall and alignment):** scan the project negative-results
   log and equalize verification depth across candidate routes A/B/C before
   comparison.
4. **Round 1 (cold-start blind panel):** spawn four isolated read-only
   personas (minimalist, proof auditor, subfield historian, applied reality
   and authenticity auditor) with `omit_author_thinking=True`. Never average
   scores. Log every item in `LEDGER.md` as `CL-r<round>-p<persona>-<nn>`.
5. **Rework with lock:** fix in strict order (math/logic, attribution and
   scope split, cut-only de-AI pass, regression check `1R`), guarded by
   `../sv-review-loop/scripts/span_guard.py`.
6. **Domain-expert referee gate:** grade every contribution claim (Tiers
   1-4), check end-to-end consistency, split composite scope into Paper 1
   versus Paper 2 versus Cut, write the Reviewer 2 four-strike list, and
   produce a restrained de-hyped rewrite.
7. **Round 2 exit gate:** Track A verifies fixes and zero regressions
   against `LEDGER.md`; Track B spawns a brand-new blind Area Chair
   (`FORCED_FRESH_PENDING`, `omit_author_thinking=True`) to emit
   `CLEAN_PASS`, `REVISE`, or `ESCALATED_BLOCKED` with at most 3 irreducible
   human forks; when figures or multi-document clusters are delivered,
   Track C runs a cold-start outsider visual, provenance, terminology, and
   cognitive reading-order check. Hard cap: `max_rounds = 3`.

## Load

| Need | Reference |
|---|---|
| Full multi-persona workflow and authenticity checklist | `../sv-review/references/adversarial-panel.md` |
| Anti-optimism 4-tier referee rubric and scope split | `../sv-review/references/anti-optimism-referee.md` |
| Anti-sycophancy reset rules | `../sv-review-loop/references/anti-sycophancy-gate.md` |
| Early fatal-flaw check | `../sv-idea/references/fatal-flaws.md` |

See: ../sv-review/references/adversarial-panel.md
See: ../sv-review/references/anti-optimism-referee.md
See: ../sv-review-loop/references/anti-sycophancy-gate.md
See: ../sv-idea/references/fatal-flaws.md

## Outputs

- `LEDGER.md` (immutable issue ledger with `CL-r<k>-p<n>-<nn>` rows)
- Graded contribution and Paper 1 / Paper 2 / Cut table
- Blind exit verdict plus at most 3 human decision forks

## Hand-offs

- Ready for read-only submission audit: `sv-review-once`.
- Bounded manuscript copy/style loop: `sv-review-loop`.
- Record locked decisions and rejected routes: `sv-supervisor-records`.
