# Novelty verdict limits and prior-work calibration

## Contents

1. Six novelty verdict limits (preventing false-positive kills)
2. Combination and finding novelty
3. Anti-hallucination and degraded verification rule
4. Verified prior-work table schema
5. Sources

## 1. Six novelty verdict limits (preventing false-positive kills)

Naive novelty checks kill viable ideas merely because a neighborhood is
active. Enforce all six limits before issuing an F1 / `ABANDON` verdict:

1. **Proximity is information, not a verdict.** Finding closely related
   papers maps the neighborhood; it never automatically kills the idea.
2. **`ABANDON` has exactly one qualification:** a specific **named
   published paper** (verified author, title, year, venue/ID) already
   contains this result. No named paper means no `ABANDON` and no CRITICAL
   F1.
3. **Crowded-but-deltaed is `PROCEED`.** State the exact delta in one
   reviewer-verifiable sentence (differing object, mechanism, assumption
   regime, or estimand). Issuing `CAUTION` requires naming the specific
   reason the delta is thin; otherwise default to `PROCEED`.
4. **Concurrent or competing work is a race, not a veto.** Report recent
   preprints honestly and let the human owner decide whether to race,
   differentiate, or pivot.
5. **Direct attack on a central problem is legitimate novelty** whenever
   prior attempts failed to solve it cleanly, rigorously, or under
   realistic assumptions.
6. **Early-gate tie-breaker:** Wrongly passed ideas die cheaply in pilots,
   feasibility probes, or proof audits; wrongly killed ideas vanish forever.
   When genuinely torn between two verdicts at the early gate, choose the
   more permissive verdict and attach a concrete falsifying check.

## 2. Combination and finding novelty

- **Combination novelty:** Known parts arranged to reveal a previously
  unknown phenomenon, bound, or identification result ARE novel; never
  dismiss an idea purely because its building blocks exist individually.
- **Finding novelty:** If the method is standard or incremental but the
  empirical or theoretical **finding** would revise field consensus, state
  explicitly that novelty sits in the finding rather than the method.

## 3. Anti-hallucination and degraded verification rule

- Verify every cited prior work via primary Academic MCPs (`openalex`,
  `semantic-scholar`, `arxiv`) or live web/API lookup before citing it as
  evidence against an idea.
- Never fabricate arXiv IDs, DOIs, author lists, or publication years.
- When automated retrieval is degraded or unavailable, tag unverified items
  explicitly as `[UNVERIFIED]` (never promote to `VERIFIED`, and never use
  an `[UNVERIFIED]` memory hit to trigger `ABANDON` or CRITICAL F1).

## 4. Verified prior-work table schema

| Prior work (Author, Year, ID/DOI) | Verified? | Overlap with candidate | Exact differing axis (1 sentence) | Verdict impact |
|---|---|---|---|---|
| Smith et al. (2025), arXiv:2501.xxxxx | `VERIFIED` | Same estimand under i.i.d. | Ours covers graph-cluster interference with finite-population bounds | `PROCEED` (clear delta) |

## 5. Sources

- `guide:ARIS/novelty-check@d58faf0`
  (`wanshuiyin/Auto-claude-code-research-in-sleep`, MIT)
