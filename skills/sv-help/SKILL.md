---
name: sv-help
description: >-
  Answers which sv skill fits a request, or turns a task into a plan table
  of steps, skills, who runs each, and what the user decides, then waits
  for the user to confirm before sv-supervisor-mode runs it. Use when the
  user types sv help, asks which sv skill to use, wants a skill map, or
  brings a research task.
license: CC-BY-NC-SA-4.0
---

# sv-help

Two modes. A which-skill or map question gets names. A task gets a plan
table the user confirms. Nothing runs until the user answers in chat.

## Before you answer

Read `references/skill-map.md` and the target skill's SKILL.md before
quoting either. Trust the target SKILL.md when it disagrees with the map.
Within one group, point at that group's SKILL.md. Do not paste its routing
table. For a task, read `references/recipes.md` and start from the closest
recipe.

See: references/skill-map.md
See: references/recipes.md

## Which-skill or map question

- Lead with the skill name.
- When a recipe fits this situation, give it as ordered skill names, one
  line each. Do not paste how those skills run.
- Give at most one example prompt.
- Link the SKILL.md that owns the procedure.
- Keep the answer short.

## A task: show the plan

A task asks for work: write the report, understand these papers, connect
the papers to the project, review the draft before it goes out.

1. Take the closest recipe and adapt its rows to the request. With no
   recipe, build the rows from the skill map.
2. Show one table with the columns
   `# | step | skill | who | input → output | user decides`.
   "who" is main thread or subagent, and says which rows run in parallel.
   Keep it to about eight rows.
3. Keep in the main thread every step where the user's own judgment is the
   output: an evaluation, a dialogue, a rehearsal. A subagent row only
   reads sources and writes its own new files.
4. Add a checkpoint row after each batch of subagent rows, and one before
   final text when there is final text.
5. Under the table, write three lines:
   - Not done: what this plan leaves out.
   - Comes back to you: the checkpoint rows.
   - Blocking question: the one question whose answer changes the table,
     or none.
6. End with: "Reply go, or edit or drop rows."

Do not load the listed skills, write files, or start subagents before the
user answers in chat.

## After the user answers

- Edits or dropped rows: show the revised table with the same last line.
- Go: load `../sv-supervisor-mode/SKILL.md` and hand it the confirmed
  table. Say once that supervisor mode is on.
- A plain which-skill follow-up stays in this skill.
