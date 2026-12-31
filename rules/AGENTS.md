# Supervisor Skills Plus: Auto-Routing Rules (Antigravity / Orca)

This plugin exposes 15 auto-invocable academic research hubs (`sv-supervisor`, `sv-quickread`, `sv-study`, `sv-idea`, `sv-prove`, `sv-litreview`, `sv-proposal`, `sv-experiment`, `sv-write`, `sv-figure`, `sv-review`, `sv-feedback`, `sv-slides`, `sv-help`, and `research-core`) plus 67 specialized sub-commands invoked by routing or `/sv-*`.

## Automatic project discovery and assurance tiers
1. In any repository containing `research.yaml`, inspect its `auto_routing:`, `assurance_tiers:`, and `writing:` blocks before substantive work and honor project-local rules.
2. Check `knowledge/NEGATIVE-RESULTS.md` (Conditioned Negative Memory) and `research-plan/CURRENT_CONTRACT.md` (or `docs/decisions.md`) before proposing new routes.
3. Separate work into three assurance tiers:
   - `explore`: lightweight Phase-0 Kill Gate (10-line contract, 5-line baseline reduction, 3-node toy counterexample, anti-epicycle Occam lock); disable heavy panels, metro maps, and batch formalization.
   - `advisor-brief`: clean-room flagship referee + targeted prose/source audit + whole-artifact deterministic gate.
   - `submission`: full multi-persona panel (`sv-review-panel`), formal proof audit, and reproducibility package check.

## Intent-to-hub auto-routing
- **Literature & study:** single-paper triage -> `sv-quickread`; deep study & assumption counterexamples -> `sv-study`; multi-paper survey -> `sv-litreview`.
- **Ideation & theory:** brainstorming & Phase-0 fatal-flaw kill gate -> `sv-idea`; theorem design, proofs, cheap-fatal-first audit, cloud Lean 4 -> `sv-prove`.
- **Experiments & figures:** prereg, seeded runs, anomaly triage -> `sv-experiment`; publication figures & visual checks -> `sv-figure`.
- **Writing, auditing & review:** drafting, de-AI, primary-source audit of author prose (`sv-write-source-audit`) -> `sv-write`; clean-room referee, pre-submission audit, submission-tier panel -> `sv-review`; revisions & rebuttals -> `sv-feedback`; group decks -> `sv-slides`.
- **Session & memory hygiene:** transcript archaeology, goal mode, and zero-sum harvest/prune -> `sv-supervisor`.

## Runtime and blind-review mapping
- Dispatch isolated read-only specialist subagents matched to task complexity (`flagship` for referees/proofs, `high` for voice/prose, `mid` for deep reading); subagents write only their own new files (One Writer for shared indices).
- For blind refereeing, pass a stripped clean-room packet with HERO 2-line Scope Lock; if a cross-vendor flagship model is unavailable, explicitly tag the verdict `same-family / provisional`.
- Never edit author-owned evaluation prose silently; output a read-only graded audit checklist first.
