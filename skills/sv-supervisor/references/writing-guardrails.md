# PreToolUse writing guardrails and Edit Checkpoint

## Contents

1. Purpose and clean licence split
2. Edit Checkpoint reminder prose
3. Configuring `sv_guard.py` in Claude Code or Codex
4. Modes (`edit-checkpoint`, `append-only`, `tex-strict`)
5. Sources

## 1. Purpose and clean licence split

`scripts/sv_guard.py` (MIT) enforces three opt-in PreToolUse guardrails
without hardcoding CC-BY-NC-SA-4.0 rule text inside Python. At runtime,
`sv_guard.py --mode edit-checkpoint` reads the reminder block delimited by
`CHECKPOINT_START` / `CHECKPOINT_END` below.

## 2. Edit Checkpoint reminder prose

<!-- CHECKPOINT_START -->
EDIT CHECKPOINT (first text-draft edit this turn):
Before modifying this manuscript or research draft, pause and verify:
1. Leave undecided research choices exactly as written in the draft; do not silently pick a side on open framing, scope, or assumption questions.
2. Do not silently resolve contradictions between two passages in the draft; preserve the conflict and flag both locations.
3. Respect the project's "I decide" boundaries (estimands, theorem statements, data exclusions, target venue).
4. List any open choices numbered at the end of your reply so the human owner decides explicitly.
Proceed with the edit on your next tool call once these four checks are honored.
<!-- CHECKPOINT_END -->

## 3. Configuring `sv_guard.py` in Claude Code or Codex

Add opt-in PreToolUse entries to a project's `.claude/settings.json` (adjust
the script path to your local clone):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/agent-sync/external/supervisor-skills-plus/skills/sv-supervisor/scripts/sv_guard.py --mode edit-checkpoint"
          },
          {
            "type": "command",
            "command": "python3 ~/agent-sync/external/supervisor-skills-plus/skills/sv-supervisor/scripts/sv_guard.py --mode append-only"
          }
        ]
      },
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/agent-sync/external/supervisor-skills-plus/skills/sv-supervisor/scripts/sv_guard.py --mode append-only"
          }
        ]
      }
    ]
  }
}
```

## 4. Modes (`edit-checkpoint`, `append-only`, `tex-strict`)

- `--mode edit-checkpoint`: Intercepts the **first** text-draft edit per
  turn (`.md`, `.tex`, `.txt`, `.rst`, `.typ`, `.qmd`, `.rmd` outside log
  files) using an atomic `O_CREAT | O_EXCL | O_NOFOLLOW` lockfile under
  `$XDG_STATE_HOME/sv-guard/checkpoint/` (or `~/.local/state/sv-guard/checkpoint/`)
  keyed by `<session_id>--<turn_id>`, with parallel-batch protection
  (max 8 refusals within 120 seconds), returning `permissionDecision: "deny"`
  with the reminder prose above.
- `--mode append-only`: Enforces `onlyAdds` byte-prefix preservation on
  `docs/decisions.md`, `docs/notebook.md`, `docs/runs.md`, and `LOG.md`,
  blocking destructive `Write` overwrites and Bash redirects (`>`, `>>`,
  `tee`, `sed -i`, `perl -i`).
- `--mode tex-strict`: Opt-in when `research.yaml` sets
  `proof.strict_mode: true` (or `--force`). Blocks `.tex` edits introducing
  `\begin{theorem|lemma|proposition|corollary}` without `\begin{proof}`,
  `\leanproved{...}`, or `\unproven{...}`, and blocks banned hand-waving
  phrases outside `\unproven{}`.

## 5. Sources

- `guide:DUCK/checkpoint@79b0716` (`HKUSTDial/Ducktor`, CC-BY-NC-SA-4.0 text / MIT hook code)
- `guide:TTB/paper_tex_guard@d074468` (`morankor/theorist-toolbox`, MIT)
