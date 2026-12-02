---
name: sv-write-humanize-zh
description: >-
  Removes machine-written texture from Chinese academic prose: papers,
  thesis chapters, research-plan notes, and grant sections. Loads the
  shared de-AI contract and the Chinese rules for syntax, claim boundaries,
  and a mined style. Use when a Chinese manuscript reads as translated or
  template-like and the user wants that prose edited without changing claims.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-write-humanize-zh

Chinese academic de-AI. Load `core.md` and follow its Step 0, then load
`zh.md`. Where the English core is silent, or would flatten a proved
claim, `zh.md` wins. Modes and the whole-paper order are the table in
`sv-write-humanize-paper`. Run them under `zh.md` when the text is Chinese.

See: ../sv-write/references/humanize/core.md
See: ../sv-write/references/humanize/zh.md
See: ../sv-write/references/humanize/editing-contract.md
See: ../sv-write/references/ai-tone-guardrails.md

A mined style profile, when the deliverable is a paper, plan, proposal,
or letter and a profile exists, binds rhythm and term choice during this
edit. It still obeys the style hard rules. Do not run
`sv-write-style-apply` as a second pass.

See: ../sv-write-style-mine/references/hard-rules.md

## Hand-offs

- The three-reviewer merge: `sv-write-panel`.
- Report-only gate: `sv-write-humanize-audit`.
- English prose: `sv-write-humanize-paper`.
- Grammar only: `sv-write-polish`.
- Claims beyond the evidence: `sv-write-section`.
