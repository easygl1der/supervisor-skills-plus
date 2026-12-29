# Post-approval proof readability pass (6 layers)

## Contents

1. Prime invariant and abort protocol
2. Six exposition layers
3. Banned hand-waving replacement table
4. Contested edits (propose only, never auto-apply)
5. Seven-point mechanical lint
6. Sources

## 1. Prime invariant and abort protocol

**Prime invariant:** Never alter the mathematics. Hypotheses, domains,
quantifiers, constants, inequalities, and logical dependencies are frozen
after `sv-prove-audit` or Lean 4 verification.

**Abort rule:** If polishing exposes a missing justification, hidden
division-by-zero case, unstated measurability condition, or broken index
range, **stop editing that proof immediately**. Record the exact file,
line, and gap, and route back to `sv-prove-audit` or `sv-prove-draft`.
Never silently patch a mathematical gap during a readability pass.

## 2. Six exposition layers

Execute in order across four focused passes:

1. **Layer 1 (Architecture):** Open every multi-step proof with a 1-2
   sentence top-down roadmap naming the decomposition and recombination
   ("We decompose the error into bias $B_n$ and variance $V_n$, bound each
   via Lemmas 1 and 2, and combine them at the end").
2. **Layer 2 (Signposting):** Mark every major transition explicitly
   ("Step 1: Bounding the cross-term", "Next, we invoke Assumption A2").
   Never let a reader guess why a calculation started.
3. **Layer 3 (Line-level justification):** Attach the exact equation number,
   assumption label, or cited lemma to every nontrivial step in a display
   chain (e.g., `\stackrel{\text{(A2)}}{\le}` or "where the second
   inequality applies Cauchy-Schwarz").
4. **Layer 4 (Notation hygiene):** Verify every symbol is introduced before
   use, carries one meaning, and passes the 7-line Notation Gate (no
   one-use macros that obscure short inline expressions; no symbol
   collisions across sections).
5. **Layer 5 (Intuition):** Place one concise sentence of geometric,
   probabilistic, or statistical intuition before dense algebraic blocks so
   the reader understands what cancels and why.
6. **Layer 6 (Sentence and formula grammar):**
   - Treat displayed formulas as grammatical clauses with exact punctuation
     (commas, periods, "where").
   - Run the **"blah" read-aloud test**: replace every displayed formula
     with the word "blah"; the surrounding prose must still read as a
     grammatical English sentence.
   - Avoid starting sentences with raw mathematical symbols ("Let $X$ be..."
     instead of "$X$ is...").

## 3. Banned hand-waving replacement table

Replace vague transitions only when the underlying justification is already
present and verified in the proof:

| Banned phrase | Required replacement |
|---|---|
| `clearly` / `obviously` | Cite exact equation, identity, or assumption: "by (3.2) and Assumption A1" |
| `trivially` / `easily` | Name the elementary step: "expanding the square and cancelling cross-terms" |
| `by a similar argument` / `similarly` | State the exact substitution: "applying Lemma 2 with $Y_i(0)$ in place of $Y_i(1)$" |
| `standard` / `well-known` | Cite the exact theorem and number: "by Hoeffding's inequality (Vershynin 2018, Thm 2.2.6)" |
| `without loss of generality` | State the symmetry explicitly: "since the distribution is invariant under sign flips, we assume $\mu \ge 0$" |

## 4. Contested edits (propose only, never auto-apply)

List these structural suggestions in a separate **Proposed Structural Edits**
section for the author to accept or decline; never apply them unilaterally:

- Converting a proof by contradiction into a direct proof (or vice versa).
- Splitting or merging intermediate lemmas (re-chunking).
- Bundling or splitting numbered assumptions.
- Reordering the chain of inequalities or moving algebra between main text
  and appendix.

## 5. Seven-point mechanical lint

Before finishing, verify all seven items:

1. Every `\label` referenced with `\cref` / `\eqref`; no unreferenced
   equation numbers.
2. Zero unresolved `\unproven{}` markers in a submission-ready proof.
3. Zero banned hand-waving phrases remaining outside justified citations.
4. Every displayed equation punctuated cleanly and passes the "blah" test.
5. No sentence opens with a raw math symbol.
6. Every symbol in each proof defined in the theorem or earlier in the proof.
7. Theorem statements byte-identical to the verified pre-polish baseline.

## 6. Sources

- `guide:TTB/proof-readability@d074468` (`morankor/theorist-toolbox`, MIT)
