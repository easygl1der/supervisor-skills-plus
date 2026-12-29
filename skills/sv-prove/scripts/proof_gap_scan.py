#!/usr/bin/env python3
"""Structural closure and strict-TeX hand-wave scanner for proof packages.

Adapted under MIT license from:
- gyf9712/stat-theory-skills (scripts/proof_gap_scan.py, MIT)
- morankor/theorist-toolbox (co-math/hooks/_lib.py, MIT)

Usage:
  python3 proof_gap_scan.py --proof PROOF_PACKAGE.md [--tex paper.tex]
  python3 proof_gap_scan.py --tex paper.tex

Exit codes:
  0: clean (no STRUCTURAL-INCOMPLETE findings; warnings/candidates may print)
  1: structural errors found
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BANNED_PHRASES = [
    r"\bclearly\b",
    r"\btrivially\b",
    r"\bobviously\b",
    r"\bit is easy to see\b",
    r"\bby a similar argument\b",
    r"\bsimilarly\b",
    r"\bleft to the reader\b",
    r"\broutine verification\b",
    r"\bstandard argument\b",
    r"\bwithout loss of generality\b",
    r"\bstraightforward to check\b",
]
BANNED_RE = re.compile("|".join(BANNED_PHRASES), re.IGNORECASE)

THEOREM_ENV_RE = re.compile(
    r"\\begin\{(theorem|lemma|proposition|corollary)\}(.*?)\\end\{\1\}",
    re.DOTALL,
)
PROOF_FOLLOW_RE = re.compile(
    r"^\s*(?:%[^\n]*\n\s*)*(?:\\begin\{proof\}|\\leanproved\{|\\unproven\{)",
    re.DOTALL,
)
UNPROVEN_RE = re.compile(r"\\unproven\{[^{}]*\}", re.DOTALL)
UNVERIFIED_RE = re.compile(r"\bunverified-source\b", re.IGNORECASE)
BLOCKED_RE = re.compile(r"\bBLOCKED\b")
VERIFIED_CLAIM_RE = re.compile(
    r"Verification:\s*(Verified|FORMALLY VERIFIED|AUDIT_PASS)\b",
    re.IGNORECASE,
)
LEDGER_ROW_RE = re.compile(
    r"^\|\s*`?(OB-\d+)`?\s*\|([^|]+)\|\s*`?(CLOSED-LOCAL|CLOSED-CITED|BLOCKED)`?\s*\|([^|]*)\|\s*`?(checked-now|local-excerpt|unverified-source)`?\s*\|",
    re.IGNORECASE,
)


def strip_tex_comments(text: str) -> str:
    out_lines = []
    for line in text.splitlines():
        # Remove unescaped % comments
        cleaned = re.sub(r"(?<!\\)%.*$", "", line)
        out_lines.append(cleaned)
    return "\n".join(out_lines)


def scan_proof_md(path: Path) -> dict[str, list[dict[str, object]]]:
    text = path.read_text(encoding="utf-8")
    errors: list[dict[str, object]] = []
    warnings: list[dict[str, object]] = []
    candidates: list[dict[str, object]] = []

    ledger_rows = []
    has_unverified = False
    has_blocked = False

    for lineno, line in enumerate(text.splitlines(), 1):
        m = LEDGER_ROW_RE.match(line)
        if m:
            ob_id, _, status, _, src_status = m.groups()
            status_u = status.upper()
            src_l = src_status.lower()
            ledger_rows.append((ob_id, status_u, src_l, lineno))
            if status_u == "BLOCKED":
                has_blocked = True
                errors.append(
                    {
                        "code": "STRUCTURAL-INCOMPLETE",
                        "file": str(path),
                        "line": lineno,
                        "message": f"Obligation {ob_id} is BLOCKED",
                    }
                )
            if src_l == "unverified-source":
                has_unverified = True
                warnings.append(
                    {
                        "code": "WARN",
                        "file": str(path),
                        "line": lineno,
                        "message": f"Obligation {ob_id} uses unverified-source (caps package at Conditionally verified)",
                    }
                )
        elif UNVERIFIED_RE.search(line) and not line.strip().startswith("#"):
            has_unverified = True

        # Check hedge phrases outside \unproven{}
        sanitized = UNPROVEN_RE.sub("", line)
        if not line.strip().startswith("|") and not line.strip().startswith("#"):
            hm = BANNED_RE.search(sanitized)
            if hm:
                candidates.append(
                    {
                        "code": "CANDIDATE",
                        "file": str(path),
                        "line": lineno,
                        "message": f"Possible hand-waving phrase {hm.group(0)!r}",
                    }
                )

    if not ledger_rows:
        warnings.append(
            {
                "code": "WARN",
                "file": str(path),
                "line": 1,
                "message": "No Obligation Ledger rows (`OB-NN`) detected in proof package",
            }
        )

    vm = VERIFIED_CLAIM_RE.search(text)
    if vm:
        claimed = vm.group(1)
        if has_blocked:
            errors.append(
                {
                    "code": "STRUCTURAL-INCOMPLETE",
                    "file": str(path),
                    "line": text[: vm.start()].count("\n") + 1,
                    "message": f"Claims {claimed!r} while BLOCKED obligations remain",
                }
            )
        if has_unverified and claimed.lower() == "verified":
            errors.append(
                {
                    "code": "STRUCTURAL-INCOMPLETE",
                    "file": str(path),
                    "line": text[: vm.start()].count("\n") + 1,
                    "message": "Claims 'Verified' despite unverified-source entries (must be 'Conditionally verified')",
                }
            )

    return {"errors": errors, "warnings": warnings, "candidates": candidates}


def scan_tex(path: Path) -> dict[str, list[dict[str, object]]]:
    raw = path.read_text(encoding="utf-8")
    text = strip_tex_comments(raw)
    errors: list[dict[str, object]] = []
    warnings: list[dict[str, object]] = []
    candidates: list[dict[str, object]] = []

    for m in THEOREM_ENV_RE.finditer(text):
        env_name = m.group(1)
        after = text[m.end() :]
        lineno = text[: m.start()].count("\n") + 1
        if not PROOF_FOLLOW_RE.match(after):
            errors.append(
                {
                    "code": "STRUCTURAL-INCOMPLETE",
                    "file": str(path),
                    "line": lineno,
                    "message": f"\\begin{{{env_name}}} is not followed by \\begin{{proof}}, \\leanproved{{...}}, or \\unproven{{...}}",
                }
            )

    proof_blocks = list(
        re.finditer(r"\\begin\{proof\}(.*?)\\end\{proof\}", text, re.DOTALL)
    )
    for pm in proof_blocks:
        body = UNPROVEN_RE.sub("", pm.group(1))
        base_line = text[: pm.start()].count("\n") + 1
        for offset, line in enumerate(body.splitlines()):
            hm = BANNED_RE.search(line)
            if hm:
                errors.append(
                    {
                        "code": "STRUCTURAL-INCOMPLETE",
                        "file": str(path),
                        "line": base_line + offset,
                        "message": f"Banned hand-waving phrase {hm.group(0)!r} inside proof outside \\unproven{{}}",
                    }
                )

    for um in UNPROVEN_RE.finditer(text):
        lineno = text[: um.start()].count("\n") + 1
        warnings.append(
            {
                "code": "WARN",
                "file": str(path),
                "line": lineno,
                "message": "Explicit \\unproven{...} obligation present",
            }
        )

    return {"errors": errors, "warnings": warnings, "candidates": candidates}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan proof packages and LaTeX proofs for structural gaps and hand-waving."
    )
    parser.add_argument("--proof", type=Path, help="Path to Markdown proof package")
    parser.add_argument("--tex", type=Path, help="Path to LaTeX manuscript or proof file")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    if not args.proof and not args.tex:
        parser.error("Provide at least one of --proof or --tex")

    combined = {"errors": [], "warnings": [], "candidates": []}
    if args.proof:
        res = scan_proof_md(args.proof)
        for k in combined:
            combined[k].extend(res[k])
    if args.tex:
        res = scan_tex(args.tex)
        for k in combined:
            combined[k].extend(res[k])

    if args.json:
        print(json.dumps(combined, indent=2, ensure_ascii=False))
    else:
        for bucket in ("errors", "warnings", "candidates"):
            for item in combined[bucket]:
                print(
                    f"[{item['code']}] {item['file']}:{item['line']} {item['message']}"
                )
        print(
            f"proof_gap_scan: {len(combined['errors'])} error(s), "
            f"{len(combined['warnings'])} warning(s), "
            f"{len(combined['candidates'])} candidate(s)"
        )

    return 1 if combined["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
