#!/usr/bin/env python3
"""Opt-in PreToolUse guardrail hook for research projects (MIT License).

Clean-room Python port of core guardrail logic from:
- HKUSTDial/Ducktor (bin/duck.js @ 79b0716, MIT)
- morankor/theorist-toolbox (co-math/hooks/paper_tex_guard.py @ d074468, MIT)

All CC-BY-NC-SA-4.0 checkpoint reminder prose is loaded at runtime from
`../references/writing-guardrails.md` (never hardcoded in this MIT script).

Modes:
  --mode edit-checkpoint   Block the first text-draft edit per turn with an
                           atomic lockfile so open research choices are not
                           silently decided.
  --mode append-only       Preserve existing byte prefixes on append-only logs
                           (docs/decisions.md, docs/notebook.md, docs/runs.md,
                           LOG.md) and block shell redirects modifying them.
  --mode tex-strict        Opt-in strict TeX theorem/hand-wave check (enabled
                           when research.yaml has proof.strict_mode: true or
                           when --force is passed).

Reads Claude Code / Codex PreToolUse JSON payload from stdin. Outputs JSON
hook response on stdout and exits 0 (using permissionDecision: "deny" when
blocking).
"""
from __future__ import annotations

import argparse
import errno
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

DRAFT_EXTS = {".md", ".tex", ".txt", ".rst", ".typ", ".qmd", ".rmd"}
APPEND_ONLY_NAMES = {
    "docs/decisions.md",
    "docs/notebook.md",
    "docs/runs.md",
    "LOG.md",
}
BATCH_WINDOW_SEC = 120
BATCH_MAX_REFUSALS = 8

SHELL_WRITE_RE = re.compile(
    r"(?:>>?|\btee\b|\bsed\s+-i\b|\bperl\s+-[^\n]*i\b|\btruncate\b|\bmv\b|\bcp\b)"
)
THEOREM_ENV_RE = re.compile(
    r"\\begin\{(theorem|lemma|proposition|corollary)\}(.*?)\\end\{\1\}",
    re.DOTALL,
)
PROOF_FOLLOW_RE = re.compile(
    r"^\s*(?:%[^\n]*\n\s*)*(?:\\begin\{proof\}|\\leanproved\{|\\unproven\{)",
    re.DOTALL,
)
UNPROVEN_RE = re.compile(r"\\unproven\{(?:[^{}]|\{[^{}]*\})*\}", re.DOTALL)
BANNED_HANDWAVE_RE = re.compile(
    r"\b(?:clearly|trivially|obviously|it is easy to see|by a similar argument|"
    r"similarly|left to the reader|routine verification|standard arguments?)\b",
    re.IGNORECASE,
)


def _load_checkpoint_prose() -> str:
    ref = Path(__file__).resolve().parent.parent / "references" / "writing-guardrails.md"
    if not ref.exists():
        return "Edit checkpoint: confirm open research choices before editing."
    text = ref.read_text(encoding="utf-8")
    m = re.search(
        r"<!--\s*CHECKPOINT_START\s*-->(.*?)<!--\s*CHECKPOINT_END\s*-->",
        text,
        re.DOTALL,
    )
    if m:
        return m.group(1).strip()
    return "Edit checkpoint: confirm open research choices before editing."


def _deny(reason: str) -> dict[str, Any]:
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }


def _norm_rel(file_path: str, cwd: str) -> str:
    try:
        p = Path(file_path)
        base = Path(cwd) if cwd else Path.cwd()
        if p.is_absolute():
            return p.resolve().relative_to(base.resolve()).as_posix()
        return p.as_posix().lstrip("./")
    except Exception:
        return Path(file_path).as_posix().lstrip("./")


def _is_append_only_path(rel_path: str) -> bool:
    norm = rel_path.lstrip("./")
    return norm in APPEND_ONLY_NAMES or any(
        norm.endswith("/" + name) for name in APPEND_ONLY_NAMES
    )


def _state_dir() -> Path:
    xdg = os.environ.get("XDG_STATE_HOME", "").strip()
    base = Path(xdg) if xdg else (Path.home() / ".local" / "state")
    d = base / "sv-guard" / "checkpoint"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _safe_key(raw: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", raw)[:120] or "default"


def handle_edit_checkpoint(payload: dict[str, Any]) -> dict[str, Any] | None:
    tool = str(payload.get("tool_name") or "")
    if tool not in ("Edit", "Write", "MultiEdit"):
        return None
    tool_input = payload.get("tool_input") or {}
    file_path = str(tool_input.get("file_path") or tool_input.get("path") or "")
    if not file_path:
        return None

    ext = Path(file_path).suffix.lower()
    if ext not in DRAFT_EXTS:
        return None
    cwd = str(payload.get("cwd") or os.getcwd())
    rel = _norm_rel(file_path, cwd)
    if _is_append_only_path(rel) or rel.startswith("docs/log/"):
        return None

    session_id = _safe_key(str(payload.get("session_id") or "session"))
    turn_id = _safe_key(
        str(payload.get("prompt_id") or payload.get("turn_id") or "turn")
    )
    lock_path = _state_dir() / f"{session_id}--{turn_id}.lock"
    batch_path = _state_dir() / f"{session_id}--{turn_id}.batch"

    flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW

    now = time.time()
    try:
        fd = os.open(str(lock_path), flags, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"ts": now, "file": rel}))
        # First edit this turn: record refusal timestamp and emit checkpoint.
        batch_path.write_text(json.dumps({"ts": now, "count": 1}), encoding="utf-8")
        return _deny(_load_checkpoint_prose())
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            return None

    # Lock exists: check if this is a same-batch parallel call within window.
    # If the model fired N parallel edits in the same turn, allow subsequent
    # calls after retry or cap batch refusals cleanly.
    if payload.get("same_batch") and batch_path.exists():
        try:
            meta = json.loads(batch_path.read_text(encoding="utf-8"))
            if (
                now - float(meta.get("ts", 0)) <= BATCH_WINDOW_SEC
                and int(meta.get("count", 0)) < BATCH_MAX_REFUSALS
            ):
                meta["count"] = int(meta.get("count", 0)) + 1
                batch_path.write_text(json.dumps(meta), encoding="utf-8")
                return _deny(_load_checkpoint_prose())
        except Exception:
            pass
    return None


def handle_append_only(payload: dict[str, Any]) -> dict[str, Any] | None:
    tool = str(payload.get("tool_name") or "")
    tool_input = payload.get("tool_input") or {}
    cwd = str(payload.get("cwd") or os.getcwd())

    if tool == "Bash":
        cmd = str(tool_input.get("command") or "")
        for name in APPEND_ONLY_NAMES:
            if name in cmd and SHELL_WRITE_RE.search(cmd):
                return _deny(
                    f"Append-only log guard: shell modification of '{name}' is blocked. "
                    "Use an append-preserving Edit tool call so existing lines remain verbatim."
                )
        return None

    if tool not in ("Edit", "Write", "MultiEdit"):
        return None
    file_path = str(tool_input.get("file_path") or tool_input.get("path") or "")
    if not file_path:
        return None
    rel = _norm_rel(file_path, cwd)
    if not _is_append_only_path(rel):
        return None

    target = Path(file_path) if Path(file_path).is_absolute() else (Path(cwd) / file_path)
    if not target.exists():
        return None
    old_bytes = target.read_bytes()
    if not old_bytes:
        return None

    if tool == "Write":
        new_content = str(tool_input.get("content") or "").encode("utf-8")
        if not new_content.startswith(old_bytes):
            return _deny(
                f"Append-only log guard: Write to '{rel}' would modify or truncate "
                "existing history. Preserve original prefix bytes verbatim."
            )
    elif tool == "Edit":
        old_str = str(tool_input.get("old_string") or "")
        new_str = str(tool_input.get("new_string") or "")
        if not new_str.startswith(old_str):
            return _deny(
                f"Append-only log guard: Edit on '{rel}' alters existing lines. "
                "Only strictly appending new lines is allowed."
            )
    return None


def _strict_mode_enabled(cwd: str, force: bool) -> bool:
    if force:
        return True
    ry = Path(cwd) / "research.yaml"
    if not ry.exists():
        return False
    text = ry.read_text(encoding="utf-8", errors="replace")
    return bool(re.search(r"strict_mode\s*:\s*true\b", text, re.IGNORECASE))


def handle_tex_strict(payload: dict[str, Any], force: bool) -> dict[str, Any] | None:
    tool = str(payload.get("tool_name") or "")
    if tool not in ("Edit", "Write"):
        return None
    tool_input = payload.get("tool_input") or {}
    file_path = str(tool_input.get("file_path") or tool_input.get("path") or "")
    if Path(file_path).suffix.lower() != ".tex":
        return None
    cwd = str(payload.get("cwd") or os.getcwd())
    if not _strict_mode_enabled(cwd, force):
        return None

    content = str(
        tool_input.get("content")
        if tool == "Write"
        else tool_input.get("new_string") or ""
    )
    cleaned = "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in content.splitlines())

    for m in THEOREM_ENV_RE.finditer(cleaned):
        env_name = m.group(1)
        after = cleaned[m.end() :]
        if not PROOF_FOLLOW_RE.match(after):
            return _deny(
                f"Strict TeX guard: \\begin{{{env_name}}} must be followed by "
                "\\begin{proof}, \\leanproved{...}, or \\unproven{...}."
            )

    for pm in re.finditer(r"\\begin\{proof\}(.*?)\\end\{proof\}", cleaned, re.DOTALL):
        body = UNPROVEN_RE.sub("", pm.group(1))
        hm = BANNED_HANDWAVE_RE.search(body)
        if hm:
            return _deny(
                f"Strict TeX guard: banned hand-waving phrase {hm.group(0)!r} inside "
                "proof outside \\unproven{...}. Prove, cite, or wrap in \\unproven{...}."
            )
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Opt-in PreToolUse guardrail hook.")
    parser.add_argument(
        "--mode",
        required=True,
        choices=["edit-checkpoint", "append-only", "tex-strict"],
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force tex-strict even if research.yaml does not set strict_mode: true",
    )
    args = parser.parse_args()

    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    if args.mode == "edit-checkpoint":
        res = handle_edit_checkpoint(payload)
    elif args.mode == "append-only":
        res = handle_append_only(payload)
    else:
        res = handle_tex_strict(payload, args.force)

    if res is not None:
        print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
