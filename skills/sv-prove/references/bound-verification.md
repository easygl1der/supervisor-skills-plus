# Theoretical bound and rate verification (`T` / `E` / `TL`)

## Contents

1. Claim Evidence Ledger vocabulary (7 states and 10 reason codes)
2. Three match levels: `T`, `E`, and `TL`
3. Bound Anatomy and five isolation devices (for `TL`)
4. Multi-arm rate verification designs (for `T`)
5. Seven-step `CONTRADICTED` triage protocol
6. Submission-killer forensic flags
7. Sources

## 1. Claim Evidence Ledger vocabulary (7 states and 10 reason codes)

Every theoretical claim verified by Monte Carlo simulation or numerical
computation receives one terminal state in the Claim Evidence Ledger
(`research-core/assets/templates/claim-ledger.md`):

- `PLANNED`: registered in design; not yet executed.
- `YES[strong]`: meets required match level across all arms, precision
  verified, stress regimes covered, zero submission-killer flags.
- `YES[weak]`: meets required match level on primary grid, with minor
  documented precision or regime caveats.
- `PARTIAL[codes]`: passes some dimensions but fails one or more adequacy
  checks (never upgraded to `YES[*]`; cite reason codes).
- `NO`: evidence fails to support claim without a direct contradiction
  (underpowered or uninformative grid).
- `CONTRADICTED[code]`: statistically significant violation of the claimed
  bound, rate, or identity; triggers the 7-step triage protocol below.
- `HYPOTHESIS-ONLY`: untested conjecture or analytical claim with no
  simulation design.

Ten standardized reason codes explaining `PARTIAL[codes]` or
`CONTRADICTED[code]`:
`path` (wrong estimand/code path), `metric` (wrong loss norm), `precision`
(MCSE too large), `grid` (sample-size or parameter grid too narrow),
`comparator` (missing or unfair incumbent), `reporting` (incomplete table
notes/seeds), `stress-coverage` (no boundary/failure DGP),
`identification-mismatch` (DGP violates theorem's own conditions), `term`
(individual bound term fails isolation), `constant` (explicit envelope
constant violated).

Two-axis scoring invariant: **Coverage** (did the design test every claim
dimension?) and **Evidentiary Strength** (did numbers pass?) are separate.
Failing any adequacy dimension caps the row at `PARTIAL[code]`.

## 2. Three match levels: `T`, `E`, and `TL`

Pick the required match level from the theorem statement BEFORE running:

| Level | Theorem form | Verification criterion |
|---|---|---|
| `T` (Trend) | Asymptotic order $O_P(r_n)$ or $\Theta(r_n)$ with implicit constants | Normalized loss ratio $\hat L_n / r_n$ stabilizes across a multi-arm grid varying EVERY parameter appearing in $r_n$, plus rival-rate discrimination (log-log slope distinguishes $r_n$ from slower/faster rivals). **Never test an $O_P$ rate via raw RMSE at one $n$ alone.** |
| `E` (Envelope) | Explicit single inequality $L \le C \cdot r_n$ with stated constant $C$ | Simultaneous one-sided upper confidence limit $\hat L + z \cdot \mathrm{MCSE} \le C \cdot r_n$ with **zero tolerance band** (explicit inequalities do not get a fudge factor), plus tightness ratio $\hat L / (C \cdot r_n)$ reaching `min_tightness` (default `0.1`, proving the bound is not vacuously loose). |
| `TL` (Term-Level) | Multi-term bound $L \le T_1 + \dots + T_K$ or exact variance/bias identity | Pre-declared **Bound Anatomy** reconciling LHS and RHS term-by-term, verified using at least one of the 5 Isolation Devices below. |

## 3. Bound Anatomy and five isolation devices (for `TL`)

Before running a `TL` simulation, declare a **Bound Anatomy** table listing
each term $T_k$, its exact analytical formula, the parameters driving it,
and how it is isolated:

1. **Component decomposition with known truth:** Compute exact finite-sample
   oracle components (e.g., true bias vs. variance, or true direct vs.
   spillover term) separately from total error.
2. **Regime isolation (dominance ratio >= 10):** Construct a parameter
   setting where $T_k / \sum_{j \ne k} T_j \ge 10$ so $T_k$ dominates total
   error cleanly.
3. **Switch-off design:** Set parameters so selected terms vanish identically
   ($T_j = 0$) and verify the remaining terms match the bound.
4. **Multivariate exponent fit:** Vary $(n, p, s, \sigma)$ orthogonally and
   regress $\log \hat L$ on $\log$-parameters to recover each term's
   exponents simultaneously.
5. **Crossover location:** Sweep across the theoretical phase boundary
   $T_1(\theta^*) = T_2(\theta^*)$ and verify the empirical elbow matches
   $\theta^*$.

## 4. Multi-arm rate verification designs (for `T`)

Match the simulation grid to the theorem's exact regime:

- **Exact / $O_P$ rate:** At least 4 geometrically spaced sample sizes
  ($n_1, \dots, n_4$) plus normalized ratio $\hat L / r_n$ and rival-rate
  slope test.
- **Moment / tail boundary:** Vary tail index $\alpha$ across the theorem's
  moment threshold (e.g., $t_\nu$ with $\nu$ above and below $2+\delta$).
- **Proportional / high-dimensional regime:** Hold $p/n = \gamma$ fixed
  (or scale $s \log p / n$) across increasing $n$.
- **Local alternatives:** Scale signal $h / \sqrt{n}$ to trace nontrivial
  power curve between nominal size $\alpha$ and 1.
- **Tuning trade-off:** Sweep $\lambda$ across theory-optimal rate and
  off-rate values to confirm the U-shaped risk curve.
- **Nuisance rate (causal / semiparametric):** Inject synthetic nuisance
  errors at rates $n^{-a}$ spanning **both sides** of the theoretical
  threshold (e.g., $a < 1/4$ vs. $a > 1/4$) to prove double-robustness or
  orthogonality actually kicks in where claimed.

## 5. Seven-step `CONTRADICTED` triage protocol

When any claim hits `CONTRADICTED[code]`, execute strictly in order before
editing theory or code:

1. **Replication:** Re-run with the exact same seed to confirm determinism.
2. **Metric:** Verify code computes the exact norm/loss in the theorem
   (e.g., $\ell_2$ vs. $\ell_2^2$, normalized vs. unnormalized).
3. **DGP:** Verify the simulated DGP satisfies every stated hypothesis of
   the theorem (no accidental `identification-mismatch`).
4. **Computation:** Check numerical stability, solver tolerances, matrix
   conditioning, and convergence flags.
5. **Precision and fresh seed:** Check simultaneous confidence limits and
   re-run on a **fresh seed** (`run_again`) to separate Monte Carlo fluke
   from systematic violation.
6. **Localization:** Isolate the exact term, constant, or regime where the
   violation occurs.
7. **What survives:** Record honestly whether the bug is in code, whether
   the constant/term needs repair (`sv-prove-repair`), or whether the claim
   must be narrowed.

## 6. Submission-killer forensic flags

Clear all three flags before marking any theoretical simulation `YES[*]`:

- `SELECTION_RISK`: DGPs, seeds, or hyperparameters selected after viewing
  simulation results without pre-registration (`sv-experiment-prereg`).
- `TUNING_GAP`: Theory proved for an oracle deterministic tuning parameter
  while simulations use a different or data-driven rule without proving
  equivalence.
- `COMP_GAP`: Estimator requires solving a non-convex or NP-hard objective
  in theory while simulations run a heuristic solver without certifying
  convergence to the theoretical optimum.

## 7. Sources

- `guide:STS/theory-simulation@018420f`,
  `guide:STS/term-level-bound-verification@018420f`, and
  `guide:STS/rate-verification-designs@018420f`
  (`gyf9712/stat-theory-skills`, MIT)
