---
name: sv-idea
description: >-
  Entry point for generating and judging research ideas: five-lens
  brainstorming, Phase-0 exploratory kill gate with baseline reduction and
  toy counterexamples, fatal-flaws checks, calibrated novelty limits, causal
  design cards, and verdict scoring. Routes to one sv-idea sub-command and
  says which. Use when brainstorming or vetting research directions.
license: CC-BY-4.0
---

# sv-idea

Router of the idea group (ADR 0021). The full procedure, unchanged from the
former `sv-idea`, is `references/procedure.md`.

| The user says | Sub-command |
|---|---|
| generate ideas, brainstorm directions, stuck on a problem, reformulate, blind A/B/C exploration | `sv-idea-brainstorm` |
| evaluate this idea, is it worth a paper, score it, causal design card, kill-argument stress test | `sv-idea-evaluate` |
| any fatal flaw, quick sanity check, novelty verdict limits, kill it early | `sv-idea-fatal-flaws` |

Say which one was chosen in one line. Sub-commands can also be called
directly; they are not auto-selected.

See: references/procedure.md
See: references/ideation-operators.md
See: references/novelty-verdict-limits.md
See: references/kill-argument.md

## Hand-offs outside this group

- Literature for novelty: `sv-litreview`.
- A plan or proposal after a pass: `sv-proposal`.
- The paper skeleton after a pass: `sv-write-skeleton`.
