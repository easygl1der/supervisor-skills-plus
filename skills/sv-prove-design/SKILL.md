---
name: sv-prove-design
description: >-
  Designs a statistical or mathematical theory framework before drafting
  proofs: enforces a paper-type classification (THEORY, METHODOLOGY, or
  APPLICATION), runs mandatory literature anchoring to extract theoretical
  inertia and positioning (INCREMENTAL, LATERAL, or DISRUPTIVE), and produces
  a structured framework design with conjectures, lemma dependencies, and
  binding constraints. Use when planning a new theorem architecture or
  statistical theory contribution.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-prove-design

Designs the theoretical skeleton before proof drafting starts.

## Step 0: Load context and classify paper type

Load `research-core` (`references/core/precedence.md`, `fields/stats.md`,
`fields/causal.md`, or `fields/math.md` per `research.yaml`) and
`../sv-prove/references/theory-design.md`.

Hard Step 0 gate: classify the manuscript into exactly one type and confirm
with the user before proceeding:

- `THEORY`: centerpiece is theorem plus upper and lower bounds or optimality.
- `METHODOLOGY`: centerpiece is estimator or procedure plus statistical
  guarantees and finite-sample behavior.
- `APPLICATION`: centerpiece is empirical or domain insight plus transparent
  assumption checks.

## Step 1: Mandatory literature anchoring

Before making any design choice, anchor to the closest literature and write
`docs/theory/LITERATURE_ANCHOR.md`:

1. Extract the field's Theoretical Inertia: default data structure, standard
   assumption bundle, expected result type, and classical vs. frontier-native
   machinery cluster.
2. Choose explicit positioning: `INCREMENTAL`, `LATERAL`, or `DISRUPTIVE`,
   naming the exact cost of departing from inertia.
3. Derive binding anchor constraints that every later theorem and simulation
   must satisfy (for example matching Peng Ding 2024 notation for
   design-based causal inference).

## Step 2: Run paper-type design worksheet

Follow the matching track in `../sv-prove/references/theory-design.md`
(`T1` to `T7` for `THEORY`, `M1` to `M7` for `METHODOLOGY`, or `A1` to `A7`
for `APPLICATION`) and write `docs/theory/FRAMEWORK_DESIGN.md`:

- Target estimand or mathematical object before any estimator or algorithm.
- Numbered assumptions classified as primitive vs. high-level.
- Lemma dependency DAG from primitives to main theorems (acyclic, hardest
  step flagged).
- **Cheap-Fatal-First Verification Funnel:** Order verification strictly as
  (1) 3-4 unit exact-arithmetic toy counterexample attempt, (2) 5-line
  baseline reduction check against incumbents, (3) focused manual proof of
  the hardest lemma, (4) optional Lean 4 Checkpoint A (blind back-translation
  of `stmt.lean` before proving), and (5) scaled Monte Carlo last.
- Claim Evidence Ledger stub specifying required match levels (`T`, `E`, or
  `TL`) with **Dual-Axis Proof-vs-Empirical decoupling** (never infer proof
  soundness from passing simulations, and never treat a conditional formal
  wrapper as empirical validity).

See: ../sv-prove/references/theory-design.md
See: ../sv-prove/references/bound-verification.md

## Outputs and hand-offs

- Outputs: `docs/theory/LITERATURE_ANCHOR.md` and
  `docs/theory/FRAMEWORK_DESIGN.md`.
- Draft proofs from the lemma scaffold: `sv-prove-draft`.
- Pre-register simulation verification of bounds: `sv-experiment-prereg`.
- Record major positioning choices: `sv-supervisor-records`.
