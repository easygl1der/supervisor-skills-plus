---
name: sv-write-check
description: >-
  Checks one draft against the project's own writing rules: loads the rule
  files research.yaml lists for the draft's path, runs the project's
  mechanical checks, then gives the draft to a fresh reviewer subagent that
  sees only the rules and sources. Each finding names the rule it breaks and
  its source; only fixes the user picks are applied. Use when the user wants
  a draft checked against their rules before sending it.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-write-check

One question: which sentences of this draft break a rule the user already
gave, and which rule. The rules live in the project's files, listed in
`research.yaml`; this skill keeps no copy of any rule. A problem no rule
covers is reported as a candidate rule, never enforced.

How it differs from its neighbours: `sv-write-critique` checks the draft
against the library's own research-core checklists; this skill checks it
against the project's accumulated rules. `sv-write-panel` rewrites; this
skill only finds, then fixes what the user picks.

## Step 0: the rule set

Read the `writing:` block of `research.yaml` (template in
`../research-core/assets/templates/research.yaml`):

- `rules`: files loaded for every draft (the project's writing standard).
- `by_path`: a list of `{path, rules}`; every entry whose `path` glob matches
  the draft adds its `rules`. Several entries can match.
- `checks`: shell commands that test the draft mechanically; `{file}` is
  replaced by the draft path.
- `record`: the file that says where a new rule goes (general rule, or one
  document's rule), with the source line format.

Always add `../sv-write/references/faithfulness.md` and
`../sv-write/references/humanize/core.md`; add `humanize/zh.md` for Chinese
and `../sv-write/references/ai-tone-guardrails.md` for English.

No `writing:` block: say so, offer to add one, and run with the files the
user names plus the always-set. A path no `by_path` entry matches: run with
`rules` and the always-set, and say so. A document that clearly needs its
own rules gets no new file here; report it as a gap.

List the sources the draft cites (data files, transcripts, papers, plan
sections the draft links to). The reviewer needs them for faithfulness.

## Step 1: mechanical checks

Run each `checks` command on the draft. Keep every hit with its line; hits
go into the report as `mechanical` and are not sent to the reviewer. A
command that fails to run is reported, not skipped silently.

## Step 2: the reviewer

Spawn one fresh subagent. Give it only the draft path (and line range if the
user named a part), the rule file paths, the source paths, and the brief
below. Never paste the conversation, the writer's reasoning or your own view
of the draft: an unanchored read is the reason this step exists.

> Read every rule file below in full, then the draft [path, lines]. Do not
> edit anything. List each place where the draft breaks a rule. For each
> finding give: line; the exact words from the draft (short); the rule it
> breaks, as file + section or bullet, quoting the rule's dated source when
> it has one; why this sentence breaks it; a concrete rewrite or the missing
> link; severity `must` (a rule the user or advisor stated, or a
> faithfulness error: a number, formula, or claim stronger than its source,
> a dropped qualifier, a wrong position) / `should` (de-AI or style rule) /
> `nit`. Check faithfulness against the source files listed: open them, do
> not trust the draft. Mark a finding you are unsure of `(?)`. Separately
> list: rules that contradict each other for this draft, and problems that
> no rule covers (candidate rules; say which rule file each would belong
> to). No finding on taste that no rule backs, except in that separate list.
> Answer in the draft's language. Rule files: […]. Sources: […].

A long draft (over about 600 lines, or several files): split by file or
top-level section, one reviewer per part in parallel with the same brief,
then merge and drop duplicates.

## Step 3: report

One table per severity: line, the draft's words, the rule broken (with its
source), the fix. Order: mechanical, `must`, `should`, `nit`. Then the two
side lists: rule conflicts, and candidate rules. Do not edit yet unless the
user said to fix directly.

## Step 4: fix what the user picks

- The main thread applies the picked fixes; subagents do not edit shared
  files. Rewriting a whole section goes through `sv-write-polish`, then
  `sv-write-humanize-zh` (Chinese) or `sv-write-humanize-audit` (LaTeX),
  with formulas, numbers, citations, labels and theorem statements
  protected.
- Never touch text the user marked as their own (their notes, their
  evaluation, quoted comments).
- Rerun Step 1. Rerun the reviewer only on sections that changed a lot.
- Candidate rules the user accepts, and any writing requirement the user
  states during the check, go into the rule files the way `writing.record`
  says, with the date and the user's words. Rules learned across many
  checks are harvested by `sv-supervisor-harvest`.

## Hand-offs

- Research-core checklist critique: `sv-write-critique`.
- Language finishing after the fixes: `sv-write-panel`.
- Reader questions and rehearsal before sending: `sv-help` recipe
  "Review before sending".
