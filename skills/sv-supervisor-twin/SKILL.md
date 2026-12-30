---
name: sv-supervisor-twin
description: >-
  Guides the distillation and maintenance of a project-local PI or advisor
  research-twin living skill: an extensible 10-to-12-trigger critique
  template (including author-prose audit, honest exploratory scope, and
  post-compaction archaeology), a multi-tier blind critic escalation
  protocol (Tier 0 to Tier 4), and four hard-stop convergence gates (G1-G4).
  Use when building a private red-team persona that mirrors a researcher's
  recurring critical instincts before reviews or advisor meetings.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-supervisor-twin

Instantiates a **project-local** research-twin critic without leaking any
private names, lab notes, or domain parameters into this shared library.

## Workflow

1. **Gather local evidence** from the project's private review notes,
   advisor comments, Q&A archive, ADRs, and negative-results log.
2. **Instantiate the 10-to-12-trigger template** from
   `../sv-supervisor/references/pi-research-twin.md` (altitude check,
   canonical-textbook reconciliation, anti-premature inevitability,
   symmetric red-team, concrete counterexample with full metrics,
   primary-source line check, role-reversal/contamination check,
   anti-optimism referee gate, cluster/provenance/outsider readability,
   proof honesty/reading flow, author-prose freeze & verbatim audit, and
   post-compaction archaeology & goal-mode anti-early-stop).
3. **Wire the bounded escalation protocol:** Tier 0 coordinator, Tier 1
   isolated A/B blind critics, Tier 2 local twin meta-critic, Tier 3
   targeted probes (at most 1 hop), and Tier 4 durable log with at most
   3 irreducible human forks.
4. **Enforce G1-G4 hard stops:** evidence chain, reproducible numbers plus
   mutation check, symmetric red-team on winners (>= 2 failure boundaries),
   and actionable owner surface (0 unverified factual disputes, <= 3 forks).
   Never auto-start Round 4.
5. **Evolve locally:** keep the generated project skill concise (<= 220
   lines) and append a dated changelog line on each new advisor/owner
   correction.

See: ../sv-supervisor/references/pi-research-twin.md
See: ../sv-review/references/adversarial-panel.md
See: ../sv-review/references/anti-optimism-referee.md

## Outputs

- Draft project-local `.claude/skills/<role>-research-twin/SKILL.md`
  (written strictly in the private project repo)
- Trigger-to-source provenance map and G1-G4 gate checklist

## Hand-offs

- Execute the full multi-persona blind panel: `sv-review-panel`.
- Harvest recurring rules into `research-core`: `sv-supervisor-harvest`.
- Record accepted decisions and rejected routes: `sv-supervisor-records`.
