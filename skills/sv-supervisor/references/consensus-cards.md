# Three-tier consensus cards and project overrides

## Contents

1. Epistemic taxonomy (`consensus`, `sourced`, `contested`)
2. Card schema
3. Handling `contested` rules without averaging
4. Project-local overrides (`docs/cards/G01+`)
5. Sources

## 1. Epistemic taxonomy (`consensus`, `sourced`, `contested`)

While `research-core` checklists keep a strict enforcement enum
(`confirmed`, `candidate`, `deprecated`), prose research advice and method
guides carry a three-tier epistemic tag:

| Tier | Chinese label | Evidence bar | Default behavior |
|---|---|---|---|
| `consensus` | 共识 | `>= 3` independent published guides, textbooks, or top-venue norms agree | Apply by default unless project ADR overrides |
| `sourced` | 有出处 | `1` to `2` named authoritative sources (e.g., one advisor or one journal guide) | Cite source explicitly; check venue fit |
| `contested` | 有分歧 | Credible schools or venues actively disagree (e.g., econometrics vs. core statistics notation, theorem in abstract) | Present BOTH positions and decision conditions; NEVER average them |

## 2. Card schema

Store project-local or harvested cards in compact Markdown:

```markdown
### Card W01: Placement of full proofs vs. proof sketches
- Tier: contested (有分歧)
- Position A (JASA / AoS / Econometrica): Main body keeps theorem statements,
  intuition, and short proof sketches; full proofs live in an appendix or
  online supplement.
- Position B (Pure math / Annals of Probability): Main proofs sit inline in
  the body; only routine computations move to appendices.
- Decision condition: Follow target venue norms and page budget (`research.yaml`).
- Sources: guide:AJS/ecta-writing-style@932eb23; skill:academic-author-team
- Project override: `docs/cards/G01` (if set)
```

## 3. Handling `contested` rules without averaging

When a rule is tagged `contested`:
1. Never invent a mushy compromise between two incompatible schools.
2. State both positions with their named sources and the condition that
   selects between them.
3. Once the human owner picks one for the project, record it in
   `docs/adr/` or `docs/cards/G01+` so every later `sv-write` and
   `sv-review` pass follows the locked choice consistently.

## 4. Project-local overrides (`docs/cards/G01+`)

A project can store local card overrides under `docs/cards/G01-<slug>.md`
(numbered `G01`, `G02`, ...). By `research-core/references/core/precedence.md`,
project-local choices override general field or core suggestions, and
`sv-supervisor-harvest` can later propose promoting recurring `G01+` cards
into `research-core`.

## 5. Sources

- `guide:DUCK/cards@79b0716` (`HKUSTDial/Ducktor`, CC-BY-NC-SA-4.0)
