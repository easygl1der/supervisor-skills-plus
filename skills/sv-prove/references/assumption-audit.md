# Assumption load-bearing audit (T1-T4)

## Contents

1. Scope and anchoring rule
2. The four load-bearing tests (T1 to T4)
3. Severity discipline: proof audit vs. editorial review
4. Eight common assumption failure sub-modes
5. Original Assumption Challenge Ledger
6. Four-way routing table
7. Sources

## 1. Scope and anchoring rule

Run the T1-T4 audit ONLY on **load-bearing assumptions** consumed by the
critical chain of the main theorems, anchored strictly to the **central
difficulty claimed in the paper's introduction**. Do not nitpick standard
technical housekeeping conditions (e.g., measurability or finite sample size
$n \ge 2$) unless the proof quietly relies on a stronger version than stated.

## 2. The four load-bearing tests (T1 to T4)

| Test | Name | Definition | Default proof-audit severity |
|---|---|---|---|
| `T1` | Conclusion restatement | An assumption is logically equivalent to (or trivially implies) the theorem's main conclusion (literal circularity). | `S0` (blocks proof) |
| `T2` | Verification target assumed | A high-level condition assumes away the core technical step that a theorem of this type must prove (e.g., assuming Donsker class, asymptotic linearity, oracle support recovery, or exact rate of an estimator without proving it for a leading case). | `S1` (major gap) |
| `T3` | Central difficulty pre-emption | An assumption rules out the exact phenomenon the introduction claims to solve (e.g., selling heavy-tailed robustness while assuming sub-Gaussian noise, or selling weak overlap while assuming bounded propensity $\eta \le e(x) \le 1-\eta$). | Capped at `S1` in proof audit; **fatal/major** in editorial review |
| `T4` | Comparative axis reversal | The paper claims to generalize or relax prior work X, yet assumes a strictly stronger condition on a headline axis (dimension, moments, dependence, sparsity, or smoothness) without flagging the trade-off. | `S1` or `S2` |

## 3. Severity discipline: proof audit vs. editorial review

Keep mathematical correctness separate from publication impact:

- A theorem can be **mathematically valid** under a `T3` assumption (the
  implication $A \implies B$ holds cleanly) while being **editorially
  fatal** because the introduction oversold what $A$ allows.
- Therefore, `sv-prove-audit` caps pure `T3` / `T4` issues at `S1` (noting
  the editorial consequence explicitly) and routes prose overclaims to
  `sv-write-polish` or `sv-review-once`, whereas `T1` circularity is `S0`.

## 4. Eight common assumption failure sub-modes

Check for these recurring traps in statistical and causal theory:

1. **Oracle nuisance rate assumed (`T2`):** Assuming $\|\hat\eta - \eta\| = o_P(n^{-1/4})$
   with no primitive verification or example estimator.
2. **Hidden uniformity (`T2`/`T3`):** Pointwise assumption used as if
   uniform over a parameter class or over growing dimension $p_n$.
3. **Sub-Gaussian / boundedness smuggling (`T3`):** Claiming heavy-tail or
   robust inference while invoking Hoeffding or sub-Gaussian maximal
   inequalities inside an appendix lemma.
4. **Independence smuggling under interference/clustering (`T3`):** Writing
   a network or clustered setting in Section 2, then applying i.i.d.
   Lyapunov CLT or unclustered U-statistic bounds in the proof.
5. **Bounded inverse eigenvalue / strict positivity smuggling (`T3`):**
   Selling high-dimensional or weak-overlap regimes while assuming a fixed
   positive lower bound on minimum eigenvalues or exposure probabilities.
6. **Sample-splitting amnesia (`T2`):** Citing cross-fitting / orthogonal
   score rates while estimating nuisances on the full sample without
   controlling empirical-process complexity.
7. **Deterministic tuning assumption (`T2`/`T3`):** Proving guarantees for a
   deterministic oracle tuning parameter $\lambda^*$ while the algorithm
   uses data-driven cross-validation.
8. **Silent comparative tightening (`T4`):** Dropping one assumption from
   prior work while quietly adding a stronger smoothness, sparsity, or
   moment condition elsewhere.

## 5. Original Assumption Challenge Ledger

Emit one row for every assumption flagged by `T1`-`T4` (do not emit rows for
unflagged housekeeping conditions):

| Assumption label | Test (`T1`-`T4`) | Natural weaker variant | Exact proof step needing current form | Defense / Feasibility of relaxation | Route |
|---|---|---|---|---|---|
| `A3` | `T3` | Finite $(2+\delta)$ moments instead of sub-Gaussian | Lemma 2 Eq. (14) uses sub-Gaussian maximal inequality | Replace with Fuk-Nagaev / truncation; adds $(\log n)$ factor | `sv-prove-sharpen` |

## 6. Four-way routing table

| Finding profile | Route to | Action |
|---|---|---|
| `T1` circularity or broken proof step | `sv-prove-repair` | Repair proof (Phase A first) |
| `T2`/`T3` assumption too strong, relaxation mathematically viable | `sv-prove-sharpen` | Filter relaxation pathways and weaken assumption |
| `T3`/`T4` theorem valid as proved, introduction oversells scope | `sv-write-polish` | Align introduction and abstract claims to proved conditions |
| Unresolved `T3`/`T4` trade-off affecting venue fit | `sv-review-once` | Flag as editorial MAJOR/CRITICAL before submission |

## 7. Sources

- `guide:STS/assumption-loadbearing-audit@018420f`
  (`gyf9712/stat-theory-skills`, MIT)
