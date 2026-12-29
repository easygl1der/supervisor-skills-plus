---
name: sv-experiment
description: >-
  Entry point for traceable experiments and simulations: opt-in feasibility
  probes, freezing inputs, pre-registration, runs log and exploration tree,
  anomaly root-causing, checked numbers and bound verification, and
  replication packages. Routes to one sv-experiment sub-command and says
  which. Use when benchmarking, pre-registering, running, debugging,
  reporting, or packaging experiments.
license: CC-BY-NC-SA-4.0
---

# sv-experiment

Router of the experiment group (ADR 0021). The full procedure, unchanged
from the former `experiment-workflow`, is `references/procedure.md`
(Steps 0 to 10, checklist); its scripts are in `scripts/`.

| The user says | Sub-command |
|---|---|
| can this run at scale, benchmark solver or simulation ceiling, feasibility mode | `sv-experiment-feasibility` |
| freeze the corpus, sample, gold set, annotation, acceptance bar, prompt or model version | `sv-experiment-freeze` |
| pre-register, lock the hypotheses and analysis before seeing results, confirmatory or exploratory, audit a registration | `sv-experiment-prereg` |
| log this run, runs log, state files, exploration tree or dead ends | `sv-experiment-runs` |
| weird result, impossible number, won't converge, suspiciously good metric, anomaly | `sv-experiment-anomaly` |
| numbers in the paper, check numbers, verified numbers, STATUS numbers, T/E/TL bound verification | `sv-experiment-numbers` |
| replication package, artifact, anonymous mirror, where data lives | `sv-experiment-replication` |

Say which one was chosen in one line. Sub-commands can also be called
directly; they are not auto-selected.

See: references/procedure.md
See: references/exploration-tree.md

## Hand-offs outside this group

- Decisions about the design: `sv-supervisor-records` (ADR).
- Results figures: `sv-figure-plot`.
