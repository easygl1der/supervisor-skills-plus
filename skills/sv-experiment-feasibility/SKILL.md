---
name: sv-experiment-feasibility
description: >-
  Runs an opt-in feasibility-first benchmark before pre-registration on
  unproven solvers, simulations, or Monte Carlo pipelines: enforces two iron
  laws (nothing is feasible until it runs; nothing is bounded until the
  bound fires), executes a minimal end-to-end runner with analytic ground
  truth, three geometrically spaced scaling probes with fired kill criteria,
  one wide-range exploratory campaign, and a human-only exit gate. Use when
  checking whether a solver or simulation can run at target scale.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-experiment-feasibility

Opt-in feasibility-first protocol adapted from K-Dense-AI/science-superpowers
(MIT). Defers pre-registration to the exit gate; never cancels it.

## Entry gate and two iron laws

- **Strict opt-in only:** Offer feasibility mode on unbenchmarked solvers,
  large Monte Carlo sweeps, or network randomization pipelines, but NEVER
  self-enter. Silence is not opt-in.
- **Iron Law 1:** `NOTHING IS FEASIBLE UNTIL IT HAS RUN`.
- **Iron Law 2:** `NOTHING IS BOUNDED UNTIL THE BOUND HAS FIRED`.
- **Label invariant:** Every output produced before the exit gate is
  permanently labelled **Exploratory** and may never be claimed as
  confirmatory.

## Four phases

### Phase 1: Minimal end-to-end runner
Run the real solver, estimator, or DGP path at trivial size and verify:
1. **Analytic ground-truth check:** Exact closed-form formula on a toy case
   (e.g., exact Fisher/Neyman variance on toy $n$).
2. **Anti-degenerate check:** Ensure the toy input is not an identity or
   eigenvector degeneracy that converges artificially.

### Phase 2: Three scaling probes
Write `docs/feasibility/YYYY-MM-DD-<topic>.md` BEFORE running, declaring
wall-clock budget, peak RAM, max iterations, kill criteria, and abandonment
condition:
1. **Fire every kill criterion deliberately** on a toy run to prove
   timeout, OOM, and residual guards emit a failure record instead of
   hanging or writing zeroed "success" output.
2. Run **3 geometrically spaced sizes** (e.g., $n$ or $B$ draws for network
   randomization inference); fit scaling on the largest rungs; recompute
   residuals explicitly.
3. Report the **extrapolation factor** to target scale ($> 10\times$ is
   hope, not feasibility). Test obvious mitigations now and re-measure
   where the ceiling moved.

### Phase 3: One exploratory campaign
Widen key parameters across orders of magnitude to distinguish competing
hypotheses (parameter range beats point count). Persist per-case artifacts
and check numerical stability (e.g., Horvitz-Thompson weight variance or
matrix inversion conditioning).

### Phase 4: Human-only exit gate
Stop and present the feasibility memo so the user chooses one option:
1. Proceed to confirmatory pre-registration (`sv-experiment-prereg`).
2. Run a second scoped exploratory campaign.
3. Abandon or redesign the method.

See: ../sv-experiment/references/procedure.md
See: ../sv-experiment/references/exploration-tree.md

## Hand-offs

- Freeze and pre-register confirmatory runs: `sv-experiment-prereg`.
- Unexpected or impossible scaling output: `sv-experiment-anomaly`.
- Log dead ends or pivots: `docs/exploration_tree.yaml`.
