# Field profile: Causal inference

Code: CI
Status: partial
Version: 0.5 (2027-01-01)
Scope: causal inference methods and applied causal studies (identification
arguments, design-based estimators, sensitivity analysis). Current rules lean
on econometrics-journal guides; statistics and epidemiology conventions are
not yet evidenced.

## Contents
Sources; Paper types; Typical structure (with 6-Step Draft Skeleton and
Method block); What reviewers and advisors care about; Eight Causal
Inference Blocker Sanity Checks; Tone and phrasing; Citation norms; Figures
and tables; Rigor and threats; Checklist additions; Known disagreements;
Unknown; Changelog.

Rules follow `references/core/precedence.md`. Every rule from the Awesome
Journal Skills guides (AJS) is a candidate: the guides are published but
written for specific econometrics journals. A rule becomes confirmed only when
5 to 10 exemplar papers from the user's target venues agree. Core rules still
apply, including the rule that causal language needs a causal design
(`references/core/claims-evidence.md`).

## Sources
1. Awesome-Journal-Skills (AJS), https://github.com/brycewang-stanford/Awesome-Journal-Skills,
   commit 932eb23331721b16e967c59f093781be1928b498 (cited as `@932eb23`),
   MIT License, Copyright (c) 2026 Bryce Wang. Rules are restated in our own
   words; no paragraphs are copied. Files used:
   - `Econometrica-Skills/skills/ecta-identification/SKILL.md`
   - `Econometrica-Skills/skills/ecta-robustness/SKILL.md`
   - `Econometrica-Skills/skills/ecta-writing-style/SKILL.md`
   - `Econometrica-Skills/skills/ecta-literature-positioning/SKILL.md`
   - `Econometrica-Skills/skills/ecta-tables-figures/SKILL.md`
   - `Econometrica-Skills/skills/ecta-replication-package/SKILL.md`
   - `Journal-of-Econometrics-Skills/skills/joe-identification-strategy/SKILL.md`
   - `Journal-of-Econometrics-Skills/skills/joe-data-analysis/SKILL.md`
   - `Journal-of-Business-and-Economic-Statistics-Skills/skills/jbes-identification-strategy/SKILL.md`
   - `Journal-of-Business-and-Economic-Statistics-Skills/skills/jbes-literature-positioning/SKILL.md`
2. `gyf9712/stat-theory-skills` @ `018420f` (v1.21.0), MIT License,
   Copyright (c) 2026 gyf9712 (T2/T3 assumption audit, nuisance-rate grids,
   relaxation pathways, rewritten).
3. Design-based finite-population causal inference conventions (JASA / AoS /
   JRSS-B): Rubin (2008) outcome-blinding design principle, Peng Ding (2024)
   *A First Course in Causal Inference* notation baseline, and clean-room
   design-audit ideas (no text or code copied from CC BY-SA sources).

## Paper types
- Identification or estimator paper: the contribution is a new
  identification result or an estimator with derived inference; the design
  is a vehicle, not the contribution. [src: guide:AJS/ecta-identification@932eb23] (candidate)
- Applied causal study: the contribution is a credible estimate of a named
  estimand; at a methods journal an off-the-shelf design whose estimate is
  the whole point belongs at an applied venue instead.
  [src: guide:AJS/ecta-identification@932eb23] (candidate)
- Applied paper inside a methods venue: must argue that the application
  actually needs the new method (for example a weak first stage that the
  method is built for). [src: guide:AJS/jbes-identification-strategy@932eb23] (candidate)

## Typical structure
- Methods paper skeleton: introduction with an informal main result, setup
  and numbered assumptions, identification and asymptotic results with proof
  sketches, simulation evidence, empirical application, short conclusion,
  full proofs in a supplement. [src: guide:AJS/ecta-writing-style@932eb23] (candidate)
- Define the target parameter as a functional of the population
  distribution before any estimator appears; identification is a population
  property, not a sample one. [src: guide:AJS/ecta-identification@932eb23; guide:AJS/joe-identification-strategy@932eb23] (candidate)
- Order the formal core as identification, then regularity conditions, then
  consistency, rate, limiting distribution and variance estimator, then
  finite-sample evidence, then robustness.
  [src: guide:AJS/jbes-identification-strategy@932eb23; guide:AJS/joe-identification-strategy@932eb23] (candidate)
- Counterfactuals and policy claims are limited to objects the
  identification argument delivers. [src: guide:AJS/ecta-identification@932eb23] (candidate)

### Standard 6-Step Causal Draft Skeleton
When drafting or evaluating a candidate causal method or route (including
negative or aborted branches documented for transparency), write all six
steps explicitly so readers can verify every link without hidden notation:
1. **Setting and explicit assumptions:** fixed or superpopulation structure,
   assignment mechanism, interference scope, and a strict split between
   point-estimation assumptions and variance/asymptotic assumptions.
2. **Estimand (with minimal toy example):** formal population target plus a
   3-4 unit hand-calculated example showing what the estimand measures.
3. **Point estimator and adjustment mechanism:** step-by-step derivation from
   baseline HT/difference-in-means to any centering, weighting, or covariate
   adjustment, noting exact degenerate or zeroed-out components.
4. **Inference, variance estimator, and testing:** closed-form variance
   estimator, conservatism/consistency regime conditions, and any finite-sample
   randomization test.
5. **Exact breakdown points, counterexamples, and principled critique:**
   algebraic reduction to incumbents, smallest counterexamples where coverage
   or unbiasedness fails, and honest scope limits.
6. **Disposition verdict:** keep, demote to supporting lemma, pivot to design
   change, or valid negative termination. [src: user:2027-01-01] (candidate)

### Method block for quick reads
When sv-quickread or study summarises a causal paper on one page, the
method block states, in this order:
- Identifying assumptions: each one by its label in the paper (exclusion,
  parallel trends, continuity at a cutoff, unconfoundedness, rank or
  support), and which result needs it. [src: guide:AJS/ecta-identification@932eb23; guide:AJS/joe-identification-strategy@932eb23] (candidate)
- Estimand: the population quantity (for example an average effect on a
  named population or a structural parameter), and whether it is point or
  set identified. [src: guide:AJS/ecta-identification@932eb23] (candidate)
- Estimator: the procedure, its nuisance parts and tuning choices, and any
  first-stage correction (orthogonal score, influence-function adjustment).
  [src: guide:AJS/joe-identification-strategy@932eb23] (candidate)
- Inference: the variance estimator or resampling scheme, the clustering or
  dependence it allows, and whether it is robust to weak identification.
  [src: guide:AJS/ecta-identification@932eb23; guide:AJS/jbes-identification-strategy@932eb23] (candidate)
- Threats: which assumption is most likely to fail in the application, the
  sensitivity analysis the authors run, and what the paper concedes.
  [src: guide:AJS/ecta-robustness@932eb23; guide:AJS/jbes-identification-strategy@932eb23] (candidate)

## What reviewers and advisors care about
1. Identification is argued, not asserted: each condition is numbered, and
   the paper shows what fails without it (a counterexample or a set that
   becomes non-singleton). [src: guide:AJS/ecta-identification@932eb23] (candidate)
2. Point versus partial identification is stated honestly; if only a set is
   identified, the set is characterised. [src: guide:AJS/ecta-identification@932eb23; guide:AJS/joe-identification-strategy@932eb23] (candidate)
3. Standard errors are licensed by a stated theorem; if an off-the-shelf
   estimator is used, cite the precise result that justifies the inference.
   [src: guide:AJS/ecta-identification@932eb23] (candidate)
4. Near the boundary of identification (weak instruments, near-singular
   Jacobian, sparse support) the paper offers inference that stays valid
   there rather than relying on pointwise asymptotics.
   [src: guide:AJS/ecta-identification@932eb23; guide:AJS/joe-identification-strategy@932eb23] (candidate)
5. The assumptions are plausible for the paper's own data, not only for a
   convenient model. [src: guide:AJS/jbes-identification-strategy@932eb23] (candidate)
6. Separate what is identified nonparametrically from what rests on
   functional-form assumptions. [src: guide:AJS/ecta-identification@932eb23] (candidate)

## Eight Causal Inference Blocker Sanity Checks
Run these eight domain redlines before endorsing any causal estimator,
variance bound, or methodological route:
1. **Unit-vs-dyad / baseline reduction check:** Does reordering sums or
   aggregating outcomes algebraically collapse the proposed estimator or
   variance into an existing unit-level or incumbent theorem?
2. **Estimand authenticity (anti-goalpost-moving):** Is the target estimand
   substantively meaningful, or reverse-engineered to keep a convenient score
   unbiased (check weighting distortions under binary step outcomes)?
3. **Point-vs-inference assumption split:** Does the narrative advertise
   "model-free" or "no exposure mapping" from point estimation while variance
   conservatism or CLT silently requires linearity, additivity, or bounded
   degree?
4. **Interaction and binary-outcome survival:** Under pairwise endpoint
   interactions or bounded binary outcomes, test a 3-4 unit star and triangle
   by hand; flag if the variance bound loses conservatism or drops core
   interactions retained by incumbents.
5. **Centering / adjustment degeneracy and fairness:** Verify whether
   leave-out centering zeroes out any advertised channel, and never compare a
   zero-covariate scalar centering rate against a $d$-dimensional regression
   adjustment rate.
6. **Baseline fidelity (no strawman comparisons):** Confirm every benchmark
   script implements the actual incumbent estimator named in figure titles and
   tables rather than a stripped SUTVA strawman.
7. **Primitive vs. high-level regularity honesty:** Flag theorems whose
   asymptotic corollaries rely on unproved spectral, concentration, or
   consistency assumptions presented as finished proofs.
8. **Design-change over analytic epicycles:** When single-stage randomization
   collapses exposure support, ask whether a simpler experimental design
   (e.g., two-stage saturation or stratified probabilities) solves the root
   cause without stacking multi-stage analytic patches. [src: user:2027-01-01] (candidate)

## Tone and phrasing
- Keep three kinds of statement visibly apart: assumed, proved in this
  paper, and cited from elsewhere. [src: guide:AJS/ecta-writing-style@932eb23] (candidate)
- Replace "standard regularity conditions" and "clearly identified" with
  the labelled list of conditions. [src: guide:AJS/joe-identification-strategy@932eb23; guide:AJS/ecta-identification@932eb23] (candidate)
- Report effects in interpretable units, not only as coefficients.
  [src: guide:AJS/ecta-identification@932eb23] (candidate)

## Citation norms
- For each close prior result, state one formal relation: nests it,
  generalises it, weakens its assumption, or supplies what it lacked.
  [src: guide:AJS/ecta-literature-positioning@932eb23] (candidate)
- Back every "nests" or "generalises" claim with an explicit special case,
  usually a short corollary or remark. [src: guide:AJS/ecta-literature-positioning@932eb23] (candidate)
- Attribute each identifying assumption to the work that introduced it and
  the work that first relaxed it; cite the original theorem, not a survey.
  [src: guide:AJS/ecta-literature-positioning@932eb23] (candidate)
- When the method adapts a statistics or ML idea, position it against both
  the statistics or ML original and the econometric incumbent.
  [src: guide:AJS/jbes-literature-positioning@932eb23] (candidate)

## Figures and tables
- Put the decisive identification checks in the body and the full battery
  in the appendix. [src: guide:AJS/ecta-robustness@932eb23] (candidate)
- Every table note names the estimator and the clustering or dependence
  assumption behind the standard errors. [src: guide:AJS/ecta-tables-figures@932eb23] (candidate)
- Numbers in the text match the tables exactly, and each exhibit traces to
  a named script. [src: guide:AJS/ecta-tables-figures@932eb23] (candidate)

## Rigor and threats
- Pair observational claims with a sensitivity analysis for unobserved
  confounding (for example a bound on how strong a confounder must be).
  [src: guide:AJS/ecta-identification@932eb23] (candidate)
- For staggered adoption, use estimators that remain valid under
  heterogeneous effects across cohorts, and report a pre-trend sensitivity
  analysis rather than only a pre-trend test. [src: guide:AJS/ecta-identification@932eb23] (candidate)
- For IV designs, report first-stage strength with a measure robust to
  heteroskedasticity and an interval that stays valid under weak
  instruments. [src: guide:AJS/ecta-identification@932eb23] (candidate)
- For regression discontinuity, report bias-aware inference and a
  manipulation test at the cutoff. [src: guide:AJS/ecta-identification@932eb23] (candidate)
- For experiments with many outcomes, use randomization-based inference and
  control the family-wise error rate. [src: guide:AJS/ecta-identification@932eb23] (candidate)
- Few clusters call for a wild cluster bootstrap or similar small-cluster
  correction. [src: guide:AJS/ecta-robustness@932eb23] (candidate)
- Simulation results are part of the replication package: seeded, rerun
  from one master script, environment pinned.
  [src: guide:AJS/ecta-replication-package@932eb23] (candidate)

### Design-based finite-population and network causal inference (JASA / AoS / JRSS-B)
- **Randomization distribution first:** State the exact assignment mechanism
  $P(\mathbf{Z} = \mathbf{z})$ (CRE, SRE, rerandomization, cluster-RCT,
  two-stage or graph-cluster randomization) and align potential-outcome
  notation to Peng Ding (2024) without inventing ungrounded network symbols.
  [src: lit:ding2024; user:2026-12-29] (candidate)
- **Rubin (2008) outcome-blinding audit:** Inspect assignment vectors
  $\mathbf{Z}$, network adjacency $A$, exposure distribution
  $D_i = f_i(\mathbf{Z}, A)$, covariate balance, and missingness patterns
  strictly blind to observed treated outcomes $Y_i^{\text{obs}}$ during
  design and pre-registration. [src: lit:rubin2008] (candidate)
- **Post-treatment bad-control guard:** Never adjust for post-assignment
  covariates $X_i(\mathbf{Z})$ in regression adjustment (e.g., Lin 2013
  interacted OLS); verify every covariate is measured strictly prior to
  assignment. [src: lit:ding2024] (candidate)
- **Interference randomization-vs-clustering warning:** Under spillover or
  network interference, **do not lazily cluster standard errors at a higher
  level and pretend interference is handled**. Clustering standard errors
  changes only variance estimation; spillover biases the contrast and
  estimand itself. Specify an interference-aware estimand, an explicit
  exposure mapping $d_i = f_i(\mathbf{Z}, A)$ (with misspecification risk
  stated), and verify exposure positivity $\pi_i(d) = P(f_i(\mathbf{Z}, A)=d) > 0$
  via Monte Carlo draws from the true randomization distribution.
  [src: lit:ding2024; user:2026-12-29] (candidate)
- **Relaxation pathways for causal theory (`sv-prove-sharpen`):** Prioritize
  high-value causal relaxations (`i.i.d. -> Clustered/Panel/Network`,
  `Parametric -> Semiparametric orthogonal scores / DML`,
  `Sub-Gaussian -> Small-ball / Heavy-tailed`,
  `Correct specification -> Misspecification / Lin 2013 design-based`).
  [src: guide:STS/relaxation-pathways@018420f] (candidate)
- **Five-part assumption counterexample & directed textbook reconciliation:**
  When studying or critiquing a theoretical causal paper (`sv-study-paper`,
  `sv-quickread-card`), avoid hand-waving what happens if an assumption is
  dropped. For every load-bearing assumption, give: (1) formal statement,
  (2) exact step in the proof where it enters, (3) a concrete minimal
  numerical or algebraic counterexample showing failure when dropped,
  (4) whether it can be weakened and at what cost, and (5) an explicit
  directed relation to the field's canonical textbook (which setting nests
  or generalizes which, never reversing direction). Pair key estimators and
  variance estimators with a fixed-seed Box four-gate stress test
  separating "wrong but useful" buffers from "wrong and not useful"
  breakdowns. [src: user:2026-12-30] (candidate)

## Checklist additions

### CI-01 Estimand defined before estimator
- [ ] Check: The target parameter is defined as a population quantity
  before any estimator, and the paper says whether it is point or set
  identified.
- Why: Readers and referees cannot judge an estimator whose target is
  implicit.
- Status: candidate
- Scope: field:ci
- Owner: sv-write-section, sv-review-once, sv-proposal, sv-experiment-prereg
- Src: guide:AJS/ecta-identification@932eb23; guide:AJS/joe-identification-strategy@932eb23

### CI-02 Identifying assumptions labelled and shown to bind
- [ ] Check: Each identifying assumption is numbered, used by label in the
  results, and accompanied by what goes wrong without it.
- Why: Unlabelled or unexplained conditions are the first referee
  complaint at methods venues.
- Status: candidate
- Scope: field:ci
- Owner: sv-write-section, sv-review-once, sv-review-loop
- Src: guide:AJS/ecta-identification@932eb23; guide:AJS/joe-identification-strategy@932eb23

### CI-03 Inference justified by a stated result
- [ ] Check: The standard errors or intervals cite the theorem (own or
  published) that justifies them, including the dependence or clustering
  structure assumed.
- Why: Standard errors without supporting asymptotics are a common
  rejection reason.
- Status: candidate
- Scope: field:ci
- Owner: sv-review-once, sv-review-loop, sv-experiment
- Src: guide:AJS/ecta-identification@932eb23

### CI-04 Weak or boundary identification handled
- [ ] Check: If the design can be weakly identified (weak first stage,
  sparse support near a cutoff, few treated cohorts), the paper reports
  inference that remains valid there.
- Why: Pointwise asymptotics mislead in exactly these regimes.
- Status: candidate
- Scope: field:ci
- Owner: sv-experiment, sv-review-once
- Src: guide:AJS/ecta-identification@932eb23; guide:AJS/jbes-identification-strategy@932eb23

### CI-05 Sensitivity analysis for the weakest assumption
- [ ] Check: The paper names the identifying assumption most likely to fail
  in its data and reports a sensitivity analysis for it.
- Why: A design is only as credible as its least plausible assumption.
- Status: candidate
- Scope: field:ci
- Owner: sv-experiment, sv-write-section, sv-review-once
- Src: guide:AJS/ecta-identification@932eb23; guide:AJS/jbes-identification-strategy@932eb23

### CI-06 Claims limited to identified objects
- [ ] Check: Every counterfactual or policy statement concerns an object the
  identification argument delivers; extrapolations are labelled as such.
- Why: Claims beyond the identified set are unsupported by the design.
- Status: candidate
- Scope: field:ci
- Owner: sv-write-section, sv-review-loop
- Src: guide:AJS/ecta-identification@932eb23

### CI-07 Quick-read method block complete
- [ ] Check: A one-page summary of a causal paper states identifying
  assumptions, estimand, estimator, inference and threats.
- Why: Without these five a summary cannot be checked against the paper.
- Status: candidate
- Scope: field:ci
- Owner: sv-quickread-card, sv-study
- Src: guide:AJS/ecta-identification@932eb23; guide:AJS/joe-identification-strategy@932eb23

### CI-08 Identifying and nuisance-rate assumptions audited via T2/T3
- [ ] Check: Identifying and nuisance-rate assumptions pass `T2`/`T3`
  (neither oracle nuisance rate nor strict overlap is assumed away when the
  paper sells weak overlap or slow nuisances), and nuisance-rate simulations
  span both sides of the theoretical threshold $n^{-a}$.
- Why: Assuming away the central causal bottleneck makes the theoretical
  guarantee vacuous for referees.
- Status: candidate
- Scope: field:ci
- Owner: sv-prove-audit, sv-experiment, sv-review-once
- Src: guide:STS/assumption-loadbearing-audit@018420f; guide:STS/rate-verification-designs@018420f

### CI-09 Design-based randomization, exposure positivity, and interference guard
- [ ] Check: Experimental or network causal papers define the randomization
  distribution $P(\mathbf{Z}=\mathbf{z})$, verify covariate balance and
  missingness blind to observed outcomes, block post-treatment bad controls,
  verify exposure positivity $\pi_i(d) > 0$, and never claim higher-level
  clustered SEs fix spillover bias in the estimand.
- Why: Spillover biases the estimand itself; clustering SEs alone leaves
  bias unaddressed and misleads inference.
- Status: candidate
- Scope: field:ci
- Owner: sv-idea-evaluate, sv-experiment-prereg, sv-review-once
- Src: lit:ding2024; lit:rubin2008; user:2026-12-29

### CI-10 Dual-track refutation and sensitivity battery
- [ ] Check: Observational causal claims run at least two refutation branches
  (placebo/negative control plus sensitivity analysis such as Rosenbaum
  $\Gamma$, `sensemakr` partial $R^2$, Oster $\delta$, or Manski bounds);
  design-based/network claims run dual refuters (noisy-covariate/$K/N$ stress,
  exposure-misspecification/hidden-edge check, and Able-to-Fail mutation).
- Why: Point estimates and nominal SEs pass even when identification or
  coding breaks; active refutation separates useful approximations from
  misleading ones.
- Status: candidate
- Scope: field:ci
- Owner: sv-experiment-prereg, sv-experiment-runs, sv-review-once
- Src: lit:rosenbaum2002; lit:cinelli2020; user:2026-12-30

### CI-11 Exposure-mapping split and four-topology interference stress
- [ ] Check: Network interference papers separate the exposure mapping
  definition from the structural interference assumption (Sävje 2024) and
  stress-test estimators across at least four graph families (sparse ER,
  compact-block SBM, triadic-closure ER+TC, and star/hub graphs) rather than
  only sparse ER.
- Why: Sparse ER graphs drive common-friend counts $N_{ij}\to 0$ and hide
  triangle-count variance $\sum_k t_k^2$ and truncated-kernel failures.
- Status: candidate
- Scope: field:ci
- Owner: sv-idea-evaluate, sv-experiment-feasibility, sv-review-once
- Src: lit:savje2024; lit:leung2022; user:2026-12-30

### CI-12 Studentized randomization inference and non-sharp null guard
- [ ] Check: Randomization tests used to test a weak null (zero average
  effect under heterogeneous effects) use a studentized test statistic rather
  than raw difference-in-means when arm sizes are unequal, and network
  randomization tests for non-sharp nulls restrict permutations to valid
  conditioning sets (biclique / focal-unit conditioning).
- Why: Unstudentized FRT under unequal arms and heterogeneous effects inflates
  Type-I error well above nominal $\alpha$.
- Status: candidate
- Scope: field:ci
- Owner: sv-prove-audit, sv-experiment-prereg, sv-review-once
- Src: lit:wuding2021; lit:puelz2022; user:2026-12-30

### CI-13 Overlap, effective sample size, and HonestDiD pre-trend guard
- [ ] Check: IPW/Hájek/AIPW studies report minimum propensity or exposure
  probability, Kish effective sample size (ESS), and trimming sensitivity;
  event-study / DiD designs report HonestDiD smoothness or relative-magnitude
  sensitivity rather than relying on insignificant pre-trend p-values.
- Why: Extreme inverse-probability weights collapse finite-sample coverage
  and low-power pre-trend tests do not establish parallel trends.
- Status: candidate
- Scope: field:ci
- Owner: sv-experiment-runs, sv-experiment-numbers, sv-review-once
- Src: lit:crump2009; lit:rambachan2023; user:2026-12-30

### CI-14 Baseline algebraic reduction and 3-node toy counterexample gate
- [ ] Check: Every new causal estimator or variance bound passes a 5-line
  algebraic reduction check against closest incumbents (verifying it does not
  collapse to an existing theorem) and a 3-4 unit exact-arithmetic toy test
  (including pairwise interactions and binary step outcomes) before scaled
  simulations or full proofs.
- Why: Hidden reductions and pairwise-interaction variance failures are caught
  in minutes on 3-node graphs rather than after weeks of epicycle building.
- Status: candidate
- Scope: field:ci
- Owner: sv-idea-fatal-flaws, sv-prove-design, sv-prove-audit
- Src: user:2027-01-01

### CI-15 Estimand-inference assumption parity and 6-step draft completeness
- [ ] Check: Causal method drafts explicitly separate point-estimation
  assumptions from variance/CLT assumptions, verify no strawman baseline or
  zero-vs-$d$-covariate unfair comparison, and present all six steps from
  setting and assumptions through exact breakdown points and disposition.
- Why: Mixing model-free point claims with linear-additive inference hides
  load-bearing restrictions and prevents honest evaluation by referees.
- Status: candidate
- Scope: field:ci
- Owner: sv-write-section, sv-review-once, sv-review-panel
- Src: user:2027-01-01

## Known disagreements
- Meaning of "identification": in applied economics it often means a
  credible research design for a causal effect; in econometric theory it
  means a one-to-one map from the data distribution to the parameter; in
  statistics and epidemiology the same idea is usually phrased through
  potential outcomes or causal graphs and stated assumptions such as
  positivity and consistency. AJS takes the econometric-theory reading.
  Decide per venue via sv-write-style-mine. [src: guide:AJS/ecta-identification@932eb23] (candidate)
- Econometrics guides expect a derived limiting distribution for any new
  estimator; many applied causal venues accept a cited estimator with a
  design argument. Decide per venue. [src: guide:AJS/ecta-identification@932eb23; guide:AJS/jbes-identification-strategy@932eb23] (candidate)

## Unknown
- Conventions at statistics, epidemiology and ML causal venues (JASA,
  Biometrika, American Journal of Epidemiology, CLeaR, causal tracks at ML
  conferences): no AJS skill read for these; needs 5 to 10 exemplar papers
  via sv-write-style-mine (`sv-supervisor-harvest --new-field causal`).
- Whether causal graphs (DAGs) are expected in the target venues.
- Typical section lengths: not measured from exemplars.

## Changelog
- 0.1 (2026-10-13): stub created.
- 0.2 (2026-10-16): candidate rules from AJS @932eb23 (Econometrica, Journal
  of Econometrics, JBES skills); method block for quick reads; CI-01 to CI-07.
- 0.3 (2026-12-29): added JASA/AoS/JRSS-B design-based finite-population
  and network interference rules (Rubin outcome-blinding, randomization vs.
  clustering warning, Peng Ding 2024 notation), plus CI-08 and CI-09.
- 0.4 (2026-12-30): added causal verification side-branch rules CI-10 to CI-13
  (dual-track refutation & sensitivity battery, Sävje exposure split + 4-topology
  interference stress, studentized FRT / biclique non-sharp null guard, and
  overlap/ESS/Crump + HonestDiD pre-trend guard).
- 0.5 (2027-01-01): added Eight Causal Inference Blocker Sanity Checks,
  Standard 6-Step Causal Draft Skeleton, and CI-14 / CI-15.
