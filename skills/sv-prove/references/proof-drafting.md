# Proof drafting protocol and obligation ledger

## Contents

1. AlphaProof five-stage drafting pipeline
2. Strict mode and unproven markers
3. Named-class-attribution gate
4. Obligation ledger schema
5. Top-down derivation structure
6. Sources

## 1. AlphaProof five-stage drafting pipeline

Draft every nontrivial theorem or lemma through five explicit stages:

1. **Formalize.** Write the theorem with bulleted hypotheses, explicit
   domains, norms, measurability or finiteness conditions, and quantifier
   order. Never hide an assumption in surrounding prose.
2. **Retrieve.** Before expanding algebra, list every external theorem,
   concentration inequality, or Mathlib lemma required. Confirm exact
   hypotheses against the source (or LeanExplore / Loogle for Lean 4).
3. **Decompose.** Identify the single hardest logical step and attack it
   first. Factor reusable estimates or algebraic identities into standalone
   lemmas ordered acyclically.
4. **Mechanistic verify.** Check that every transition can be encoded as a
   finite chain of elementary logical or algebraic steps. For complex
   combinatorial or inequality chains, write a Lean 4 `sorry`-skeleton or a
   Python `sympy` verification script to test every intermediate claim.
5. **Iterate.** When a step fails, isolate the exact broken implication and
   redesign the decomposition. Never patch a failing step with vague verbal
   bridges.

## 2. Strict mode and unproven markers

Under strict mode (default in `sv-prove-draft`, and enforceable via
`sv_guard.py --mode tex-strict`):

- Every `\begin{theorem}`, `\begin{lemma}`, `\begin{proposition}`, and
  `\begin{corollary}` must terminate with one of:
  1. `\begin{proof} ... \end{proof}` (complete human-readable proof);
  2. `\leanproved{<decl_or_url>}` (machine-checked Lean 4 proof passing
     statement-match and axiom checks);
  3. `\unproven{<exact open obligation>}` (explicitly flagged open gap).
- Banned hand-waving phrases are prohibited outside `\unproven{}`:
  `clearly`, `trivially`, `obviously`, `it is easy to see`, `by a similar
  argument`, `similarly`, `left to the reader`, `routine verification`,
  `without loss of generality` (unless symmetry is explicitly justified in
  the same sentence), `standard argument` (without a numbered citation).

## 3. Named-class-attribution gate

Never claim that a problem, optimization program, or statistical estimator
"reduces to" a named classical class (e.g., bipartite matching, network
flow, totally unimodular LP, convex quadratic program, martingales,
U-statistics) unless the proof supplies all three items:

1. **Explicit reduction map:** Exact formula mapping variables, objective,
   and constraints (or random variables and filtrations) onto the target
   class.
2. **Verified structural check:** Direct proof that every defining property
   of the named class holds (e.g., explicit constraint matrix check for
   total unimodularity, or polytope vertex enumeration on small instances
   via code; note that checking solver output against brute force does NOT
   verify the structural reduction!).
3. **Smallest structural difference:** Explicit note of any edge case or
   parameter regime where the analogy breaks.

## 4. Obligation ledger schema

Every drafted proof package carries the header:

```markdown
Verification: Not checked
```

and ends with an **Obligation Ledger** scanned by `scripts/proof_gap_scan.py`:

| Obligation ID | Step / Claim | Status | Cited source (if CLOSED-CITED) | Source status | Notes |
|---|---|---|---|---|---|
| `OB-01` | Tail bound on martingale difference | `CLOSED-CITED` | Freedman (1975) Thm 1.6 | `checked-now` | Variance proxy verified in Lemma 2 |
| `OB-02` | Spectral norm bound on design matrix | `CLOSED-LOCAL` | n/a | `checked-now` | Proved directly in Lemma 3 |
| `OB-03` | Uniform integrability of remainder | `BLOCKED` | n/a | `unverified-source` | Open gap wrapped in `\unproven{}` |

Rules for the ledger:

- `Status` must be one of `CLOSED-LOCAL`, `CLOSED-CITED`, or `BLOCKED`.
- `Source status` must be one of:
  - `checked-now`: hypothesis-by-hypothesis check against the live source
    text or PDF during this session.
  - `local-excerpt`: checked against an archived vault transcript or excerpt.
  - `unverified-source`: recalled from memory or secondary mention without
    direct hypothesis verification. **Any `unverified-source` caps the whole
    proof package at `Conditionally verified`, never `Verified`.**

## 5. Top-down derivation structure

Follow the top-down derivation gate on every multi-step proof:

1. State the target first: "To prove $A$, it suffices to show $B$, $C$, and
   $D$ (via Lemma X)."
2. Present each subgoal with explicit assumptions and source citations.
3. Order subgoals acyclically (no forward circularity).
4. Close with an explicit recombination step assembling $B, C, D$ into $A$.

## 6. Sources

- `guide:TTB/math-proof@d074468` and `guide:TTB/prover@d074468`
  (`morankor/theorist-toolbox`, MIT)
- `guide:STS/proof-closure@018420f` (`gyf9712/stat-theory-skills`, MIT)
