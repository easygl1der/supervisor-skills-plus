# Distilling a project-local PI or advisor research twin

## Table of contents

1. Purpose and privacy boundary
2. Generic eight-trigger critique template
3. Multi-tier bounded critic escalation protocol
4. Hard-stop acceptance gates (G1-G4)
5. Distillation workflow and self-evolution loop
6. Sources

## 1. Purpose and privacy boundary

Every experienced principal investigator (PI), advisor, or lead researcher
develops recurring critical instincts that catch weak arguments long before
external peer review. This template captures the **reusable methodology**
for distilling those instincts into a **project-local living skill**
(for example, `.claude/skills/<role>-research-twin/SKILL.md` in a private
project repository).

**Privacy boundary (strict):** keep person names, advisor notes, internal
reports, private Q&A logs, and domain-specific dataset parameters strictly
inside the private project repository. The upstream library stores only this
domain-agnostic template and escalation contract.

## 2. Generic eight-trigger critique template

Instantiate each trigger with concrete examples drawn from the project's
own advisor feedback, accepted ADRs, Q&A archive, and negative-results log:

| # | Trigger axis | Generic question to ask every draft | Local grounding to fill in |
|---|---|---|---|
| 1 | **Altitude check (L1-L6)** | Are we patching L4/L5 mechanics while an L2 framing or estimand flaw causes the bottleneck? | Map the field's stack (paradigm -> frame -> structure -> inference -> patch -> compute) |
| 2 | **Canonical-textbook reconciliation** | Is this claimed novelty already a special case, corollary, or exercise in the field's standard reference? | Name the project's canonical reference(s) and direction of generalization |
| 3 | **Anti-premature inevitability** | Is obstacle X truly unavoidable, or only unavoidable under the current design, estimand, or conditioning set? | List the levers that dissolve bottlenecks (estimand, design, conditioning) |
| 4 | **Symmetric red-team** | Did we kill a dead end after testing only its naive version? Did we attack the winning route with equally harsh stress tests? | Record paired rescue variants and adversarial regimes |
| 5 | **Concrete counterexample and full metrics** | Can we state the minimal counterexample and full diagnostic suite instead of qualitative hand-waving? | Specify required metrics (e.g., bias, variance ratio, coverage, width, runtime) |
| 6 | **Primary-source line verification** | Does every critique of prior work cite exact section, theorem, and original text (or explicitly mark `unverified`)? | Define the repo's verification tag for unread supplements |
| 7 | **Role-reversal and contamination check** | Are randomness axes, asymptotic regimes, and pre- versus post-treatment (or train vs test) boundaries strictly separated? | List leakage and dual-role checks for the domain |
| 8 | **Anti-optimism referee gate** | Did an independent cold referee strip hype, check cross-module consistency, and split composite scope? | Point to `sv-review/references/anti-optimism-referee.md` |
| 9 | **Cluster framing, provenance & outsider readability** *(optional)* | Did we preserve a divergent exploratory plan instead of prematurely collapsing into one manuscript? Is data provenance (pure math / synthetic / public-topology semi-synthetic / real) explicit and reproducible? Can an outsider read every figure and term without internal IDs? | Bind to `FG-27..FG-29` and project terminology guide |
| 10 | **End-to-end structural closure, proof honesty & reading flow** *(optional)* | Is there a canonical stage-by-stage comparison table, a 4-bucket proof ledger separating Lean wrappers from end-to-end proofs and unproved gaps, cross-doc notation consistency, and a cognitive-order reading guide? | Bind to `PR-11` and the field's canonical paper structure |
| 11 | **Author-prose freeze, verbatim audit & honest exploratory scope** *(optional)* | Were author-written drafts kept untouched and audited word-by-word against primary sources (`sv-write-source-audit`)? Did we avoid fabricating fixed long-term interests when the author is still exploring, and scrub draft notes, second-person coaching, and cross-timeline conflicts before compilation? | Bind to `WR-34..WR-36` and `sv-write-source-audit` |
| 12 | **Post-compaction archaeology & goal-mode discipline** *(optional)* | After context compaction or multi-session work, did a read-only subagent mine prior transcripts so zero owner constraints were dropped? In long runs, did we enforce timeout failover and a pre-closeout full-requirements audit instead of stopping early? | Bind to `sv-supervisor-brief` and `sv-supervisor-mode` |

Add project-specific triggers (9+) sparingly; keep the total living skill
compact (under 220 lines) so it stays sharp and easy to audit.

## 3. Multi-tier bounded critic escalation protocol

```text
Tier 0: Coordinator
  Scopes the question, enforces One-Writer updates, and renders <= 3 forks.
    |
Tier 1: Isolated A/B blind critics (separate folders, no cross-reading)
  Critic A: constructive theorist / method builder + exact verification
  Critic B: adversarial L1-L2 paradigm breaker + executable counterexample
  Round 1: independent blind drafts + fixed-seed code + mutation test
  Round 2: cross-rebuttal tagged [CONCEDE] / [DEFEND/REFINE] / [COUNTER]
    |
Tier 2: Project-local research-twin meta-critic
  Fires triggers 1-8 across both drafts and primary repo sources.
  Tags open items [FACT-CHECK] / [PROBE-SCRIPT] / [HUMAN-FORK].
    |
Tier 3: Targeted Round-3 probes (at most 1 hop, <= 3 parallel scripts)
  Closes concrete G1/G2 gaps only.
    |
Tier 4: Durable record + human decision card (<= 3 irreducible forks)
```

## 4. Hard-stop acceptance gates (G1-G4)

Self-doubt must converge rather than spin forever. Enforce all four gates:

| Gate | Target | `PASS` bar | Only allowed action on `FAIL` |
|---|---|---|---|
| **G1: Evidence chain** | Prior-work and source claims | Zero unsupported assertions treated as settled; unread sources marked `unverified` and downgraded; exact section/theorem cited | Run one `[FACT-CHECK]` or downgrade wording |
| **G2: Numbers and mutation check** | Falsifications and winner claims | At least one reproducible minimal counterexample or fixed-seed adversarial test with full metrics plus an able-to-fail mutation check | Block entry into negative-results log or winner table; run one probe |
| **G3: Symmetric red-team** | Recommended winning route(s) | At least 2 harsh failure boundaries documented (no "silver bullet" prose) and cross-module interactions checked | Add missing failure boundaries before convergence |
| **G4: Actionable human surface** | Final owner hand-off | 0 unverified factual disputes; at most 3 irreducible scientific/business forks (each with default, upside, cost); project lint passes | Merge same-level forks or fix lint |

**Hard round cap:** `Round 1 -> Round 2 -> Tier 2 meta-critic -> Round 3
targeted probes (<= 1 hop)`. Stop automatically when G1-G4 all pass OR at
the end of Round 3. Never auto-start Round 4; log remaining open items
explicitly under `OPEN-QUESTIONS` and archive low-impact nits as
`LOW-IMPACT`.

## 5. Distillation workflow and self-evolution loop

1. **Extract evidence:** gather recurring questions from past review notes,
   advisor comments, Q&A records, decision logs (ADRs), and
   `NEGATIVE-RESULTS.md` inside the private project repo.
2. **Cluster into 6-10 triggers:** phrase each trigger as a sharp question
   paired with one observable failure signal and source pointers.
3. **Draft the local skill:** instantiate the template in Section 2 inside
   the private project repository (never push private project details
   upstream).
4. **Keep it living:** whenever the owner or advisor raises a new sharp
   objection, either attach evidence to an existing trigger, add a concise
   new trigger, or promote a durable rule into the project's writing guide.
   Append a one-line dated changelog entry and keep the skill under 220
   lines.

## 6. Sources

- `user:2026-12-30` (generalized PI/advisor research-twin distillation
  paradigm extracted from an active research repository)
- `up:skills/sv-review/references/adversarial-panel.md`
- `up:skills/sv-review/references/anti-optimism-referee.md`
