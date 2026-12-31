# Anti-optimism domain-expert referee gate

## Table of contents

1. Purpose and trigger order
2. Four-tier cold grading rubric
3. Six mandatory referee red lines
4. Output format and restrained rewrite
5. Sources

## 1. Purpose and trigger order

Draft contribution tables, paper outlines, analogy matrices, and research
frameworks frequently suffer from **optimism bias**: they read impressively
to non-specialists while an experienced top-venue editor or advisor quickly
spots hype, incremental repackaging, mismatched modules, and composite
scope bloat ("three papers stuffed into one").

Run this cold, blind referee pass **before** sending any contribution table,
research framework, or paper outline to a human owner, advisor, or external
collaborator.

Recommended sequence:
`isolated candidate exploration (A/B/C)` -> `project research-twin critic`
(if configured) -> **anti-optimism domain-expert referee gate** -> restrained
rewrite handed to the owner.

## 2. Four-tier cold grading rubric

Assign every claimed contribution, theorem, method, or novelty row exactly
one grade. Do not average or soften grades:

1. **Tier 1: Genuine top-venue core.** Addresses a substantive new barrier,
   clearly advances beyond the closest named published work, and has a
   closed, verifiable proof or empirical strategy.
2. **Tier 2: Solid engineering lemma or supporting tool.** Useful and worth
   including, but not strong enough to headline the Introduction as a
   paradigm-level contribution.
3. **Tier 3: Overclaimed or incremental patch.** Looks ambitious in prose,
   but a specialist referee can point to existing work within seconds and
   call it a repackaged special case or minor tweak.
4. **Tier 4: Broken, mismatched, unproved, or composite bloat.** Incompatible
   assumptions across sections, estimand-to-variance or metric-to-claim
   mismatch, unproved headline promise, or content spanning 2 to 3 separate
   papers. Must be cut or split before any advisor or external review.

## 3. Six mandatory referee red lines

1. **End-to-end consistency and estimand-vs-inference assumption tension.**
   Check whether the problem definition / estimand, core theorem / engine,
   uncertainty or evaluation metric, and secondary adjustments all act on the
   **same** object under compatible assumptions. Flag both direct mismatches
   (Section 2 defines A while Section 4 only validates B) and hidden
   narrative tensions (for example, claiming "model-free" or "assumption-free"
   from point estimation while variance estimation, CLT, or fixed-grid
   quadrature silently requires linearity, bounded degree, or omits
   discretization bias).
2. **Anti-composite scope split.** One paper gets one razor-sharp primary
   theme. Flag piled-on patches and return an explicit three-bucket cut:
   - **Paper 1:** tight, self-contained, provable or testable core;
   - **Paper 2:** independent follow-up direction;
   - **Cut:** dropped or moved to an appendix note.
3. **Literature deduplication and Reviewer 2 four-strike kill list.** Write
   the **four strongest rejection arguments** a hostile top-venue referee
   would raise tomorrow. Tag each as fixable in writing, fixable only by
   changing the framework, or fatal unless split.
4. **Advisor 30-second scan simulation.** Simulate what a busy senior advisor
   or area editor notices in the first 30 seconds: cleanliness of headline,
   alignment with the field's standard notation, unverified promises, or
   missing boundary conditions.
5. **De-hyped rewrite.** Rewrite the contribution table or framework in the
   restrained voice of a senior researcher: distinguish proved versus
   conjectured versus open, name exact boundary conditions, and remove all
   sales adjectives.
6. **Four-bucket proof and formalization honesty.** Whenever formal
   verification or completed theorems are claimed, inspect formal statement
   hypotheses directly to separate true end-to-end kernel proofs from
   zero-axiom external-premise logic wrappers (`REDUCTION VERIFIED`), keep
   audited paper proofs paired with their exact regime assumptions, and list
   numerical-only discoveries or unproved gaps explicitly.

## 4. Output format, HERO scope lock, and restrained rewrite

Apply the **HERO 2-line Scope Lock**: judge strictly what is written, impose
zero forced defect quotas, and treat `waive` / "sound as written" as a valid
outcome. When cross-vendor flagship review is unavailable, label the report
`same-family / provisional`. Across rework rounds, any prior finding that
vanishes without an explicit fix or `waive` note triggers
`UNRESOLVED_DISAPPEARANCE`.

Return four concise blocks:

1. Single-paragraph **kill-argument** (`<= 200` words) stating the sharpest
   reason a hostile top-venue referee would reject the current draft (or an
   explicit statement that no fatal rejection argument holds).
2. Graded claim table: `Claim | Tier (1-4) | Closest prior work | Exact gap or mismatch | Action (keep / demote / split / cut)`.
3. End-to-end consistency findings and Paper 1 vs Paper 2 vs Cut scope split.
4. Reviewer 2 four-strike list plus advisor 30-second scan notes, followed
   by the restrained replacement table.

## 5. Sources

- `user:2026-12-30` (generalized anti-optimism top-venue referee gate)
- `up:skills/sv-review-once/references/devils-advocate-pass.md`
- `up:skills/sv-idea/references/fatal-flaws.md`
