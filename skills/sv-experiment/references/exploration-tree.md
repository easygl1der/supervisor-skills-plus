# Exploration tree (`docs/exploration_tree.yaml`) and provenance tags

## Contents

1. Purpose and placement alongside `docs/runs.md` and ADRs
2. Nested YAML DAG schema (`exploration_tree.yaml`)
3. Five typed nodes
4. Four provenance tags and upgrade rules
5. Post-task epilogue rule and maturity tracker
6. Sources

## 1. Purpose and placement alongside `docs/runs.md` and ADRs

`docs/runs.md` logs individual execution rows linearly; `docs/adr/` locks
major architectural decisions. When a research investigation branches across
competing hypotheses, pivots, or hits dead ends, maintain an optional
lightweight DAG at `docs/exploration_tree.yaml` so dead ends are preserved
with their lessons and never silently re-tried in later sessions.

## 2. Nested YAML DAG schema (`exploration_tree.yaml`)

- Root key is `tree:` (list of root nodes).
- Parent-child hierarchy uses nested `children:` lists.
- Multi-parent cross-edges (e.g., an experiment synthesizing two prior
  questions or decisions) use `also_depends_on: [N02, N05]`.

```yaml
tree:
  - id: N01
    type: question
    title: "Does interacted Lin adjustment remain finite-sample unbiased under cluster interference?"
    provenance: user
    timestamp: "2026-12-29"
    description: "Check bias and variance under two-stage graph-cluster randomization."
    children:
      - id: N02
        type: experiment
        title: "Toy n=40 Monte Carlo check on direct vs. spillover contrast"
        provenance: ai-executed
        timestamp: "2026-12-29"
        result: "Naive clustering undercovers spillover bias by 18pp"
        evidence: "outputs/RUN-20261229-01/summary.json"
      - id: N03
        type: dead_end
        title: "Clustered SEs on unit-level OLS"
        provenance: ai-suggested
        timestamp: "2026-12-29"
        hypothesis: "Higher-level cluster SEs absorb spillover"
        failure_mode: "Bias in estimand itself; SE adjustment does not center CI"
        lesson: "Use exposure-mapped Horvitz-Thompson / Hajek estimator instead"
      - id: N04
        type: pivot
        title: "Switch to exposure-mapping estimator with graph-cluster design"
        provenance: user-revised
        timestamp: "2026-12-29"
        also_depends_on: [N02, N03]
        from: "Unit-level OLS + cluster SE"
        to: "Exposure-mapped Hajek estimator"
        trigger: "N02 undercovering + N03 theoretical bias proof"
```

## 3. Five typed nodes

| Node `type` | Required fields (beyond `id`, `type`, `title`, `provenance`, `timestamp`) |
|---|---|
| `question` | `description` |
| `decision` | `choice`, `alternatives`, `evidence` |
| `experiment` | `result`, `evidence` |
| `dead_end` | `hypothesis`, `failure_mode`, `lesson` |
| `pivot` | `from`, `to`, `trigger` |

## 4. Four provenance tags and upgrade rules

Every node carries exactly one `provenance` tag:

- `user`: originated and explicitly stated by the human owner.
- `ai-suggested`: proposed by an agent; not yet explicitly ratified by the
  user.
- `ai-executed`: mechanical run or computation executed by an agent.
- `user-revised`: started as `ai-suggested`, modified or redirected by the
  user (preserve the original AI suggestion in `notes:` or `from:` when
  recording `user-revised`).

**Hard provenance rules:**
1. Default conservatively to `ai-suggested`.
2. **Silence is NOT confirmation:** never auto-upgrade `ai-suggested` to
   `user` just because the user did not object.
3. Preserve the original suggestion whenever tagging `user-revised`.

## 5. Post-task epilogue rule and maturity tracker

- **Post-task epilogue rule:** Append to `docs/exploration_tree.yaml` at
  the end of a task or checkpoint; never contaminate active mid-task
  derivation or coding context with tree bookkeeping.
- **Maturity tracker rules:**
  - `3+` independent observations or experiments supporting the same pattern
    -> flag for promotion into a permanent ADR or `research-core` candidate.
  - A new node contradicting an existing claim `Cxx` -> tag
    `CONFLICT: contradicts Cxx` rather than overwriting history.
  - Untouched for `3+` sessions without resolution -> tag `stale: true` for
    periodic pruning or closure at the next `sv-supervisor-brief`.

## 6. Sources

- `guide:ORCH/research-manager@64c7cea` and
  `guide:ORCH/provenance-tags@1171313`
  (`Orchestra-Research/AI-Research-SKILLs`, MIT)
