# Cross-group skill map

Situations that cross groups, and the close calls between them. This file
does not say how to run a skill. A choice inside one group is made from
that group's SKILL.md, not from here. If this map and that SKILL.md
disagree, trust the SKILL.md.

## Default

When the user brings a task, `sv-help` shows a plan table from
`recipes.md`, next to this file, and waits for the user to confirm.
`sv-supervisor-mode` runs the confirmed rows. A which-skill question gets
names only.

## Brief, help, and mode

| Situation | Name |
|---|---|
| where are we, what next, start of a session, a reading or learning request that only needs a route | `sv-supervisor-brief` |
| which skill, a map of the skills, unsure which skill fits | `sv-help` |
| do the research, connect the papers to the project, write that association, carry out the step | `sv-supervisor-mode` |

`sv-supervisor-init`, `sv-supervisor-records`, and `sv-supervisor-harvest`
stay on the routing table in `sv-supervisor`. Recommend init only when the
user asked to init a project. A missing `research.yaml` is not a task.
Some projects already record status in `TASKS.md` and `LOG.md`.

## Quickread, study, and bridge

| Situation | Name |
|---|---|
| one paper, a five-minute gist, triage, a card | `sv-quickread` |
| understand a concept, a paper in depth, or a textbook chapter | `sv-study` |
| can I use this in the project, what transfers | `sv-study-bridge` |
| associate this research with the papers and write it | `sv-supervisor-mode` |

Card versus style is the `sv-quickread` table. Paper, chapter, a single
concept, a drill, or a study picture is the `sv-study` table. A figure
that belongs in the paper is `sv-figure`, not the study picture row.

## Write, review, and feedback

| Situation | Name |
|---|---|
| new prose the user asked to write | `sv-write-section` |
| polish an existing note, or check that a claim is too strong | `sv-write-polish` |
| word-by-word primary-source audit of author-written prose without modifying the original | `sv-write-source-audit` |
| read-only audit, bounded re-check, or multi-persona blind panel before sharing a draft or framework | `sv-review` |
| comments, meeting advice, or a rebuttal to track and answer | `sv-feedback` |

Skeleton, introduction, translation, critique with no edits, de-AI, and
venue style are rows of `sv-write`, not of `sv-review` or `sv-feedback`.
Once versus loop is the `sv-review` table. Revise, guidance, and rebuttal
are the `sv-feedback` table. A style card on a quick read of one paper is
the style row of `sv-quickread`. A venue, field, or author profile is the
style-mine row of `sv-write`.

## Other situations

Open the group SKILL.md for the row. Do not rebuild its table here.

| Situation | Open |
|---|---|
| survey a topic, or map cards already read | `sv-litreview` |
| brainstorm directions, judge whether a new idea is worth pursuing, or run a kill-argument check | `sv-idea` |
| design theorems, draft proofs, run adversarial or cloud Lean 4 proof audits, repair gaps, sharpen assumptions, or polish proof readability | `sv-prove` |
| thesis proposal, grant, or research statement | `sv-proposal` |
| benchmark feasibility, freeze inputs, pre-register, log runs or exploration tree, debug anomalies, trace numbers or T/E/TL bounds, package a replication artifact | `sv-experiment` |
| design, draw, plot, or rebuild a figure | `sv-figure` |
| weekly report or paper talk | `sv-slides` |
| STATUS, TODO, ADRs, micro-decisions ledger, sources of truth, PreToolUse guardrails, meeting log | `sv-supervisor` (records row) |
| lessons into research-core after a milestone | `sv-supervisor` (harvest row) |
| distill a project-local PI/advisor research-twin critic | `sv-supervisor` (twin row) |

`sv-supervisor-mode` is the skill that limits `sv-idea` to judging a new
idea and `sv-experiment` to printed numbers that must be traceable. Do not
restate that playbook here.
