---
name: sv-prove-sharpen
description: >-
  Relaxes restrictive assumptions or tightens convergence rates on an
  existing theorem by classifying the problem on three axes (Data, Framework,
  Regime), filtering framework-tagged relaxation pathways into essential,
  conditional, and irrelevant candidates, and pairing each candidate with
  an Original Assumption Challenge Ledger showing where the current proof
  breaks and what replaces it. Use when strengthening a verified theorem or
  answering referee requests to weaken assumptions.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-prove-sharpen

Systematic assumption relaxation and rate tightening grounded in framework
machinery rather than generic wishlist edits.

## Step 0: Classify paper on three axes

Load `research-core` (`fields/stats.md`, `fields/causal.md`, or
`fields/math.md`) and the two references below.

Classify the theorem on `[Data | Framework | Regime]` and confirm with the
user:

- `Data`: `IID`, `MIX`, `TS`, `MARKOV`, `PANEL`, `SPATIAL`, `SEQ`,
  `NETWORK`, or `MDS`.
- `Framework`: `PAR`, `SEMI`, or `NONPAR`.
- `Regime`: `CLA`, `PROP`, `HD`, `FS`, or `ONLINE`.

## Step 1: Filter relaxation pathways

Apply the four-step filtering rule in
`../sv-prove/references/relaxation-pathways.md` across the five relaxation
families (Dependence, Tail/Moment, Curvature/Geometry, Domain/Dimension,
Model/Specification) to label each candidate pathway `ESSENTIAL`,
`CONDITIONAL`, or `IRRELEVANT` for the confirmed `[Data | Framework | Regime]`.

## Step 2: Build the Original Assumption Challenge Ledger

For every flagged or targeted assumption, fill one ledger row containing:

1. Current assumption (exact label and statement).
2. Natural weaker variant (concrete mathematical form, not vague prose).
3. Exact proof step where the current proof breaks under the weaker variant.
4. Replacement machinery (named theorem or technique, with cited source).
5. Rate, constant, or scope cost of the relaxation.

## Step 3: Output ranked sharpening plan

Rank `ESSENTIAL` and feasible `CONDITIONAL` relaxations by reviewer payoff
versus proof risk, note any `T3` or `T4` tension resolved, and wait for the
user to select one before drafting.

See: ../sv-prove/references/relaxation-pathways.md
See: ../sv-prove/references/assumption-audit.md

## Hand-offs

- Draft the sharpened proof: `sv-prove-draft`.
- Re-verify the updated theorem: `sv-prove-audit`.
- Check new rate or boundary stress DGPs: `sv-experiment-numbers`.
