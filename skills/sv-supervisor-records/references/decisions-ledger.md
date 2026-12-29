# Micro-decisions ledger and principle notebook

## Contents

1. Micro-decisions vs. ADRs
2. Ownership tags (`you decided`, `AI decided`, `you decided, AI proposed`)
3. Principle notebook (`docs/notebook.md`)
4. Owner boundary list (`docs/config.md`)
5. Append-only discipline
6. Sources

## 1. Micro-decisions vs. ADRs

Use `docs/adr/NNNN-*.md` for heavy architectural forks (source of truth,
major research pivots, gold-set freezes). Use `docs/decisions.md`
(template: `research-core/assets/templates/decisions-ledger.md`) for
everyday micro-decisions (seed counts, baseline swaps, claim hedging,
small scope trims):

```markdown
- 2026-12-29 | Decision: Use 2000 Monte Carlo replications per DGP cell, rejected 500 (you decided, AI proposed)
```

## 2. Ownership tags (`you decided`, `AI decided`, `you decided, AI proposed`)

Every line in `docs/decisions.md` ends with an explicit ownership tag:

- `(you decided)`: the human owner originated or explicitly chose the option.
- `(you decided, AI proposed)`: an agent proposed options and the human owner
  explicitly ratified the chosen option.
- `(AI decided)`: an agent made a reversible tactical default without asking
  (allowed ONLY for low-stakes mechanics outside the `"I decide"` list).

Hard rule: **silence is never confirmation**. Never upgrade `(AI decided)`
to `(you decided)` unless the human explicitly confirms it.

## 3. Principle notebook (`docs/notebook.md`)

Optionally keep a concise, append-only `docs/notebook.md` capturing
project-specific lessons learned mid-project:

```markdown
- 12-29 Audit | Verify exposure positivity before variance asymptotics (Ding 2024) | This time: sparse degree-1 nodes had pi(d)=0 under cluster assignment
```

Rules:
- Deduplicate against existing lines; append at most 1 new line per turn.
- Before starting substantive work, retrieve at most 3 relevant lines from
  `docs/notebook.md` so prior mistakes are not repeated.

## 4. Owner boundary list (`docs/config.md`)

A project may define an `"I decide"` section in `docs/config.md` listing
judgment categories the agent must NEVER decide silently (e.g., estimand
definitions, dropping assumptions, changing target journals, weakening
theorems, altering data exclusions). When a task touches any `"I decide"`
item, stop and ask first.

## 5. Append-only discipline

`docs/decisions.md`, `docs/notebook.md`, `docs/runs.md`, and `LOG.md` are
strictly append-only. Never overwrite them with whole-file `Write` or shell
redirection (`>`, `>>`, `tee`, `sed -i`). Optional mechanical enforcement
is provided by `../sv-supervisor/scripts/sv_guard.py --mode append-only`.

## 6. Sources

- `guide:DUCK/core@79b0716` (`HKUSTDial/Ducktor`, CC-BY-NC-SA-4.0)
