---
name: sv-figure-design
description: >-
  Advises on the design of a technical paper's three core figures: the
  motivated example (Figure 1), the solution overview, and the experimental
  results. Identifies the figure type, recommends a paradigm, sketches the
  layout, guides labels and annotations, suggests a tool, and audits the
  universal and archive figure rules with severity. Use when the user asks
  to design, critique or improve a paper figure.
license: CC-BY-4.0
disable-model-invocation: true
---

# sv-figure-design

Formerly `figure-designer`. The full procedure, unchanged, is
`references/procedure.md`; load it and follow its Step 0 to Step 8.

## Load by figure type

| Figure | Load |
|---|---|
| Motivated example (Figure 1) | `motivated-example.md` |
| Solution overview | `solution-overview.md` |
| Experimental results | `experimental-results.md` |
| Every figure, Step 5 and Step 6 | shared `tools.md`, `design-rules.md` |
| Step 6b, archive rules and number trace | shared `archive-figure-rules.md` |

See: references/procedure.md
See: references/motivated-example.md
See: references/solution-overview.md
See: references/experimental-results.md
See: ../sv-figure/references/design-rules.md
See: ../sv-figure/references/tools.md
See: ../sv-figure/references/archive-figure-rules.md

## Hand-offs

- **Hero or lineage figure mockups first:** Before drawing a flagship
  overview, taxonomy, or lineage diagram, present 2 to 3 distinct layout
  or visual-direction mockups (e.g., metro map, layered tree, swimlane)
  for the author to pick before full production.
- Producing the figure: `sv-figure-plot`, `sv-figure-tikz`,
  `sv-figure-html`, or `sv-figure-drawio` for a reference image.
