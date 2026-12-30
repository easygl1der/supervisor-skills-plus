# Citation verification protocol

## Three-step verification

For every candidate reference:

**Step 1: existence (batch automated first).** When Primary Academic MCPs are
available, run `openalex.resolve_references` (up to 25 citations per call)
first to confirm existence and backfill canonical DOIs, falling back to
`semantic-scholar` or `arxiv` by arXiv ID or full title plus first author's
surname.
- Found with matching title and authors: existence passes.
- Found but title or authors differ: flag and confirm whether it is the same
  work.
- Lookup fails because tools are degraded or offline: tag `[UNVERIFIED]`
  (never silently promote to `VERIFIED`, and still exclude from final paper
  prose per the grey-zone rule).
- Not found under live search: grade `UNVERIFIABLE`; it does not enter the
  survey. Never keep an unconfirmed reference with a warning label attached
  in final prose.

**Step 2: quote accuracy.** Before quoting exact theorem statements,
convergence rates, or numerical bounds, verify against the source using
`semantic-scholar.snippet_search` or an `arxiv` section-level LaTeX read.
With metadata only, do not fabricate method details or specific numbers.

**Step 3: relevance and mis-citation critique.** Existence and quote match
are necessary but not sufficient. Audit whether each retrieved reference
actually transfers to the current design, regime, and asymptotic assumptions:
explicitly separate genuinely load-bearing citations from tangential or
wrong-regime citations (e.g., superpopulation i.i.d. or observational
results misapplied to finite-population design-based settings). In vault or
working research notes, link every cited result to the exact ingested
theorem or transcript heading rather than a bare paper title.

## Five-grade verdict

| Grade | Meaning | Usable |
|---|---|---|
| VERIFIED | exists; quote matches | yes |
| MINOR | exists; small wording drift | yes, after correction |
| MAJOR | exists; quote misrepresents it | no, correct or delete |
| UNVERIFIABLE | existence cannot be confirmed | no |
| PAYWALL | exists; metadata insufficient for the claim | restricted to metadata-level statements |

## Grey zone means unused

An unconfirmable citation stays out. "There is probably a paper showing X"
with no retrieval hit: do not cite it. One fewer reference always beats one
invented reference.

In the report body, gaps left by unusable sources use the uniform
unconfirmed marker, for example "[unconfirmed: no work retrieved in this
direction]". This is a research report convention, not a paper convention:
survey reports are working materials addressed to the researcher, so an
explicit unconfirmed marker is honest signaling there. Paper prose (the
sv-write-section and sv-write-intro skills) forbids all such markers; the two
regimes are different products, and the difference is deliberate.

## Zero tolerance for invented citations

Detection signals:

- a title that matches the point being argued suspiciously perfectly;
- an author-title-year-venue combination with zero retrieval hits;
- one author appearing many times in the list but only once in retrieval.

On discovering an invented citation: delete it immediately, then re-examine
every judgment that depended on it.
