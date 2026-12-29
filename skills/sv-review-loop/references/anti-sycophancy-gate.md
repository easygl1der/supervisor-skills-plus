# Anti-sycophancy gate: K-round reset and Forced-Fresh Promotion

## Contents

1. K-round context reset
2. Forced-Fresh Promotion gate
3. Anti-agreeableness and 3-round escalation
4. State transitions in `sv-review-loop`
5. Sources

## 1. K-round context reset

Repeated revision rounds inside one conversational thread cause reviewer
anchoring and sycophantic approval. Enforce periodic fresh resets:

- **Default cadence (`K=2` for a 3-round check loop; max `K=3`):**
  - Round 1 runs `fresh` (read-only reviewer with zero prior thread).
  - Round 2 may run `stateful` to check whether Round 1 findings were
    resolved and whether edits introduced regressions.
  - Round 3 (and every round `k` with `k mod K == 1` after Round 1) MUST
    run as a brand-new `fresh` read-only subagent with zero prior thread
    history.

## 2. Forced-Fresh Promotion gate

Never exit a multi-round review loop clean on a `stateful` reviewer's
approval alone:

1. When the author/editor AND a `stateful` reviewer both report zero open
   findings, transition the loop to `FORCED_FRESH_PENDING` rather than
   exiting immediately.
2. Spawn one blind `fresh` reviewer with **`omit_author_thinking=True`**:
   - Pass ONLY the current manuscript, `research.yaml`, accepted ADRs, and
     the active checklists.
   - Strip all author "looks fixed" commentary, prior round logs, fix
     summaries, and previous reviewer verdicts.
3. Exit clean (`all pass`) ONLY if the blind fresh reviewer concurs. If the
   blind fresh reviewer raises new confirmed findings, feed both reviews
   back into the next bounded round (or escalate if budget is exhausted).

## 3. Anti-agreeableness and 3-round escalation

- **Anti-agreeableness rule:** A reviewer must never approve to be polite
  or to finish a round early. Every pass/fail/verdict cites exact file and
  line numbers (or equation/table labels).
- **3-round escalation cap:** If confirmed findings or author-reviewer
  disagreements remain unresolved after `max_rounds` (default 3), stop as
  `ESCALATED_BLOCKED` and write `docs/log/review-escalation-<date>.md`
  naming the disputed items, both positions, and exact locations for the
  human owner.

## 4. State transitions in `sv-review-loop`

| State | Meaning | Next action |
|---|---|---|
| `RUNNING` | Active check round `k <= max_rounds` | Execute checks 1-4 and log |
| `FORCED_FRESH_PENDING` | Stateful check passed; blind fresh confirmation pending | Run blind fresh reviewer (`omit_author_thinking=True`) |
| `CLEAN_PASS` | Blind fresh reviewer confirmed zero failing confirmed items | Close log and hand off to `sv-review-once` |
| `ESCALATED_BLOCKED` | Budget exhausted or unresolved disagreement after 3 rounds | Write `docs/log/review-escalation-<date>.md` for human owner |

## 5. Sources

- `guide:PC/ac_workflow@1fcd5e5` and `guide:PC/critic@1fcd5e5`
  (`eth-sri/proof-council`, MIT)
- `guide:TTB/paper-reviewer@d074468` (`morankor/theorist-toolbox`, MIT)
