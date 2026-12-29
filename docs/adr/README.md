# Repository decision records

Decisions about **this** skill library (Yihua Yue / `easygl1der`). Projects
keep their own ADRs in their `docs/adr/`. Format:
`skills/research-core/assets/templates/adr-0000-template.md`.

Older ADRs may still use pre-ADR-0021 skill names and may mention the
source curriculum this library cites; they are not a product page for
that curriculum.

| ADR | Title | Status | Date |
|---|---|---|---|
| [0001](0001-style-mine-merge.md) | journal-adapt merged into style-mine; stub kept (stub removed by 0019) | accepted | 2026-10-16 |
| [0002](0002-third-party-register.md) | One root THIRD_PARTY.md for vendored code and borrowed ideas | accepted | 2026-10-16 |
| [0003](0003-quickread-length-and-sections.md) | paper-quickread: nine fixed sections, 700 target, 900 cap | accepted | 2026-10-16 |
| [0004](0004-study-single-skill.md) | study is one skill with submodules in references/ | accepted | 2026-10-16 |
| [0005](0005-study-vault.md) | Learner profile in a separate study-vault repo, fixed lookup order | accepted | 2026-10-16 |
| [0006](0006-reading-root-and-index.md) | Reading root resolution and an append-only index.json | accepted | 2026-10-16 |
| [0007](0007-vendored-visual-kit.md) | Visual kit fully vendored, no CDN | accepted | 2026-10-16 |
| [0008](0008-elkjs-epl-default-layout.md) | elkjs kept under EPL-2.0 and used as the default auto-layout | accepted | 2026-10-16 |
| [0009](0009-diagram-formats.md) | HTML (SVG plus KaTeX) is the default diagram format | accepted | 2026-10-16 |
| [0010](0010-render-checker.md) | Render checker with layout checks; ship only at exit 0 | accepted | 2026-10-16 |
| [0011](0011-explainer-page-data-block.md) | explainer-page template driven by one PAGE data block | accepted | 2026-10-16 |
| [0012](0012-evals-as-real-outputs.md) | Evals kept as real outputs, not a JSON harness | accepted | 2026-10-16 |
| [0013](0013-mineru-input-routes.md) | PDF input through MinerU only, three routes, stop on failure | accepted | 2026-10-16 |
| [0014](0014-question-ui.md) | One question at a time; question tool where available | accepted | 2026-10-16 |
| [0015](0015-reading-routing-priority.md) | Reading and learning requests route by intent, without research.yaml | accepted | 2026-10-16 |
| [0016](0016-proposal-draft-markers.md) | proposal-writer keeps visible gap markers in Draft mode | accepted | 2026-10-16 |
| [0017](0017-skill-licences.md) | New skills use the repo licence; the owner's earlier skill stays MIT | accepted | 2026-10-16 |
| [0018](0018-style-intake-and-author-profiles.md) | Style intake through skill-local APIs; author profiles beside venue profiles | accepted | 2026-10-16 |
| [0019](0019-remove-journal-adapt-stub.md) | Remove the journal-adapt pointer stub | accepted | 2026-10-17 |
| [0020](0020-group-beamer.md) | group-beamer themes (installed Moloch, vendored SimplePlus, own SYSU-like), overlay ban, records | accepted | 2026-10-17 |
| [0021](0021-sv-skill-groups.md) | Regroup 26 skills into 12 `sv-` groups with slash-only sub-commands; stop syncing upstream skills | accepted | 2026-10-18 |
| [0022](0022-sv-prove-group.md) | Add `sv-prove` group (6 sub-commands), Cloud Lean 4, adversarial proof/review gates, ideation/feasibility sub-commands, and `sv_guard.py` | accepted | 2026-12-29 |
