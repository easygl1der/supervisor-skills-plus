---
name: sv-supervisor-harvest
description: >-
  Turns a project's feedback tables, guidance records, decision records,
  review-loop logs, STATUS and git history, plus expert notes, into sourced
  and deduplicated rule candidates for research-core, classifies where each
  belongs, and proposes the change on a learn branch for the owner to
  approve. Also starts a new field profile. Use when a milestone is reached,
  after a submission, or when a new field needs a profile.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-supervisor-harvest

Formerly `lessons-harvest`. Supports three modes:
- **Full harvest (default):** Milestone harvest from project records into
  `research-core` on a `learn/<source>` branch (`references/procedure.md`
  and `references/harvest-procedure.md`).
- **`--quick`:** In-session lightweight capture. Classify new lessons as
  `explicit` (user-confirmed -> route along `Code > Hooks > Thin Rules >
  Skills > Data Packs`) or `tentative` (single-occurrence -> append one row
  to project `knowledge/learn-inbox.md`, never directly to constitution or
  skills; promote only after recurrence `>= 2`). Enforce
  `capture-antipatterns` (never store one-off bug fixes, duplicates of code
  checks, or unverified hypotheses as rules).
- **`--prune`:** Zero-sum hygiene pass. Audit unused auto skills, remove
  duplicate rules across layers, retire prose now enforced by scripts, and
  enforce constitution/startup context budgets before adding any new text.

Candidate finder, from the repository root:
`python skills/sv-supervisor-harvest/scripts/find_rule_candidates.py <project_dir>`

See: references/procedure.md
See: references/harvest-procedure.md

## Rules that never bend

- Never merge on its own: show the diff and wait for the owner.
- Never write names or project details into the library.
- Never state a rule without a source.
- Before closing a skill upgrade, run a before/after verification check
  (linters plus a realistic routing or execution probe) and record the
  result in a concise report or changelog note.

## Hand-offs

- Venue or field profiles from exemplar papers: `sv-write-style-mine`.
