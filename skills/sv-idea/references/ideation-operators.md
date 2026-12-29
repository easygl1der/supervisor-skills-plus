# Cognitive ideation operators and five-lens fan-out

## Contents

1. Five structural-gap lenses (ARIS fan-out)
2. Abstraction Ladder
3. Six problem-reformulation operators
4. Gentner structure-mapping and Boden constraint manipulation
5. Creative block diagnostic table
6. Anti-packaging rule and Two-Sentence Explain-It Test
7. Sources

## 1. Five structural-gap lenses (ARIS fan-out)

Freeze the lens list before launching isolated shards (`max_shards: 8`,
`max_concurrency: 4`, sequential fallback if subagents are unavailable):

| Lens | Prompt angle | Example (statistics / causal inference) |
|---|---|---|
| `method-transfer` | Works cleanly in domain A; untried in domain B | Transfer Stein's method dependency-graph bounds into network rerandomization |
| `contradiction` | Two credible results disagree; find the hidden regime switch | When covariate adjustment improves precision vs. hurts under high-dimensional $p/n$ |
| `untested-assumption` | Everyone assumes condition X; check what happens when X fails | Exposure mapping misspecification in two-stage network experiments |
| `scaling-regime` | Standard theory holds in fixed-$p$ or i.i.d.; probe a new scaling regime | Growing cluster sizes or proportional $p/n \to \gamma$ finite-population asymptotics |
| `diagnostic` | A measurement or falsification question nobody has asked | Outcome-blind Monte Carlo positivity diagnostics for interference exposure maps |

## 2. Abstraction Ladder

Move deliberately across three abstraction levels when an initial idea is
either too narrow or too vague:

- **Move Up (generalize):** Strip the specific estimator or dataset to ask
  what general theorem, class of designs, or unifying principle governs it.
- **Move Down (instantiate under extreme constraints):** Push one parameter
  to an extreme (tiny sample, zero overlap, dense graph, heavy tail) to see
  where standard methods break cleanly.
- **Move Sideways (analogize):** Map the structural bottleneck onto a
  neighboring field that solved an isomorphic mathematical problem.

## 3. Six problem-reformulation operators

Apply Gestalt representational change to break fixation on the initial
framing:

| # | Operator | Question | Causal / statistical example |
|---|---|---|---|
| 1 | Change the **objective** | Instead of "faster/tighter X", can we eliminate X? | Replace variance estimation of a biased estimator with an unbiased design |
| 2 | Change the **formalism** | Rewrite the object in a different mathematical language | Graph neighborhood counts -> spectral linear algebra on adjacency matrix $A$ |
| 3 | Change the **granularity** | Move up or down one unit of analysis | Unit-level potential outcomes -> cluster or exposure-group potential outcomes |
| 4 | Change the **agent** | Shift responsibility from estimator to design (or vice versa) | Instead of post-hoc debiasing, redesign assignment (rerandomization / graph-cluster) |
| 5 | Change the **timescale** | Switch static vs. sequential / two-stage / amortized | One-shot experiment -> two-stage adaptive randomization |
| 6 | **Invert the direction** | Swap forward prediction for inverse bound or sensitivity | Forward effect estimation -> sharp partial-identification / sensitivity bound |

## 4. Gentner structure-mapping and Boden constraint manipulation

### Gentner three-level analogy check
1. Strip domain nouns and describe the mechanism purely in relational and
   causal terms.
2. Keep only **Structural** analogies (deep causal/mathematical mechanism
   maps and yields testable predictions).
3. Reject **Surface** metaphors (shared buzzwords without shared structure).

### Boden constraint classification
List every constraint taken for granted by the current literature and tag it:

- `Hard`: mathematical impossibility, physical law, or ethical boundary
  (cannot drop).
- `Soft`: benchmark convention or customary tuning choice (can relax).
- `Hidden`: unspoken default embedded in notation or baseline code
  (**highest novelty yield when dropped or inverted**).

## 5. Creative block diagnostic table

| Symptom | Root block | Operator to apply |
|---|---|---|
| Variations all look identical | Functional fixation | Six Problem-Reformulation Operators |
| Only citing one narrow subfield | Tunnel vision | Abstraction Ladder (Move Sideways) + Gentner Structure-Mapping |
| Tiny +0.5% delta over last year's paper | Incrementalism | Boden Constraint Manipulation (target `Hidden` constraints) |
| Stuck choosing between two flawed options | False dichotomy | Dialectical synthesis (combine mechanism A's invariant with B's regime) |

## 6. Anti-packaging rule and Two-Sentence Explain-It Test

- **Anti-packaging rule:** Keep one clean core mechanism with few moving
  parts. Answer an objection directly or record it as a named risk; never
  absorb an objection by bolting on an extra module, gate, or qualifier.
  Complexity added since initial brainstorm is a red flag.
- **Method-first reporting:** Lead every candidate with 2-4 plain-language
  steps of what is actually built, proved, or run before any hypothesis or
  novelty score.
- **Two-Sentence Explain-It Test:**
  `"[Domain] currently struggles with [specific problem], which matters because [concrete consequence]. We [approach] by [key mechanism], which works because [reason]."`

## 7. Sources

- `guide:ARIS/idea-creator@d9b92a7` (`wanshuiyin/Auto-claude-code-research-in-sleep`, MIT)
- `guide:ORCH/creative-thinking-for-research@a76b01c` and
  `guide:ORCH/brainstorming-research-ideas@f5427a5`
  (`Orchestra-Research/AI-Research-SKILLs`, MIT)
