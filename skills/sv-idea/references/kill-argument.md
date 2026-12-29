# Two-thread adversarial kill-argument protocol

## Contents

1. Purpose and applicability gate
2. Thread 1: Isolated hostile attack memo
3. Thread 2: Isolated read-only adjudicator
4. Deterministic skill-side verdict mapping
5. Optional six-axis evidence fan-out
6. Sources

## 1. Purpose and applicability gate

Standard score-based reviews soften fatal defects into hedged weakness
lists. The kill-argument protocol runs **two strictly isolated fresh
contexts** (zero prior reviews, zero fix lists, never a shared thread) to
surface the single strongest rejection case a hostile referee could write
and test whether the current text already answers it.

**Applicability (`NOT_APPLICABLE` when either holds):**
- The draft has fewer than 2 theorem-class environments AND makes no broad
  scope or methodological superiority claims; OR
- The headline claim changed within the last 2 commits (wait until the
  headline stabilizes).

## 2. Thread 1: Isolated hostile attack memo

Spawn a fresh read-only context receiving ONLY the current proposal or
manuscript (no author cover letter, no prior reviews, no rebuttal notes):

- Write a single coherent hostile rejection memo of **~200 words (hard cap
  250 words)**.
- Commit to the **1 to 2 most damaging axes** from the six theory/scope
  axes below (no laundry lists):
  1. Theorem validity (potential counterexample or broken implication).
  2. Assumption-vs-claim mismatch (central difficulty assumed away).
  3. Missing proof obligations (concentration, generic position, prefactor
     envelope, measurability).
  4. Limit-order ambiguity (joint scaling of $K, n, d, p, \varepsilon$).
  5. Claim-vs-evidence gap (simulations or data do not test headline claim).
  6. Scope overclaim (title, abstract, or conclusion exceeds proved scope).
- Cite exact `file:line`, theorem labels, or equation numbers.

## 3. Thread 2: Isolated read-only adjudicator

Spawn a second fresh read-only context receiving ONLY the current
manuscript plus the verbatim Thread 1 attack memo:

1. Decompose the attack into **3 to 7 atomic rejection points**
   (`P_1 .. P_N`).
2. Grade each point with two fields (avoid the optimism-biased word "fixed"):
   - **Resolution status:**
     - `answered_by_current_text`: manuscript explicitly resolves the point
       with cited line/equation.
     - `partially_answered`: manuscript addresses part of it, leaves a gap,
       or takes an intentional author stance (e.g., deliberate scope choice).
       **Intentional author positions MUST be graded `partially_answered`
       with a sustainability judgment, never auto-acquitted as
       `answered_by_current_text`.**
     - `still_unresolved`: manuscript does not resolve the point.
   - **Severity:** `critical`, `major`, or `minor`.
3. Do NOT ask the adjudicator to emit the top-level verdict; compute it
   deterministically from the table below.

## 4. Deterministic skill-side verdict mapping

| Condition on atomic points `P_1 .. P_N` | Verdict | Action |
|---|---|---|
| `>= 1` point is `still_unresolved` at `critical` | `FAIL` (`unresolved_critical`) | Block submission or pivot; fix or escalate to human owner |
| `>= 1` point is `still_unresolved` at `major` or `minor`; OR (`still_unresolved == 0` AND `>= 1` `partially_answered` at `critical` or `major`) | `WARN` | Surface exact points to human owner to strengthen text or defend scope |
| `still_unresolved == 0` AND all `partially_answered` (if any) are `minor` | `PASS` | Record attack and adjudication in `docs/log/` |
| Applicability gate not met | `NOT_APPLICABLE` | Skip kill-argument |

## 5. Optional six-axis evidence fan-out

For high-stakes submissions, fan out **6 separate fresh axis probes** (~120
words each, one per axis in section 2) to gather evidence, then feed all
six probes into a **single** Thread 1 commitment call (~200 words, max 250)
that picks the 1-2 strongest axes. Rule: **fan out evidence, never fan out
the verdict.**

## 6. Sources

- `guide:ARIS/kill-argument@eba3c2b`
  (`wanshuiyin/Auto-claude-code-research-in-sleep`, MIT)
