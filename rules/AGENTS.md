# Supervisor Skills Plus: Auto-Routing Rules (Antigravity / Orca)

This plugin exposes 15 auto-invocable academic research hubs (`sv-supervisor`, `sv-quickread`, `sv-study`, `sv-idea`, `sv-prove`, `sv-litreview`, `sv-proposal`, `sv-experiment`, `sv-write`, `sv-figure`, `sv-review`, `sv-feedback`, `sv-slides`, `sv-help`, and `research-core`) plus 67 specialized sub-commands invoked by routing or `/sv-*`.

## Automatic project discovery
1. When working inside a research repository that contains `research.yaml`, inspect its `auto_routing:` and `writing:` blocks before starting substantive research, writing, figure, or compilation work, and honor project-local rules.
2. When `knowledge/NEGATIVE-RESULTS.md` or `docs/decisions.md` exists, check it before proposing new routes or redoing falsified approaches.

## Intent-to-hub auto-routing
- **Literature & study:** single-paper triage -> `sv-quickread`; deep paper/textbook study & assumption counterexamples -> `sv-study`; multi-paper survey & citation verification -> `sv-litreview`.
- **Ideation & theory:** brainstorming/fatal-flaw triage -> `sv-idea`; theorem design, proofs, cloud Lean 4 audit, repair, sharpening -> `sv-prove`.
- **Experiments & figures:** prereg, seeded simulations, anomaly triage, traceable numbers -> `sv-experiment`; publication figures, mockup previews, outsider readability -> `sv-figure`.
- **Writing, auditing & review:** drafting, polishing, de-AI, living compendium outlines, or read-only primary-source audit of author-written prose (`sv-write-source-audit`) -> `sv-write`; blind multi-persona review panel, anti-optimism referee, pre-submission audit -> `sv-review`; advisor/referee feedback & rebuttal -> `sv-feedback`; weekly/talk decks -> `sv-slides`.
- **Session & memory hygiene:** post-compaction read-only transcript archaeology, goal-mode execution, and skill harvesting -> `sv-supervisor`.

## Antigravity / Orca runtime mapping
- Subagents: dispatch isolated parallel work via `invoke_subagent` with `Model: "inherit"`; subagents write only their own new files (One Writer for shared indices).
- Never edit author-owned evaluation prose silently; output a read-only graded audit checklist first.
