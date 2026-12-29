# Framework-tagged assumption relaxation pathways

## Contents

1. Three-axis classification tag: `[Data | Framework | Regime]`
2. Five relaxation families
3. Four-step filtering rule
4. Worked example (design-based and network causal inference)
5. Sources

## 1. Three-axis classification tag: `[Data | Framework | Regime]`

Classify every theorem on three orthogonal axes before proposing any
relaxation. Never suggest a relaxation outside the paper's axis tags.

| Axis | Allowed tags | Meaning |
|---|---|---|
| `Data` | `IID`, `MIX`, `TS`, `MARKOV`, `PANEL`, `SPATIAL`, `SEQ`, `NETWORK`, `MDS` | Dependence and sampling structure (`MDS` = martingale difference sequence; `NETWORK` = interference or graph-dependent units) |
| `Framework` | `PAR`, `SEMI`, `NONPAR` | Parametric, semiparametric (finite-dimensional target with infinite-dimensional nuisance), or nonparametric |
| `Regime` | `CLA`, `PROP`, `HD`, `FS`, `ONLINE` | Classical fixed-$p$, proportional ($p/n \to \gamma$), high-dimensional ($p \gg n$), finite-sample / finite-population design-based (`FS`), or sequential online |

## 2. Five relaxation families

| Family | Classical restrictive assumption | Natural relaxed variant | Typical replacement machinery | Relevant tags |
|---|---|---|---|---|
| **Dependence** | i.i.d. observations | $\alpha$/$\beta$-mixing, clustered, panel, network interference | Blocking, Stein's method, graph-cluster randomization, Hajek projection | `MIX`, `TS`, `PANEL`, `NETWORK`, `FS` |
| **Tail / Moment** | Bounded or sub-Gaussian errors | Sub-exponential, finite $(2+\delta)$ moments, heavy-tailed | Truncation, Fuk-Nagaev, Huber/Catoni M-estimation, small-ball method | `IID`, `HD`, `FS`, `SEMI` |
| **Curvature / Geometry** | Global strong convexity or strict minimum eigenvalue | Restricted eigenvalue (RE), local curvature, weak identification | Localized empirical processes, compatibility condition, weak-IV / Anderson-Rubin | `HD`, `PAR`, `SEMI`, `NONPAR` |
| **Domain / Dimension** | Fixed dimension $p$ or strict compact support | Growing $p_n$, unbounded covariates, weak overlap / near-zero propensity | High-dimensional CLT (Chernozhukov et al.), trimming/overlap weights, debiased ML | `PROP`, `HD`, `SEMI`, `NONPAR` |
| **Model / Specification** | Correctly specified parametric outcome or linear model | Semiparametric orthogonal score, model-free design-based, misspecified working model | Neyman orthogonality, cross-fitting, Lin (2013) interacted regression adjustment | `SEMI`, `NONPAR`, `FS`, `NETWORK` |

## 3. Four-step filtering rule

Given the confirmed `[Data | Framework | Regime]` tag:

1. **Tag match:** Drop every pathway whose tags are disjoint from the
   theorem's `[Data | Framework | Regime]` (mark `IRRELEVANT`).
2. **Central-difficulty alignment:** Check which surviving pathways directly
   cure a `T2`, `T3`, or `T4` flag from `assumption-audit.md` (promote to
   `ESSENTIAL`).
3. **Proof-break localization:** For each remaining pathway, pinpoint the
   exact proof step where the current proof breaks under the relaxed form
   and identify the replacement theorem (label `CONDITIONAL` if a known
   replacement exists with acceptable rate cost, else `IRRELEVANT`).
4. **Rank and record:** Enter all `ESSENTIAL` and feasible `CONDITIONAL`
   candidates into the Original Assumption Challenge Ledger with rate,
   constant, and scope trade-offs.

## 4. Worked example (design-based and network causal inference)

For a design-based regression adjustment theorem under `[NETWORK | NONPAR | FS]`:

- `ESSENTIAL`: Relaxing i.i.d. superpopulation assumptions to finite-population
  randomization distribution $P(\mathbf{Z} = \mathbf{z})$ with explicit
  exposure mapping $d_i = f_i(\mathbf{Z}, A)$ and Stein's method /
  dependency-graph CLT.
- `ESSENTIAL`: Relaxing bounded potential outcomes to finite $(2+\delta)$
  population moments using finite-population truncation or Lyapunov-type
  conditions.
- `CONDITIONAL`: Relaxing fixed covariate dimension $p$ to moderately
  growing $p_n = o(n^{1/2})$ (Lei and Ding 2021 regime).
- `IRRELEVANT`: Parametric maximum-likelihood Fisher information bounds or
  stationary $\alpha$-mixing time-series blocking.

## 5. Sources

- `guide:STS/relaxation-pathways@018420f` (`gyf9712/stat-theory-skills`, MIT)
