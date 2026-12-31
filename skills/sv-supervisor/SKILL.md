---
name: sv-supervisor
description: >-
  Entry point for a research project: session briefs, start-up, decision
  records, zero-sum lesson harvesting and pruning, skill routing help, and
  an execution mode coordinating other skills. Routes to one sv-supervisor
  sub-command and says which. Use when starting a session, managing project
  records, or harvesting lessons.
license: CC-BY-NC-SA-4.0
---

# sv-supervisor

## Overview

Router of the project group (ADR 0021). It picks one sub-command, says so
in one line ("Routing to `sv-supervisor-brief`: read-only session brief."),
loads that sub-command's SKILL.md and follows it. Sub-commands can also be
called directly; they are not auto-selected.

## Routing table

| The user says | Sub-command |
|---|---|
| where are we, what next, start of a session, a reading or learning request that only needs a route | `sv-supervisor-brief` |
| which skill, I don't know which skill, map of the skills, plan this task, /sv-help | `sv-help` |
| do the research, connect the papers to the project, write that association, fuse the skills and carry out the step | `sv-supervisor-mode` |
| new project, this repo has no `research.yaml` | `sv-supervisor-init` |
| update STATUS or TODO, record a decision (ADR), sources of truth, sync guard, de-accrete docs, Linear mirror, log a group meeting | `sv-supervisor-records` |
| harvest lessons at a milestone, propose rules for research-core, start a new field profile | `sv-supervisor-harvest` |
| distill a PI or advisor research-twin living skill, set up G1-G4 bounded red-team escalation | `sv-supervisor-twin` |

The former `sv-supervisor` text is in `references/procedure.md`, its
brief script in `scripts/session_brief.py`. Which-skill questions and
task plans are `sv-help`, which shows a plan table and waits for the user
to confirm. `sv-supervisor-mode` runs the confirmed rows.

See: references/procedure.md

## Hand-offs outside this group

- Which skill, or a plan for a task: `sv-help`. Running the confirmed
  plan: `sv-supervisor-mode` (it loads the leaf skills).
- When a leaf skill was already named: `sv-write`, `sv-review`,
  `sv-feedback`, and the skills the brief names.
