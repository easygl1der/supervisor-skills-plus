# Primary-source audit of author-written prose

## Table of contents

1. Purpose and freeze contract
2. Parallel auditor dispatch
3. Six primary-source failure taxonomy
4. Graded checklist schema and anti-nitpick balance
5. Pre-delivery scrub for compiled multi-volume reports
6. Sources

## 1. Purpose and freeze contract

When a researcher or student writes an evaluation, literature synthesis, or
research-progress narrative in their own voice, the prose must stay theirs,
yet subtle technical slips (reversed special cases, mismatched theorem
labels, observational formulas pasted into randomized settings, or conflated
concepts) can undermine credibility in front of an advisor or referee.

**Author-Owned Prose Freeze Contract (strict):**
- Never edit the author's handwritten file silently.
- Produce a separate, read-only audit checklist (`<date>-source-audit.md`)
  for item-by-item author approval.
- Only modify the target draft after the author specifies which items to
  adopt, rewrite, or keep as written.
- Never fabricate fixed long-term research interests or evaluative opinions
  for the author; when a focus is still exploratory, state that plainly.

## 2. Parallel auditor dispatch

Partition long author-written drafts by thematic section (for example, one
isolated read-only auditor per literature lineage or chapter):

1. Open the **primary source** for every technical claim, symbol, equation,
   theorem label, and historical attribution: paper transcript, PDF, TeX
   source, canonical textbook chapter, or verified simulation table.
2. Never audit from model memory alone. If a primary source or supplement is
   unavailable in the workspace, tag the claim `unverified` and downgrade it
   instead of guessing.
3. Require every flagged issue to cite exact file path, section or theorem
   number, and primary-source wording.

## 3. Six primary-source failure taxonomy

Check every sentence and formula systematically against these six failure
modes:

| # | Failure mode | Concrete signal |
|---|---|---|
| 1 | **Generalization / special-case reversal** | Claiming paper A is a special case of textbook B when A handles more arms, sharper bounds, or a broader setting on that axis |
| 2 | **Attribution or timeline anachronism** | Attributing a concept, notation, or method to an earlier paper where it does not appear (e.g., citing an earlier year for a later named assumption or theorem) |
| 3 | **Concept or term conflation** | Mixing distinct statistical objects (e.g., mixture vs. convolution/linear combination of independent variables; internal-validity assignment belief vs. external-validity sampling belief) |
| 4 | **Wrong-regime formula paste** | Copying an observational estimator with estimated propensity scores into a randomized experiment where known design/conditional probabilities drive exact unbiasedness and rate-free inference |
| 5 | **Omitted load-bearing condition** | Dropping a required premise (such as equal arm sizes, covariate centering, conditional splitting, or constant-effect scope) that makes a stated theorem or variance identity false |
| 6 | **Ghost theorem or assumption label** | Naming an `Assumption 2` or section number that does not exist in the cited paper |

## 4. Graded checklist schema and anti-nitpick balance

Open the checklist with a short **Verified Strengths** block listing 3 to 5
subtle claims the author got right against primary sources. This counters
nitpick bias and confirms the auditor actually read the sources.

Grade remaining findings into three strict tiers:
- **Red-line (substantive error):** factual, mathematical, notation, or
  attribution error that an advisor or referee will catch immediately.
- **Precision (missing scope or caveat):** directionally right, but missing
  a boundary condition, comparison baseline, or distinction between failure
  steps.
- **Typo / formatting:** duplicated words, broken line wraps, misused idioms,
  or inconsistent math typography.

Every Red-line and Precision item must carry four fields:
1. Exact verbatim quote and line reference from the author's draft;
2. Primary-source evidence (exact path, theorem/equation, verbatim quote);
3. Likely advisor or referee follow-up question;
4. One or two concise revision options preserving the author's own voice.

## 5. Pre-delivery scrub for compiled multi-volume reports

When a short author-voice main body (5 to 12 pages) is paired with a
comprehensive reference compendium appendix (hundreds of pages), run a
deterministic pre-delivery scrub on a build copy without altering working
research notes:

- **Chronological evolution bridges:** when earlier baseline appendices
  coexist with newer paradigm-shift appendices, divide the PDF into dated
  volumes and insert brief evolution-bridge notes at conflicting junctions
  rather than silently rewriting history or leaving contradictions.
- **Perspective & coaching scrub:** strip all second-person AI-to-author
  coaching prose, rehearsal scripts, draft note callouts (`> [!note] ...`),
  repository navigation footers, internal paper IDs, and local scratch paths.
- **Dual-zone image compatibility:** use standard relative Markdown image
  syntax `![caption](rel/path.png)` so living outlines and manuscripts render
  identically across graph vaults, review editors, and PDF builders; avoid
  piped wikilink image embeds inside Markdown tables.
- **Single-source & index freshness:** update full-library indexes and Q&A
  tables to match the latest repository count before compilation, and verify
  wide tables, KaTeX math, clickable ToC page numbers, and multi-level PDF
  sidebar bookmarks.

## 6. Sources

- `user:2026-12-30` (author-owned prose freeze, 4-way primary-source audit,
  and multi-volume compendium pre-delivery scrub workflow)
- `up:skills/sv-write/references/faithfulness.md`
- `up:skills/sv-review/references/anti-optimism-referee.md`
