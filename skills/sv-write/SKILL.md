---
name: sv-write
description: >-
  Entry point for research writing: paper skeletons, section drafting,
  polish, translation, critique, read-only primary-source audits of author
  prose, English or Chinese de-AI editing, parallel review panels, and venue
  style mining. Routes to one sv-write sub-command and says which. Use when
  drafting, revising, fact-checking, polishing, or styling text.
license: CC-BY-NC-SA-4.0
---

# sv-write

## Overview

This is the router of the writing group (ADR 0021). It does no writing
itself: it picks one sub-command, says so in one line ("Routing to
`sv-write-panel`: three reviewers, then one draft."), loads that
sub-command's SKILL.md and follows it. The user can also call any
sub-command directly with `/sv-write-<name>`; sub-commands are not
auto-selected.

Prose to write, or language to finish, routes to `sv-write-panel`. That
panel loads the drafter and the reviewers. Route to one other row only
when the user named that sub-command, or asked for that one job alone:
a skeleton, a critique with no rewrite, a check against the project's
rules, an audit, a style mine, or a
style apply. If two of those rows fit equally, ask one question that
names them.

## Routing table

| The user says | Sub-command |
|---|---|
| finish the language, write or revise the prose, de-AI and review together | `sv-write-panel` |
| Chinese academic de-AI only | `sv-write-humanize-zh` |
| paper skeleton, logic chain, thinking template, plan a benchmark paper | `sv-write-skeleton` |
| write or restructure the Introduction, outline the Intro | `sv-write-intro` |
| write a section, turn results or notes into text, abstract, full draft | `sv-write-section` |
| polish, fix the wording, smooth this, is this claim too strong | `sv-write-polish` |
| translate my Chinese draft, rewrite Chinese-English | `sv-write-translate` |
| what is wrong with this draft, critique, do not edit | `sv-write-critique` |
| check the draft against my own rules, the advisor's rules, the project's writing standard | `sv-write-check` |
| check every word and formula of my handwritten prose against primary sources without editing | `sv-write-source-audit` |
| remove AI tone from a paper or thesis chapter | `sv-write-humanize-paper` |
| remove AI tone from a weekly report, progress or technical report | `sv-write-humanize-report` |
| remove AI tone from slides or a Beamer deck | `sv-write-humanize-slides` |
| remove AI tone from a proposal, rebuttal letter or email | `sv-write-humanize-letter` |
| de-AI audit only, gate check, report without edits | `sv-write-humanize-audit` |
| dissect an exemplar, build a venue, field or author profile, find a journal's new papers, borrow methods | `sv-write-style-mine` |
| revise my paper for a venue, does this fit the venue (sv-review-loop round 2) | `sv-write-style-apply` |

## Shared references

These files live once, in this folder, and the sub-commands point here:

- `evidence-discipline.md`, `prose-delivery.md`, `verification-ladder.md`,
  `citation-style.md`, `empirical-study-skeleton.md` (drafting).
- `faithfulness.md`, `primary-source-audit.md`, `section-conventions.md`,
  `academic-phrasebank.md`, `ai-tone-guardrails.md` (editing and auditing existing prose).
- `humanize/`: the de-AI core (`core.md`), its diagnosis, editing contract,
  pattern catalog, the Chinese rules (`zh.md`), and the avoid-ai-writing
  licence.
- `writing-panel.md`: three reviewers, then one merged draft.

See: references/faithfulness.md
See: references/primary-source-audit.md
See: references/humanize/core.md
See: references/writing-panel.md

## Hand-offs outside this group

- Multi-round checks after any writing step: `sv-review-loop`.
- Reviewer-style audit of a finished manuscript: `sv-review-once`.
- Comments from co-authors, advisors or reviewers: `sv-feedback-revise`.
- Whether the idea holds at all: `sv-idea`.
- Figures: `sv-figure-design`.
- Rule changes learned from writing work: `sv-supervisor-harvest`.
