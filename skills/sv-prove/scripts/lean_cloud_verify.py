#!/usr/bin/env python3
"""Zero-dependency cloud Lean 4 verifier client with automatic failover.

Supports an ordered failover chain configured strictly via environment
variables (never hardcoded secrets):
  1. Primary AXLE: AXLE_API_KEY (or anonymous free tier) on AXLE_API_URL
  2. Secondary AXLE key rotation on HTTP 429/5xx/timeout: AXLE_API_KEYS (CSV)
  3. Optional self-hosted Kimina Lean Server: KIMINA_LEAN_URL (or KIMINA_API_URL)
  4. Optional custom fallback verifier: LEAN_FALLBACK_URL
  5. Deadlock-free structured exit (code 2) advising Layer-2 SymPy /
     exact_edge_enum.py fallback if all cloud/remote endpoints fail.

Exit codes:
  0: Lean proof passed strict verification (or --test-mutation passed)
  1: Lean proof failed verification (compile error, sorry, signature mismatch,
     or disallowed axiom)
  2: All cloud/remote verification backends failed over without completing
     (caller should gracefully fall back to Layer-2 exact arithmetic)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Optional

DEFAULT_AXLE_URL = "https://axle.axiommath.ai"
DEFAULT_MCP_ENV = Path.home() / ".config" / "agent-sync" / "mcp.env"
STANDARD_AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
RED_AXIOMS = {"sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"}

SANITY_STATEMENT = """import Mathlib

theorem sv_prove_sanity (a b : Nat) : a + b = b + a := by
  sorry
"""

SANITY_PROOF = """import Mathlib

theorem sv_prove_sanity (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b
"""

SANITY_MUTATED_SORRY = """import Mathlib

theorem sv_prove_sanity (a b : Nat) : a + b = b + a := by
  sorry
"""


class TransientBackendError(RuntimeError):
    """Raised on HTTP 429, 5xx, timeout, or network outage to trigger failover."""


def _post_json(
    url: str, payload: dict[str, Any], token: str = "", timeout: int = 120
) -> dict[str, Any]:
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "sv-prove-lean-cloud-verify/1.1",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:600]
        if exc.code in (401, 403, 429) or 500 <= exc.code <= 599:
            raise TransientBackendError(f"HTTP {exc.code}: {body}") from exc
        raise RuntimeError(f"HTTP {exc.code}: {body}") from exc
    except (urllib.error.URLError, TimeoutError, socket.timeout, OSError) as exc:
        raise TransientBackendError(f"Network/timeout error: {exc}") from exc


def _inspect_axioms(info_messages: list[str], warnings: list[str]) -> dict[str, Any]:
    """Parse `#print axioms` output and sorry warnings into traffic-light zones."""
    axioms: list[str] = []
    for msg in info_messages:
        m = re.search(r"depends on axioms:\s*\[([^\]]*)\]", msg)
        if m:
            raw = m.group(1)
            axioms.extend(a.strip() for a in raw.split(",") if a.strip())

    has_sorry_warn = any(
        re.search(r"declaration uses [`']sorry[`']", w) for w in warnings
    )
    axiom_set = set(axioms)
    red = sorted(axiom_set & RED_AXIOMS)
    if has_sorry_warn and "sorryAx" not in red:
        red.append("sorryAx")
    custom = sorted(axiom_set - STANDARD_AXIOMS - RED_AXIOMS)

    if red:
        zone = "red"
    elif custom:
        zone = "yellow"
    else:
        zone = "green"
    return {
        "zone": zone,
        "axioms": sorted(axiom_set),
        "red_axioms": red,
        "paperlib_or_custom_axioms": custom,
    }


def _verify_axle_once(
    base_url: str,
    token: str,
    code: str,
    statement: Optional[str],
    env: str,
    timeout: int,
    allow_paperlib_axioms: bool,
) -> dict[str, Any]:
    if statement:
        res = _post_json(
            f"{base_url}/api/v1/verify_proof",
            {
                "formal_statement": statement,
                "content": code,
                "environment": env,
                "timeout_seconds": timeout,
            },
            token=token,
            timeout=timeout + 30,
        )
        mode = "verify_proof"
    else:
        res = _post_json(
            f"{base_url}/api/v1/check",
            {
                "content": code,
                "environment": env,
                "timeout_seconds": timeout,
            },
            token=token,
            timeout=timeout + 30,
        )
        mode = "check"

    lean_msgs = res.get("lean_messages") or {}
    tool_msgs = res.get("tool_messages") or {}
    lean_errors = lean_msgs.get("errors") or []
    lean_warnings = lean_msgs.get("warnings") or []
    lean_infos = lean_msgs.get("info") or lean_msgs.get("infos") or []
    failed_decls = res.get("failed_declarations") or []

    axiom_report = _inspect_axioms(
        [str(x) for x in lean_infos], [str(x) for x in lean_warnings]
    )

    # Strict gate: AXLE `check` can return okay=True on sorry while listing it
    # in failed_declarations or warnings. Require okay AND no lean errors AND
    # no red axioms/sorry. When --allow-paperlib-axioms is set and the proof
    # lands in the Yellow zone (custom cited axioms only, no sorryAx/errors),
    # allow AXLE's custom-axiom failed_declarations entry.
    yellow_allowed = (
        allow_paperlib_axioms
        and axiom_report["zone"] == "yellow"
        and not lean_errors
    )
    strict_ok = (
        bool(res.get("okay"))
        and (not failed_decls or yellow_allowed)
        and not lean_errors
        and axiom_report["zone"] != "red"
    )
    if axiom_report["zone"] == "yellow" and not allow_paperlib_axioms:
        strict_ok = False

    return {
        "status": "ok",
        "backend": "axle",
        "endpoint": base_url,
        "mode": mode,
        "environment": env,
        "passed": strict_ok,
        "failed_declarations": failed_decls,
        "lean_errors": lean_errors,
        "lean_warnings": lean_warnings,
        "tool_errors": tool_msgs.get("errors") or [],
        "tool_warnings": tool_msgs.get("warnings") or [],
        "axiom_audit": axiom_report,
        "timings_ms": res.get("timings") or {},
    }


def _verify_kimina_once(
    base_url: str, token: str, code: str, timeout: int
) -> dict[str, Any]:
    res = _post_json(
        f"{base_url}/verify",
        {
            "codes": [{"custom_id": "sv-prove", "proof": code}],
            "infotree_type": "original",
        },
        token=token,
        timeout=timeout + 30,
    )
    item = (res.get("results") or [{}])[0]
    response = item.get("response") or {}
    msgs = response.get("messages") or []
    errs = [m for m in msgs if m.get("severity") == "error"]
    warns = [str(m.get("data", "")) for m in msgs if m.get("severity") == "warning"]
    infos = [str(m.get("data", "")) for m in msgs if m.get("severity") == "info"]
    sorries = response.get("sorries") or []
    axiom_report = _inspect_axioms(infos, warns)
    passed = (
        (not errs)
        and (not sorries)
        and (not item.get("error"))
        and axiom_report["zone"] != "red"
    )
    return {
        "status": "ok",
        "backend": "kimina",
        "endpoint": base_url,
        "mode": "verify",
        "passed": passed,
        "lean_errors": errs,
        "lean_warnings": warns,
        "sorries": sorries,
        "axiom_audit": axiom_report,
        "raw_error": item.get("error"),
    }


def _load_mcp_env(env_path: Path = DEFAULT_MCP_ENV) -> dict[str, str]:
    """Read key=value pairs from ~/.config/agent-sync/mcp.env if present."""
    loaded: dict[str, str] = {}
    if not env_path.exists():
        return loaded
    try:
        for raw in env_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            if line.startswith("export "):
                line = line[7:].strip()
            k, _, v = line.partition("=")
            k, v = k.strip(), v.strip()
            if len(v) >= 2 and ((v[0] == v[-1] == '"') or (v[0] == v[-1] == "'")):
                v = v[1:-1]
            if k and v:
                loaded[k] = v
    except OSError:
        return {}
    return loaded


def _env_get(name: str, file_env: dict[str, str], default: str = "") -> str:
    val = os.environ.get(name)
    if val is not None:
        return val
    return file_env.get(name, default)


def _build_failover_chain(preferred_backend: str) -> list[tuple[str, str, str]]:
    """Return ordered list of (backend_kind, base_url, api_key) tuples."""
    file_env = _load_mcp_env()
    axle_url = _env_get("AXLE_API_URL", file_env, DEFAULT_AXLE_URL).rstrip("/")
    primary_key = _env_get("AXLE_API_KEY", file_env).strip()
    extra_keys = [
        k.strip()
        for k in _env_get("AXLE_API_KEYS", file_env).split(",")
        if k.strip()
    ]
    kimina_url = (
        _env_get("KIMINA_LEAN_URL", file_env)
        or _env_get("KIMINA_API_URL", file_env)
        or ""
    ).strip().rstrip("/")
    kimina_key = _env_get("KIMINA_API_KEY", file_env).strip()
    fallback_url = _env_get("LEAN_FALLBACK_URL", file_env).strip().rstrip("/")
    fallback_key = _env_get("LEAN_FALLBACK_API_KEY", file_env).strip()

    chain: list[tuple[str, str, str]] = []
    if preferred_backend == "kimina":
        if kimina_url:
            chain.append(("kimina", kimina_url, kimina_key))
        return chain

    # 1. Primary AXLE (keyed or anonymous free tier)
    seen_keys: set[str] = set()
    chain.append(("axle", axle_url, primary_key))
    seen_keys.add(primary_key)

    # 2. Secondary AXLE key rotation
    for key in extra_keys:
        if key not in seen_keys:
            chain.append(("axle", axle_url, key))
            seen_keys.add(key)

    # 2b. Automatic anonymous AXLE free-tier fallback if keyed tier fails (401/403/429/5xx)
    if "" not in seen_keys:
        chain.append(("axle", axle_url, ""))
        seen_keys.add("")

    # 3. Optional self-hosted Kimina Lean Server
    if kimina_url:
        chain.append(("kimina", kimina_url, kimina_key))

    # 4. Optional generic AXLE-compatible fallback URL
    if fallback_url:
        chain.append(("axle_fallback", fallback_url, fallback_key))

    return chain


def verify_with_failover(
    code: str,
    statement: Optional[str],
    env: str,
    timeout: int,
    preferred_backend: str = "auto",
    allow_paperlib_axioms: bool = False,
) -> tuple[dict[str, Any], int]:
    chain = _build_failover_chain(preferred_backend)
    if not chain:
        return (
            {
                "status": "failover_exhausted",
                "passed": False,
                "attempts": [],
                "fallback_advice": (
                    "No Lean backend configured for the selected mode. "
                    "Gracefully fall back to Layer-2 SymPy / exact_edge_enum.py "
                    "exact arithmetic verification so the audit does not deadlock."
                ),
            },
            2,
        )

    attempts: list[dict[str, Any]] = []
    for idx, (kind, url, key) in enumerate(chain, 1):
        label = f"{kind}#key{idx}" if key else f"{kind}#anon"
        try:
            if kind in ("axle", "axle_fallback"):
                out = _verify_axle_once(
                    url, key, code, statement, env, timeout, allow_paperlib_axioms
                )
            else:
                out = _verify_kimina_once(url, key, code, timeout)
            out["failover_attempts"] = attempts
            return out, (0 if out["passed"] else 1)
        except TransientBackendError as exc:
            attempts.append({"target": label, "endpoint": url, "error": str(exc)})
            continue
        except RuntimeError as exc:
            attempts.append({"target": label, "endpoint": url, "error": str(exc)})
            # Non-transient client error (e.g. HTTP 400/422): stop immediately
            return (
                {
                    "status": "client_error",
                    "passed": False,
                    "attempts": attempts,
                    "error": str(exc),
                },
                1,
            )

    return (
        {
            "status": "failover_exhausted",
            "passed": False,
            "attempts": attempts,
            "fallback_advice": (
                "All configured cloud/remote Lean 4 backends returned 429/5xx/timeout. "
                "Gracefully fall back to Layer-2 SymPy / exact_edge_enum.py exact "
                "arithmetic verification; record Verification: Not formally checked."
            ),
        },
        2,
    )


def mutate_to_sorry(code: str) -> str:
    """Replace the proof body after `:= by` with `sorry` for Able-to-Fail testing."""
    idx = code.find(":= by")
    if idx != -1:
        return code[: idx + len(":= by")] + "\n  sorry\n"
    return SANITY_MUTATED_SORRY


def run_mutation_test(
    code: Optional[str],
    statement: Optional[str],
    env: str,
    timeout: int,
    preferred_backend: str,
) -> tuple[dict[str, Any], int]:
    valid_code = code if code is not None else SANITY_PROOF
    stmt_code = statement if statement is not None else (
        SANITY_STATEMENT if code is None else None
    )
    mutated_code = mutate_to_sorry(valid_code)

    valid_res, valid_rc = verify_with_failover(
        valid_code, stmt_code, env, timeout, preferred_backend
    )
    if valid_rc == 2:
        return {"test_mutation": "failover_exhausted", "valid_run": valid_res}, 2

    mut_res, mut_rc = verify_with_failover(
        mutated_code, stmt_code, env, timeout, preferred_backend
    )
    if mut_rc == 2:
        return {
            "test_mutation": "failover_exhausted",
            "valid_run": valid_res,
            "mutated_run": mut_res,
        }, 2

    able_to_fail_ok = bool(valid_res.get("passed")) and (not bool(mut_res.get("passed")))
    report = {
        "test_mutation": "PASS" if able_to_fail_ok else "FAIL",
        "valid_passed": bool(valid_res.get("passed")),
        "mutated_sorry_rejected": not bool(mut_res.get("passed")),
        "valid_run": valid_res,
        "mutated_run": mut_res,
    }
    return report, (0 if able_to_fail_ok else 1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Zero-dep cloud Lean 4 verifier (AXLE primary + ordered failover)."
    )
    parser.add_argument(
        "proof_file",
        nargs="?",
        help="Path to .lean file or '-' for stdin (optional with --test-mutation)",
    )
    parser.add_argument(
        "--statement",
        help="Optional formal_statement .lean file (locks signature via verify_proof)",
    )
    parser.add_argument(
        "--env",
        default=os.environ.get("AXLE_ENV", "lean-4.37.1"),
        help="AXLE environment (default: lean-4.37.1)",
    )
    parser.add_argument(
        "--backend",
        choices=["auto", "axle", "kimina"],
        default=os.environ.get("LEAN_BACKEND", "auto"),
    )
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument(
        "--allow-paperlib-axioms",
        action="store_true",
        help="Allow Yellow-zone PaperLib custom axioms (still rejects sorry/Red axioms)",
    )
    parser.add_argument(
        "--test-mutation",
        action="store_true",
        help="Able-to-Fail smoke test: confirm valid proof passes AND sorry mutation fails",
    )
    args = parser.parse_args()

    code: Optional[str] = None
    if args.proof_file == "-":
        code = sys.stdin.read()
    elif args.proof_file:
        with open(args.proof_file, encoding="utf-8") as fh:
            code = fh.read()
    elif not args.test_mutation:
        parser.error("proof_file is required unless --test-mutation is set")

    stmt: Optional[str] = None
    if args.statement:
        with open(args.statement, encoding="utf-8") as fh:
            stmt = fh.read()

    if args.test_mutation:
        out, rc = run_mutation_test(code, stmt, args.env, args.timeout, args.backend)
    else:
        assert code is not None
        out, rc = verify_with_failover(
            code,
            stmt,
            args.env,
            args.timeout,
            args.backend,
            args.allow_paperlib_axioms,
        )

    print(json.dumps(out, ensure_ascii=False, indent=2))
    return rc


if __name__ == "__main__":
    sys.exit(main())
