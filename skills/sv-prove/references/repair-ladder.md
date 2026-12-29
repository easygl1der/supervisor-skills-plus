# Proof repair priority ladder and change logs

## Contents

1. Immutability rule and dependency scan
2. Repair Priority Ladder (Phase A, Phase B, Phase C)
3. Phase A Exhaustion Record template
4. Assumption-Extension Change Log (L4)
5. Weaken-Claim Change Log (L5) and downstream propagation
6. Repair Closure Matrix
7. Post-repair convergence gate
8. Sources

## 1. Immutability rule and dependency scan

Original audit severities (`S0` to `S3`) from `sv-prove-audit` are
**immutable** during repair. Repair never re-grades a finding downward.

Before designing any fix, build the downstream dependency list of the broken
result: every theorem, corollary, remark, simulation claim, abstract
sentence, and introduction bullet that consumes it.

## 2. Repair Priority Ladder (Phase A, Phase B, Phase C)

Climb strictly from `L1` downward; skipping Phase A to add an assumption or
weaken a theorem without proof of exhaustion violates PR-07.

| Phase | Level | Repair Class | Semantic change? | Required artifact |
|---|---|---|---|---|
| **Phase A** | `L1` | Internal algebraic/logical fix within existing proof | None | Repair diff |
| **Phase A** | `L2` | New supporting lemma proved strictly from existing assumptions | None | Lemma + proof (`Verification: Not checked`) |
| **Phase A** | `L3` | Alternative proof technique under existing assumptions | None | New proof + Obligation Ledger |
| **Phase B** | `L4` | Add-Assumption (gated; requires author sign-off) | Adds hypothesis | Phase A Exhaustion Record + Assumption-Extension Change Log |
| **Phase B** | `L5` | Weaken-Claim (gated; requires author sign-off) | Weakens conclusion/rate | Phase A Exhaustion Record + Weaken-Claim Change Log + downstream contract |
| **Phase C** | `L6` | Blockage / `NOT CURRENTLY JUSTIFIED` | Stops claim | Escalation report to human owner |

## 3. Phase A Exhaustion Record template

Mandatory before proposing any `L4` or `L5` edit:

```markdown
### Phase A Exhaustion Record for <Issue ID>
- L1 (internal fix) failed because: <exact obstruction or counterexample>.
- L2 (supporting lemma from existing assumptions) failed because: <why existing hypotheses do not imply the needed bound>.
- L3 (alternative technique under existing assumptions) tried: <named techniques considered> and why each fails.
- Conclusion: Phase B (<L4 or L5>) is strictly necessary.
```

## 4. Assumption-Extension Change Log (L4)

Required whenever a repair proposes adding or strengthening an assumption:

- **Issue ID:** `<ID>`
- **Added/modified assumption:** exact verbatim before/after text.
- **Natural weaker variant considered (local-minimality defense):** state
  the weakest plausible alternative considered and the exact proof step
  where that weaker variant still fails.
- **T1-T4 check on new assumption:** confirm the added condition does not
  introduce `T1` circularity or `T3` central-difficulty pre-emption.
- **Downstream consumers audited:** list every theorem/section affected.

## 5. Weaken-Claim Change Log (L5) and downstream propagation

Required whenever a repair proposes weakening a rate, constant, mode of
convergence, or scope:

- **Issue ID:** `<ID>`
- **Verbatim diff:** exact before and after theorem statement.
- **Downstream propagation contract:** table listing every consumer
  (abstract, intro, later theorems, corollaries, simulation targets, tables)
  and its updated wording.
- **Hard rule:** Leaving any downstream consumer unpropagated after an `L5`
  weakening creates a **`NEW-S0`** finding in post-repair audit.

## 6. Repair Closure Matrix

Every issue ID from `sv-prove-audit` must appear in the proposal's matrix:

| Issue ID | Audit severity | Repair level (`L1`-`L6`) | Proposal status | Post-audit closure status | Downstream updated? |
|---|---|---|---|---|---|
| `AUD-01` | `S0` | `L2` | `DESIGNED` | `CLOSED-VERIFIED` | `n/a` |
| `AUD-02` | `S1` | `L4` | `DESIGNED` | `CLOSED-WEAKENED` | `yes (Intro, Thm 2)` |
| `AUD-03` | `S1` | `L6` | `BLOCKAGE` | `CLOSED-BLOCKAGE` | `claim removed` |

Allowed statuses:
- Proposal status: `DESIGNED`, `DEFERRED`, `BLOCKAGE`.
- Post-audit closure status (filled only by blind `sv-prove-audit`):
  `CLOSED-VERIFIED`, `CLOSED-WEAKENED`, `CLOSED-BLOCKAGE`, `STILL-OPEN`,
  `WAIVED` (author-signed).

## 7. Post-repair convergence gate

1. Proposals are written to `REPAIR_PROPOSAL_<date>.md`; do not edit the
   manuscript until the user approves any Phase B (`L4`/`L5`) change.
2. After edits are applied, run a blind `sv-prove-audit` pass (with
   Forced-Fresh Promotion on main theorems).
3. Maximum 2 repair cycles per theorem. If `S0` or `S1` gaps survive cycle
   2, stop and escalate to the human owner.

## 8. Sources

- `guide:STS/proof-closure-machinery@018420f` and
  `guide:STS/proof-repair@018420f` (`gyf9712/stat-theory-skills`, MIT)
