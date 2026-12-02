---
name: sv-write-panel
description: >-
  Runs one writing step as three reviewers that do not see each other, then
  merges one draft. One reviewer edits Chinese or English de-AI under a
  mined style, one critiques claims without editing, and one lists open
  research moves outside the prose. Use when the user wants research prose
  written or its language finished, not a single named sub-command.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-write-panel

Orchestrator for one prose step. It does not own the de-AI rules, the
critique rules, or the bridge rules. Load `writing-panel.md` and follow it.

See: ../sv-write/references/writing-panel.md

## What to run

1. If there is no draft and the user asked to write, load
   `sv-write-section` or `sv-write-intro` once and take that draft.
2. If the draft is Chinese and the article must be English, load
   `sv-write-translate` once before the reviewers.
3. Start the three reviewers in one step. Each sees only its own skill:
   `sv-write-humanize-zh` or `sv-write-humanize-paper`, `sv-write-critique`,
   and `sv-study-bridge`.
4. Merge as `writing-panel.md` says. One draft, plus a possibilities list
   that stays outside the prose.
5. Load `sv-write-humanize-audit` only when the user asked to finish the
   piece. Otherwise stop.

## Not this panel

A skeleton, a style mine, a critique with no rewrite, or an audit alone
stays on that sub-command. Study notes do not load a mined style profile
unless the user asked.
