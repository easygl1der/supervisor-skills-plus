---
name: sv-help
description: >-
  Answers which sv skill fits a request and does not start the work. Names
  the skill, the ordered recipe when one exists, and at most one example
  prompt, and points at the SKILL.md that owns the procedure. Use when the
  user types sv help, asks which sv skill to use, or wants a map of the sv
  skills.
license: CC-BY-NC-SA-4.0
---

# sv-help

Controller for a which-skill question. A help question does not start the
work.

## Before you answer

Read `references/skill-map.md` and the target skill's SKILL.md before
quoting either. Trust the target SKILL.md when it disagrees with the map.
Within one group, point at that group's SKILL.md. Do not paste its routing
table.

See: references/skill-map.md

## Answer

- Lead with the skill name.
- When the map has a recipe for this situation, give that recipe as ordered
  skill names, one line each. Do not paste how those skills run.
- Give at most one example prompt.
- Link the SKILL.md that owns the procedure.
- Keep the answer short.

When they want the research done, name `sv-supervisor-mode` and stop.
The recipe shows which skills that mode will load. Do not start them.

## Not a help question

If the message asks to do the research (connect papers, write the note,
carry out a step), load `../sv-supervisor-mode/SKILL.md` and do the work.
Say once that supervisor mode is on. Do not answer with a skill list.
