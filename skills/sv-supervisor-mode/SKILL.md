---
name: sv-supervisor-mode
description: >-
  Carries out one research step by loading the leaf skills that already own
  each part, without copying their procedures. Locates the research object,
  reads the paper through its atlas and transcript, separates proof from
  derivation and conjecture, and writes the association through the writing
  skills and the project standard, or runs a plan confirmed in sv-help.
  Use when the user asks to connect papers to the project, write
  that association, or fuse the skills and do the work.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-supervisor-mode

Fuses the existing supervisor skills into how to carry out one research
step. Load each leaf skill when the step reaches it. Do not copy its
procedure, and do not invent a method the sources do not contain.

Which-skill questions belong to `sv-help`. If the user only
asked which skill, stop and load `../sv-help/SKILL.md`.

## Step 0: a confirmed plan

If `sv-help` handed over a plan table the user confirmed, run its rows in
order instead of the steps below. A subagent row goes to a subagent that
writes only its own new files and reports back. Rows marked parallel
start together. At a checkpoint row, stop and discuss with the user
before the next row. Rows the user dropped stay dropped.

## Steps

With no confirmed plan, these steps are the default plan for connecting
papers to the project.

1. Locate the research object in the project's own words: the plan, the
   note, or `TASKS.md`. Do not rename it into a method the sources do not
   state.
2. Read that paper's atlas, then only the transcript or statements heading
   the atlas points to.
3. Keep three statuses separate: what the paper proves, what is derived on
   the page, and what is still a conjecture.
4. Load `sv-study-paper` when studying a section. Load `sv-study-bridge`
   for what transfers. Load `sv-idea` only when judging a new idea. Load
   `sv-experiment` only when printed numbers must be traceable. Project
   records go through `sv-supervisor-records`.
5. Write or revise the association by loading `sv-write-panel`. A request
   that names one writing skill alone loads that skill instead. Follow the
   project's writing standard. Do not restate that standard or the panel.

## Citation

When the deliverable is a reader note, Obsidian or otherwise, cite a
source by a link to a markdown heading the reader can open and preview.
A bare TeX label (`eq:`, `def:`, `ass:`) is not a citation when a heading
exists.

## Records

Do not require `research.yaml`. Use the project's own status files.
`research.yaml` is one form, not something to create unless the user
asked to init a project.

## Goal mode, failover, and closeout

- **Anti-early-stop (goal mode):** in long-running or autonomous research
  sessions, continue executing reversible verification, formalization, and
  evidence-building tasks until acceptance gates clear; do not stop early
  on a skeleton summary.
- **Timeout failover:** bound long-running parser, web, or cloud-verifier
  calls with explicit timeouts and fail over cleanly to documented backup
  channels (local -> cloud API -> anonymous tier) instead of hanging.
- **Subagent reuse vs. side-chat triage:** reuse isolated subagents within
  one research block for paired A/B critics and targeted checks; recommend
  a separate side chat only after a major branch is locked.
- **Pre-closeout check:** before declaring done, re-read the user's
  requirements line by line and verify zero unaddressed items remain.

## Stop

Stop at each checkpoint and after the last row. With no confirmed plan,
the last row is the artifact the user asked for. Do not edit a submitted plan
unless they asked. Do not open a second deliverable they did not ask for.
