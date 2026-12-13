# Task recipes

Plan-table templates for `sv-help`. Each recipe is a starting table: adapt
the rows to the request, keep about eight, and keep the checkpoint rows.
This file does not say how a skill runs. Its SKILL.md does.

In the "who" column, "main" is the main thread and "sub" is a subagent
that reads sources, writes only its own new files, and reports back.
"par" marks rows that run in parallel. A checkpoint row is where
`sv-supervisor-mode` stops and discusses with the user.

## Contents

1. Written report to an advisor
2. Understanding a set of papers before a deadline
3. Review before sending
4. Weekly report
5. Connect papers to the project
6. Short chains

## 1. Written report to an advisor

| # | step | skill | who | input → output | user decides |
|---|---|---|---|---|---|
| 1 | confirm what the reader asked for | none | main | the reader's request in their words → the questions the report must answer | what is in scope |
| 2 | draft background sections from existing notes; leave evaluation slots empty | `sv-write-section` | sub, par, one per section | notes and summaries → one draft file per section | nothing |
| 3 | checkpoint: drafts | none | main | drafts → gaps and wrong claims | keep, fix, or drop each draft |
| 4 | per-paper dialogue to fill each evaluation slot | `sv-study-drill` | main | one paper at a time → the user's own evaluation | the evaluation |
| 5 | where it breaks for my problem | `sv-study-bridge` | main | paper and project setting → what transfers and where it fails | which breaks matter |
| 6 | the interest question: is the direction worth it | `sv-idea-fatal-flaws` | main | the direction → flaws with severity | go on, change, or drop it |
| 7 | panel review of the full draft | `sv-write-panel` | sub, par, three reviewers | draft → one merged draft with notes | nothing yet |
| 8 | checkpoint: before final text | none | main | merged draft → list of changes | accept or reject each change |
| 9 | final language, export, then recipe 3 | `sv-write-humanize-report` or `sv-write-humanize-zh`, then the project's PDF or export tool | main | accepted draft → final text and file | when it is ready to send |

- Not done: no evaluation written for the user, no new reading beyond the
  existing notes.
- Comes back to you: rows 3 and 8.
- Blocking question: what exactly the reader asked for, if it is not in
  writing.

## 2. Understanding a set of papers before a deadline

| # | step | skill | who | input → output | user decides |
|---|---|---|---|---|---|
| 1 | set tiers and time budgets | none | main | paper list and deadline → each paper tagged must, should, or skim, with minutes | tiers and budgets |
| 2 | background reading for prerequisites and skim papers | `sv-quickread-card` | sub, par | papers → one card each | nothing |
| 3 | checkpoint: cards | none | main | cards → papers that change tier | re-tier |
| 4 | place the paper in its lineage | `sv-study-paper` | main | card or atlas → what it extends and what it answers | none |
| 5 | read only the main theorem's conditions | `sv-study-paper` | main | statement → each condition and its role | none |
| 6 | build a toy case where the result fails | `sv-study-drill` | main | one dropped condition → a small example that breaks | whether the case convinces |
| 7 | explain back | `sv-study-drill` | main | the user's own explanation → diagnosis | whether it is understood |
| 8 | record status | `sv-supervisor-records` | main | diagnosis → understood, partial, or open per paper | next paper or stop |

Rows 4 to 8 repeat for each must and should paper, inside its budget.

- Not done: no full read of proofs, no summaries written for the user.
- Comes back to you: row 3, and row 8 after each paper.
- Blocking question: the deadline and the hours available, if not given.

## 3. Review before sending

| # | step | skill | who | input → output | user decides |
|---|---|---|---|---|---|
| 1 | a fresh subagent plays the named reader and asks N questions per section | none | sub, par | draft and who the reader is → questions per section | N and the reader |
| 2 | name-swap test: swap the paper's name for another; a sentence still true after the swap is summary, not evaluation | none | sub, par | draft → sentences that pass the swap | which to rewrite |
| 3 | critique with no edits, and a check against the project's own rules | `sv-write-critique`, `sv-write-check` | sub, par | draft → ranked problems, each naming the rule it breaks | nothing yet |
| 4 | checkpoint: questions and problems | none | main | rows 1 to 3 → one list | what to fix |
| 5 | rehearse answers | none | main | questions → the user's answers and the gaps they show | which answers need text |
| 6 | apply fixes | `sv-write-polish` | main | draft and agreed fixes → revised draft | accept each change |

- Not done: no rewrite beyond the agreed fixes.
- Comes back to you: row 4, then each change in row 6.
- Blocking question: who reads it, if not named.

## 4. Weekly report

| # | step | skill | who | input → output | user decides |
|---|---|---|---|---|---|
| 1 | brief of the week | `sv-supervisor-brief` | main | status files and log → what changed and what is blocked | what to report |
| 2 | slides | `sv-slides-weekly` | main | brief and notes → deck draft | order and emphasis |
| 3 | language | `sv-write-humanize-slides` or `sv-write-humanize-report` | main | draft → final text | accept changes |
| 4 | checkpoint: before sending | none | main | final deck → nothing new | send or revise |
| 5 | after the meeting, record it | `sv-supervisor-records` | main | meeting outcome → log, decisions, TODO | what was decided |

- Not done: no new analysis for the report.
- Comes back to you: rows 1 and 4.
- Blocking question: none, usually.

## 5. Connect papers to the project

These rows are the default plan `sv-supervisor-mode` runs when no
confirmed plan was handed over.

| # | step | skill | who | input → output | user decides |
|---|---|---|---|---|---|
| 1 | locate the research object in the project's own words | none | main | plan, note, or `TASKS.md` → the object as the project names it | whether that is the object |
| 2 | read each paper through its atlas, then the heading it points to | none | sub, par, one per paper | atlas and transcript → the lines that matter | nothing |
| 3 | checkpoint: what was read | none | main | reports → proved, derived on the page, conjecture | which statuses hold |
| 4 | study the section | `sv-study-paper` | main | lines from row 2 → understanding | none |
| 5 | what transfers | `sv-study-bridge` | main | paper and project → transfer and limits | which links to keep |
| 6 | write the association | `sv-write-panel` | sub, par, three reviewers, then main merges | draft → merged draft | accept or reject each change |
| 7 | finish only when asked | `sv-write-humanize-audit` | main | merged draft → final text | when it is done |

The panel's three reviewers are `sv-write-humanize-zh` or
`sv-write-humanize-paper`, `sv-write-critique`, and `sv-study-bridge`.

- Not done: no edit to a submitted plan, no second deliverable.
- Comes back to you: rows 1, 3, and 6.
- Blocking question: which papers, if not named.

## 6. Short chains

Finish the language of an article:

1. `sv-write-translate` only when a Chinese draft must become English.
2. `sv-write-panel`.
3. `sv-write-humanize-audit`.

Understand one thing, with no manuscript edit: `sv-study-quick-explain` or
`sv-study-paper`. A one-shot explanation stays in study. Finished prose
goes to the panel.
