# Cloud Lean 4 verification protocol (AXLE, LeanExplore, and Axiom Ledger)

## Contents

1. Zero-local-install cloud architecture and automatic failover chain
2. Lean 4 writing craft (Plan -> Work -> Checkpoint -> Review -> Replan)
3. Mathlib lookup before coding (LeanExplore and Loogle)
4. Signature locking and strict `sorry` rejection
5. PaperLib Axiom Ledger and Four-Bucket Proof Honesty
6. Using `scripts/lean_cloud_verify.py` and Able-to-Fail testing
7. Sources

## 1. Zero-local-install cloud architecture and automatic failover chain

Formal verification runs against pre-warmed cloud Mathlib kernels with zero
local `elan` / `lake` / `.olean` footprint on laptops:

1. **Primary cloud kernel:** **AXLE** (Axiom Lean Engine,
   `https://axle.axiommath.ai/api/v1`, MCP `https://mcp.axiommath.ai/mcp`)
   with 22 pre-warmed Lean 4 + Mathlib environments (`lean-4.21.0` through
   `lean-4.37.1`, sub-second latency, 10 anonymous or 20 keyed concurrent
   requests).
2. **Automatic failover chain in `scripts/lean_cloud_verify.py`:**
   On HTTP `429`, `5xx`, timeout, or network failure, the client
   automatically fails over in strict order using environment variables
   (never hardcoded keys):
   - Primary: `AXLE_API_KEY` (or anonymous tier if unset) on `AXLE_API_URL`.
   - Secondary key rotation: comma-separated `AXLE_API_KEYS` (skipping any
     already-tried key).
   - Self-hosted Kimina Lean Server: `KIMINA_LEAN_URL` (or `KIMINA_API_URL`)
     with optional `KIMINA_API_KEY` (e.g., private Docker container on a
     remote Linux server for confidential unpublished proofs).
   - Custom fallback endpoint: `LEAN_FALLBACK_URL` with optional
     `LEAN_FALLBACK_API_KEY`.
   - **Deadlock-free graceful degradation:** If every cloud/remote backend
     is unreachable or rate-limited, `lean_cloud_verify.py` exits with code
     `2` and structured JSON (`status: "failover_exhausted"`) advising
     immediate fallback to **Layer-2 exact arithmetic verification**
     (`SymPy` / `exact_edge_enum.py`) so proof audits never deadlock.

## 2. Lean 4 writing craft (Plan -> Work -> Checkpoint -> Review -> Replan)

Follow the five-stage Lean 4 formalization rhythm (adapted from
`cameronfreer/lean4-skills`):

1. **Plan:** Translate the informal theorem into explicit Lean types,
   hypotheses, and a locked `formal_statement.lean` (proof body = `sorry`).
   Compile the statement alone via AXLE `check` (~0.7s) to verify types and
   Mathlib imports before attempting any proof.
2. **Work:** Fill one sub-lemma or tactic block at a time. Prefer
   structured `have` / `calc` chains and small helper lemmas over fragile
   monolithic tactic scripts.
3. **Checkpoint:** Run `lean_cloud_verify.py` (or AXLE `extract_proof_states`
   / `sorry2lemma`) after every completed sub-lemma. Never accumulate 100+
   unverified lines before checking.
4. **Review:** Once the proof compiles, verify three things:
   - Exact signature match via AXLE `verify_proof(formal_statement, proof)`.
   - Zero live `sorry` / `sorryAx`.
   - `#print axioms <theorem_name>` passes the PaperLib Axiom Ledger below.
5. **Replan:** If a subgoal stalls after 2-3 tactic iterations, inspect the
   exact proof state, split it with `sorry2lemma`, or search Mathlib again
   for a higher-level abstraction instead of brute-forcing tactics.

## 3. Mathlib and open-source causal/stats lookup before coding (Reuse Before Build)

Never formalize a standard statistics or causal inference theorem from
scratch before checking existing open-source Lean 4 libraries:

- **Reuse-before-build open-source Lean 4 catalog (verified 2026-12):**
  - `Jiyuan-Tan/CausalSmith` (`Causalean`, Apache 2.0, prebuilt `.tar.zst` `.olean` cache): `0-sorry` Aronow-Samii exposure-mapping interference HT/variance/Stein CLT, Li-Ding (2017) finite-population CLT, Stein bounded-degree dependency-graph CLT, `EdgeVarianceBound` (`var_edge_sum_le`), Sävje Hájek, U-statistics, and sample splitting.
  - `StatLean/Stat-Lean` (Apache 2.0, aligned to Peng Ding 2024): `0-sorry` Neyman, Fisher, RegressionAdjustment, VarianceEstimator, HorvitzThompson, AIPW, Lasso, EValue, ManskiBounds, and Rosenbaum sensitivity.
  - `kajitetsuya/lean-econometrics` (Lean `v4.37.1`, matches AXLE): `0-sorry` HorvitzThompson, ExposureVariance, ExposureContrastVariance, SaturationSpillover, SharpNull, and PeerEffects.
  - `Lean-MoDS/StatsMLlib` (152 modules): Hanson-Wright, Efron-Stein, McDiarmid, Bernstein, Courant-Fischer, matrix perturbation, and Eckart-Young-Mirsky.
- **Free cloud multi-backend pool:** Use AXLE (`lean-4.37.1`, 10 anonymous / keyed concurrent, 15-min timeout) for fast pure-Mathlib single-file checks (`~0.3-0.8s`); use Modal free tier (`$30/mo` credits) or HF Spaces free CPU Basic running `kimina-lean-server` (`KIMINA_LEAN_URL`) when proofs need pre-baked `Causalean` / `Stat-Lean` imports; use GitHub Actions (`lake exe cache get`) for multi-file CI.
- **Semantic and hybrid search:** Query **LeanExplore MCP**
  (`https://www.leanexplore.com/mcp`, free, keyless) for natural-language
  concepts, definitions, and theorem names across Mathlib, Batteries, and Std.
- **Type-pattern search:** Query **Loogle** (`https://loogle.lean-lang.org/json?q=...`)
  when you know the target type signature (e.g., `Finset.sum`, `Measure`,
  `SubGaussian`).
- Record verified Mathlib or upstream library declaration names in the
  proof's Obligation Ledger with `source-status: checked-now`.

## 4. Signature locking and strict `sorry` rejection

Two mandatory guardrails prevent silent theorem-weakening:

1. **Lock the statement (`verify_proof`):** Always pass
   `--statement formal_statement.lean` to `lean_cloud_verify.py` (which
   calls AXLE `/api/v1/verify_proof`). This ensures the submitted proof
   proves the **exact** frozen theorem signature and cannot silently drop
   conclusions or add hidden hypotheses.
2. **Strict `check` gate (`okay and not failed_declarations`):** In AXLE's
   `/api/v1/check` endpoint, `sorry` emits a warning where `okay` can still
   be `true` while the declaration appears in `failed_declarations`. Strict
   verification MUST require `okay == True and len(failed_declarations) == 0`
   and zero `sorry` / `sorryAx` warnings.

## 5. PaperLib Axiom Ledger (`#print axioms` traffic-light zones)

Append `#print axioms <thm>` (or inspect AXLE `verify_proof` axiom output)
and classify every formalized theorem into one of three zones:

| Zone | Allowed axioms | Audit label |
|---|---|---|
| **Green** | Standard Lean 4 kernel axioms ONLY: `propext`, `Quot.sound`, `Classical.choice` | `FORMALLY VERIFIED (Lean 4)` |
| **Yellow** | Standard 3 axioms PLUS explicitly tagged **PaperLib axioms** representing external cited theorems (each registered in the PaperLib Axiom Ledger below with exact source and hypothesis match) | `CONDITIONALLY VERIFIED (Lean 4 + PaperLib axioms)` |
| **Red** | Any live `sorry` / `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler`, or untagged custom `axiom` | **FAIL** (blocks verification) |

PaperLib Axiom Ledger format (required for Yellow zone):

| Axiom ID | Lean axiom name | Cited paper and theorem | Hypotheses matched? | Source status |
|---|---|---|---|---|
| `AX-01` | `PaperLib.freedman_martingale_tail` | Freedman (1975) Thm 1.6 | Yes (bounded diff + variance proxy) | `checked-now` |

### 5.1 Four-Bucket Proof Honesty (guarding against zero-axiom wrapper overclaiming)

A Lean 4 proof can pass `#print axioms` in the **Green** zone (`0-sorry`,
`0-axiom`) while still taking unformalized lemmas or asymptotic theorems (for
example, a martingale CLT or fourth-moment bound) as explicit theorem
parameters (`h_clt`, `h_moment_ub`). Before reporting completion to an
advisor or co-author, inspect the locked `*_stmt.lean` hypotheses and split
every claim across four buckets:

| Bucket | Exact status | Required audit label |
|---|---|---|
| **A1: End-to-end kernel proof** | Proved from primitive definitions in Lean 4 (`0-sorry`, `0-axiom`, zero theorem-shaped placeholder hypotheses) | `FORMALLY VERIFIED (end-to-end Lean 4)` |
| **A2: Parameterized logic reduction** | `0-sorry`, `0-axiom`, but passes unformalized lemmas/theorems as explicit parameters | `REDUCTION VERIFIED (conditional on explicit hypotheses: ...)`; **never** claim the wrapped theorem itself is machine-proved |
| **B: Audited paper proof** | Line-checked prose proof + dual audit + numerical stress tests, with explicit regime assumptions | `AUDIT_PASS (non-formal, assumptions: ...)` |
| **C / D: Open gaps & falsified paths** | Numerical-only discoveries, unproved conjectures, or external unread sources / falsified dead ends | `UNPROVED / OPEN` or `FALSIFIED / EXTERNAL BLOCKER` |

## 6. Using `scripts/lean_cloud_verify.py` and Able-to-Fail testing

Run from the repository root (Python 3.9+ standard library only, zero `pip`
dependencies):

```bash
# 1. Verify a standalone Lean file (strict: fails on sorry or error)
python3 skills/sv-prove/scripts/lean_cloud_verify.py proof.lean

# 2. Verify with a locked theorem signature (recommended for audit)
python3 skills/sv-prove/scripts/lean_cloud_verify.py --statement stmt.lean proof.lean

# 3. Able-to-Fail smoke test (verifies valid proof passes AND mutated sorry fails)
python3 skills/sv-prove/scripts/lean_cloud_verify.py --test-mutation
```

Note on privacy: AXLE sends Lean code to Axiom Math's cloud. For
confidential unpublished proofs or multi-file Lake repositories, configure
`KIMINA_LEAN_URL` (self-hosted Kimina Lean Server on a private Linux host)
or SSH-tunneled `lean-lsp-mcp`.

## 7. Sources

- `AxiomMath/axiom-lean-engine` (AXLE v1.10.2, arXiv:2606.26442, MIT client)
- `project-numina/kimina-lean-server` (arXiv:2504.21230, MIT)
- `cameronfreer/lean4-skills` (Lean 4 writing craft: Plan -> Work ->
  Checkpoint -> Review -> Replan, MIT)
- LeanExplore (`https://www.leanexplore.com/mcp`) and Loogle
  (`https://loogle.lean-lang.org/`)
