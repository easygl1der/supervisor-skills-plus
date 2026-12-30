---
name: sv-write-source-audit
description: >-
  Runs a read-only, word-by-word, formula-by-formula primary-source audit of
  author-written prose without modifying the original draft. Dispatches
  isolated section auditors against paper transcripts, textbooks, and
  verified tables, then returns a graded checklist (Red-line, Precision,
  Typo) with voice-preserving options for author approval. Use when asked to
  fact-check handwritten prose, advisor report evaluations, or every word
  and formula before delivery.
license: CC-BY-NC-SA-4.0
disable-model-invocation: true
---

# sv-write-source-audit

Performs an exhaustive primary-source verification of author-owned prose
while keeping the original file completely untouched.

## Procedure

1. **Freeze the author's file:** read the exact lines of the author's draft;
   do not edit that file in this run.
2. **Load the shared protocol:** read
   `../sv-write/references/primary-source-audit.md` and
   `../sv-write/references/faithfulness.md`.
3. **Dispatch parallel read-only section auditors:** split by chapter,
   lineage, or thematic block so each isolated auditor opens the actual
   primary sources (paper transcripts, theorem statements, canonical textbook
   chapters, and verified simulation tables). Never audit from memory.
4. **Screen against the 6 failure modes:** generalization reversal,
   attribution/timeline anachronism, concept conflation, wrong-regime
   formula paste, omitted load-bearing assumption, and ghost labels.
5. **Cross-verify and balance:** lead with a short **Verified Strengths**
   section (subtle claims confirmed against primary sources) to avoid false
   positives, then rank findings into **Red-line**, **Precision**, and
   **Typo** tiers.
6. **Emit a standalone decision checklist:** write
   `<date>-source-audit.md` with verbatim quotes, exact source lines,
   likely advisor/referee pushback, and Option A/B fixes that preserve the
   author's voice. Wait for the author's item-by-item decisions before
   applying any edit.

See: ../sv-write/references/primary-source-audit.md
See: ../sv-write/references/faithfulness.md

## Rules that never bend

- Never silently rewrite author-owned prose or fabricate evaluative opinions.
- Never invent an error when primary sources confirm the sentence is right.
- Every flagged Red-line or Precision item must cite a checked primary source
  (or be marked `unverified` if the source is missing).

## Hand-offs

- After author approval of selected items: apply only approved changes via
  `sv-write-polish`.
- For project writing-rule / terminology / pre-PDF scrub checks:
  `sv-write-check`.
- For multi-persona manuscript review: `sv-review-panel`.
