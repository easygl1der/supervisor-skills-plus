---
name: sv-supervisor-help
description: >-
  Answers which supervisor skill fits a request and does not start the work.
  Names one skill, gives at most one example prompt, and points at the
  SKILL.md that owns the procedure instead of restating it. A request to do
  the research loads supervisor mode. Use when the user does not know which
  skill to run or asks for a map of the skills.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-supervisor-help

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
- Give at most one example prompt.
- Link the SKILL.md that owns the procedure.
- Do not restate that procedure.
- Keep the answer short.

When they want the research done, the default is `sv-supervisor-mode`, not
a hand-written sequence of leaf skills.

## Not a help question

If the message asks to do the research (connect papers, write the note,
carry out a step), load `../sv-supervisor-mode/SKILL.md` and do the work.
Say once that supervisor mode is on. Do not answer with a skill list.
