---
name: sv-idea-fatal-flaws
description: >-
  Runs only the early gate of the idea evaluation: the audit against the ten
  canonical fatal flaws (no novelty against the closest work, wrong venue,
  wrong baseline, weak motivation, capability mismatch, unverifiable claim,
  ethical or data blocker, scope, solution hunting, no failure case), at
  most two flaws reported with detection rule and defense. Use when the
  user wants a quick check before a full evaluation.
license: CC-BY-4.0
disable-model-invocation: true
---

# sv-idea-fatal-flaws

Run the **Phase-0 Exploratory Kill Gate** before deep proofs or simulations:
1. Check `knowledge/NEGATIVE-RESULTS.md` (Conditioned Negative Memory: only
   retry a falsified route when its tested failure condition explicitly
   changed) and the project problem contract.
2. Run a **5-line Baseline Reduction Test** (in the simplest linear or
   classical special case, does the estimator or variance algebraically reduce
   to an existing theorem?) and a **Toy Counterexample First** test (3-4 unit
   exact arithmetic attempt to break the claim).
3. Enforce **Anti-Claim-Narrowing**: if a mechanism survives only by shrinking
   its claim into vacuity, return `NOT READY` or a **Valid Negative
   Termination** instead of salvaging it with epicycles.

Then load `../sv-idea/references/procedure.md`, follow Step 0, Step 1, and
"Step 2: Fatal-flaws audit (early gate)" with `fatal-flaws.md`, and report
in sections 1 and 2. For contribution tables or framework claims, also apply
the 4-tier cold grading rubric in
`../sv-review/references/anti-optimism-referee.md` before offering
`sv-idea-evaluate`. A data-refuted core mechanism locks the verdict.

See: ../sv-idea/references/procedure.md
See: ../sv-idea/references/fatal-flaws.md
See: ../sv-idea/references/novelty-verdict-limits.md
See: ../sv-review/references/anti-optimism-referee.md
