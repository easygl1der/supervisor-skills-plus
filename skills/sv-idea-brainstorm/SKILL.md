---
name: sv-idea-brainstorm
description: >-
  Generates and reformulates candidate research ideas before evaluation:
  dispatches five structural-gap lenses in parallel with blind A/B/C
  isolated subagents, applies cognitive operators (Abstraction Ladder, six
  problem-reformulation operators, Gentner structural mapping, Boden
  constraint manipulation), enforces strict Type-A mechanical filtering vs.
  Type-B independent jury narrowing, and applies anti-packaging discipline.
  Use when brainstorming new directions, breaking fixation, or comparing
  competing candidate ideas before formal evaluation.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-idea-brainstorm

Divergent ideation before `sv-idea-evaluate`. Keeps exploration wide and
prevents premature taste filtering or complexity creep.

## Step 0: Load context

Load `research-core` (`references/core/ai-collaboration.md`, field profile)
and `../sv-idea/references/ideation-operators.md`.

## Step 1: Five-lens parallel fan-out (blind A/B/C)

Freeze the lens list before dispatching (`max_shards: 8`,
`max_concurrency: 4`, or run serially when subagents are unavailable; honor
the A3 cap of 2-3 active user-facing branches at review time):

1. `method-transfer`: mechanism proven in domain A, untried in domain B.
2. `contradiction`: conflicting published findings waiting to be resolved.
3. `untested-assumption`: assumption everyone invokes and nobody tested.
4. `scaling-regime`: unexplored asymptotic, finite-sample, or network regime.
5. `diagnostic`: sharp diagnostic question the field has not asked.

For early A/B/C exploration, run isolated blind subagents writing structured
comparison cards so options do not anchor one another.

## Step 2: Apply cognitive ideation operators

When candidates feel incremental or stuck, apply operators from
`../sv-idea/references/ideation-operators.md`:

- **Abstraction Ladder:** Move Up (framework), Move Down (extreme edge
  case), or Move Sideways (adjacent domain).
- **Six Problem-Reformulation Operators:** change objective, formalism,
  granularity, agent (e.g., estimator -> experimental design), timescale,
  or invert direction.
- **Gentner Structure-Mapping & Boden Constraints:** map deep causal
  mechanism (reject surface metaphors); drop or invert `Hidden` constraints.

## Step 3: Type-A / Type-B split and anti-packaging rule

- **Type-A (mechanical only):** Deduplicate and drop ONLY on objective
  resource ceilings (unavailable data or prohibitive compute). Annotate
  `prior_work`, `so_what`, and `effort_note`; **never drop on taste here**.
- **Type-B (independent narrowing):** Hand surviving candidates to a fresh
  reviewer or human checkpoint (`sv-idea-fatal-flaws` under
  `novelty-verdict-limits.md`).
- **Anti-packaging and Anti-Epicycle Occam rule:** Keep one clean core
  mechanism. Never absorb an objection or failure mode by bolting on extra
  patches, multi-stage workarounds, or derivative branches. Prefer a simple
  design change over stacked analytic fixes; if a direction needs epicycles
  to survive, log a valid negative termination and escalate to the owner.

## Step 4: Method-first cards and Phase-0 Kill Gate

Lead every candidate with a 10-line Idea/Proof Contract (setting, estimand,
plain-language steps, kill criteria, and a 2-line Value-of-Information check:
what concrete decision changes if this succeeds?). Require a 5-line Baseline
Reduction Check (does it collapse to an incumbent theorem in the simplest
case?) and a 3-node toy counterexample attempt before writing large code or
proofs. Optionally seed `docs/exploration_tree.yaml`.

See: ../sv-idea/references/ideation-operators.md
See: ../sv-idea/references/novelty-verdict-limits.md

## Hand-offs

- Calibrated novelty and fatal-flaws gate: `sv-idea-fatal-flaws`.
- Full evaluation and design card: `sv-idea-evaluate`.
- Literature sweep for a selected direction: `sv-litreview-survey`.
