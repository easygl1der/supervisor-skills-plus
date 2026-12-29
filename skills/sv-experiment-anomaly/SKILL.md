---
name: sv-experiment-anomaly
description: >-
  Investigates surprising, impossible, non-converging, or suspiciously good
  experimental and simulation results before any code, data, or model
  adjustments are made: enforces root-cause investigation first, applies
  extra scrutiny to convenient anomalies, instruments stage boundaries to
  classify code bug vs. data issue vs. real finding, runs minimal single-
  hypothesis tests, and halts after three failed adjustments. Use when an
  experiment or simulation produces an unexpected or suspicious outcome.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-experiment-anomaly

Four-phase anomaly root-cause protocol adapted from
K-Dense-AI/science-superpowers (MIT).

## Iron law and convenient-anomaly rule

- **Iron Law:** `NO ADJUSTMENTS WITHOUT ROOT-CAUSE INVESTIGATION FIRST`.
  Do not tweak seeds, hyperparameters, exclusions, or estimators until the
  root cause is established.
- **Convenient-anomaly rule:** Anomalies that *support* the hypothesis
  (suspiciously tight CI, near-zero variance, massive gain over baseline)
  demand **more** scrutiny than bad results (check leakage, wrong scale,
  buggy comparator, or unit blowup first).

## Four phases

### Phase 1: Characterize
1. Record the exact output, command, and deterministic seed reproduction.
2. Check `git diff`, environment, and package versions against the last
   working run.
3. Add **stage-boundary instrumentation** across
   `raw -> cleaned -> derived -> estimator -> result` logging shapes,
   ranges, null counts, and summary checks at each boundary.
4. Classify strictly from evidence into one of three buckets:
   **Code Bug**, **Data Issue**, or **Real Finding**.

### Phase 2: Pattern analysis
Compare the failing slice against:
- a working comparison slice;
- an analytic or textbook reference value;
- an exhaustive diff list of every input, parameter, and code change.

### Phase 3: Single hypothesis and minimal test
Formulate ONE falsifiable hypothesis ("caused by X because Y"). Test it on
the smallest reproducible slice changing ONE variable at a time. Never
bundle multiple speculative fixes into one run.

### Phase 4: Resolution and structural stop
- **Code bug:** Add a failing regression check, fix the source, and re-run
  from a clean commit.
- **Data issue:** Document the handling rule explicitly; if unregistered,
  log a deviation and downgrade affected claims to **Exploratory**.
- **Real finding:** Do NOT "fix" away a genuine empirical or theoretical
  finding; report it honestly as exploratory and open a fresh
  pre-registration if testing it confirmatively.
- **3-failure structural stop:** If 3 consecutive targeted adjustments fail
  to resolve the anomaly, **STOP**. Treat it as a structural design or
  theoretical flaw and escalate to the human owner (or `sv-prove-audit` for
  bound contradictions).

See: ../sv-experiment/references/procedure.md
See: ../sv-prove/references/bound-verification.md

## Hand-offs

- Theory bound contradiction triage (`CONTRADICTED` 7-step): `sv-prove-audit`.
- Log dead end or pivot in exploration DAG: `docs/exploration_tree.yaml`.
- Record deviation or fresh registration: `sv-experiment-prereg`.
