# Theory design and literature anchoring

## Contents

1. Paper-type decision matrix
2. Mandatory literature anchoring
3. Positioning and theoretical inertia
4. Track worksheets (THEORY, METHODOLOGY, APPLICATION)
5. Sources

## 1. Paper-type decision matrix

Before writing definitions or theorems, classify the project into one track.
Mixing tracks without a clear primary centerpiece causes referees to judge
the paper against contradictory rubrics.

| Track | Primary centerpiece | Required theoretical core | Empirical or simulation role |
|---|---|---|---|
| `THEORY` | Main theorem plus upper and lower bounds (or sharp optimality) | Exact assumptions, tight rate or exact limit, matching lower bound or tightness check | Optional sanity checks; proofs carry the weight |
| `METHODOLOGY` | New estimator, test, or experimental design | Identification / estimand, consistency, rate, limiting distribution, valid variance estimator | Required finite-sample and boundary stress study |
| `APPLICATION` | Domain or causal finding on substantive data | Transparent identification conditions, design-based or sensitivity bounds | Primary evidence; theory justifies inference |

## 2. Mandatory literature anchoring

Before designing assumptions or rates, create
`docs/theory/LITERATURE_ANCHOR.md` by querying five complementary angles
(parallel subagents when available, or serial queries):

| Angle | Question answered |
|---|---|
| Canonical baseline | What is the standard theorem, estimator, or bound every referee expects cited? |
| Closest recent work | Which papers from the last 24 months attack the same estimand or regime? |
| Assumption lineage | Who introduced each key assumption, and who first relaxed it? |
| Lower-bound / impossibility frontier | What minimax or information-theoretic lower bounds cap attainable rates? |
| Adjacent machinery | Which modern concentration, empirical-process, or finite-population tools replace classical proofs? |

## 3. Positioning and theoretical inertia

Extract the subfield's **Theoretical Inertia** along four axes:

1. Default data structure (e.g., i.i.d. superpopulation vs. finite-population
   randomization, network interference graph, panel/clustered).
2. Standard assumption bundle (moments, overlap/positivity, sparsity,
   dependence decay).
3. Expected result type (pointwise CLT, uniform inference, minimax rate,
   exact randomization test).
4. Machinery cluster (classical asymptotic expansion vs. frontier-native
   empirical processes, Stein's method, martingale or orthogonal scores).

Choose one explicit positioning relative to inertia and document its cost:

- `INCREMENTAL`: keeps default data and machinery, sharpens rate or relaxes
  one targeted assumption. Lowest referee friction; requires crisp delta.
- `LATERAL`: transfers machinery from an adjacent field to resolve an open
  bottleneck. Must demonstrate why existing native tools fail.
- `DISRUPTIVE`: changes the core framing or estimand (e.g., moving from
  superpopulation i.i.d. to design-based interference). High reviewer bar;
  requires binding anchor constraints proving backward compatibility on the
  classical special case.

Derive **binding anchor constraints** (e.g., notation aligned to Peng Ding
2024 for finite-population causal inference, explicit special-case corollary
recovering the incumbent) and record them in `LITERATURE_ANCHOR.md`.

## 4. Track worksheets (THEORY, METHODOLOGY, APPLICATION)

Record the chosen track's outputs in `docs/theory/FRAMEWORK_DESIGN.md`.

### THEORY track (`T1` to `T7`)
- `T1` Formal problem object and regime (`[Data | Framework | Regime]`).
- `T2` Sharp target statement (upper bound or limit theorem) before proof.
- `T3` Matching lower bound or tightness witness showing assumptions bind.
- `T4` Primitive vs. high-level assumption inventory (no conclusion
  restatement).
- `T5` Acyclic lemma dependency DAG flagging the hardest technical step.
- `T6` Boundary cases and known failure modes when each assumption drops.
- `T7` Verification plan following the **Cheap-Fatal-First Funnel** (3-4 unit
  exact toy counterexample -> 5-line incumbent reduction check -> focused
  manual proof -> optional Lean 4 Checkpoint A blind back-translation before
  proving -> scaled simulations last, keeping Proof and Empirical axes
  decoupled).

### METHODOLOGY track (`M1` to `M7`)
- `M1` Population or finite-population estimand defined before estimator.
- `M2` Estimator or test procedure with nuisance components and tuning rules.
- `M3` Identifying assumptions and regularity conditions (numbered, labelled).
- `M4` Asymptotic chain: consistency, rate, limiting distribution, valid
  variance estimator (or finite-population randomization validity).
- `M5` Special-case recovery corollary nesting the closest incumbent.
- `M6` Simulation plan with `T`/`E`/`TL` match levels (`bound-verification.md`).
- `M7` Real-data applicability check showing conditions hold on target data.

### APPLICATION track (`A1` to `A7`)
- `A1` Substantive question and target causal or descriptive estimand.
- `A2` Assignment mechanism or data-generating design audit (outcome-blind).
- `A3` Identifying assumptions ranked from strongest to weakest.
- `A4` Pre-committed diagnostic checks with explicit `if_fails` rules.
- `A5` Inference justification citing exact theorem and dependence structure.
- `A6` Sensitivity analysis for the weakest untestable assumption.
- `A7` Scope boundary (`claim_limit`) preventing over-generalization.

## 5. Sources

- `guide:STS/theory-design@018420f` (`gyf9712/stat-theory-skills`, MIT)
