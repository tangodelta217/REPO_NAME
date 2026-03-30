# P2 Upload Order Checklist

## Scope

Operational upload-order checklist for `Paper 2` under the current `BMJ Open Ophthalmology` target.

This checklist is for internal use before portal upload.
It is not confirmation that upload is already complete.

## Sequence

### 1. Freeze the source package

- [ ] Confirm that the active source files are the current `papers/paper2/` artifacts, not stale local copies.
- [ ] Confirm that the current target remains `BMJ Open Ophthalmology`.
- [ ] Confirm that the manuscript is still being packaged as `empirical / research-only / observational / model-conditioned`.

### 2. Confirm the manuscript-facing text package

- [ ] Main manuscript source is [P2_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_MASTER.md).
- [ ] Title page source is [P2_TITLE_PAGE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_TITLE_PAGE.md).
- [ ] Structured abstract source is [P2_ABSTRACT.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_ABSTRACT.md).
- [ ] Cover letter source is [P2_COVER_LETTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_COVER_LETTER.md).

### 3. Run the final source-content checks

- [ ] Structured abstract is still aligned to `Background / Methods / Results / Conclusions`.
- [ ] Structured abstract is still `<=300` words in local source.
- [ ] Title, abstract, and cover letter still align on `empirical / research-only / observational / model-conditioned`.
- [ ] No wording has drifted toward `causal effect`, `comparative effectiveness`, `best treatment`, `therapeutic superiority`, or `validated for care`.
- [ ] Intended use / non-use remains visible.

### 4. Run the article-type and author checks

- [ ] Final submission-site article-type label is confirmed and consistent across title page, cover letter, and portal metadata.
- [ ] Author list is consistent across title page and portal metadata.
- [ ] Affiliations are consistent across title page and portal metadata.
- [ ] Corresponding-author name, email, and address are consistent across title page, cover letter, and portal metadata.
- [ ] Author-note extras are either present consistently or intentionally omitted consistently.

### 5. Run the declaration and governance checks

- [ ] Funding wording is consistent across title page, disclosures, and portal metadata.
- [ ] COI wording is consistent across title page, disclosures, and portal metadata.
- [ ] Data Availability Statement is finalized and consistent across disclosures, drafts, and any portal field.
- [ ] Code availability wording is finalized and consistent across disclosures, drafts, and any portal field.
- [ ] Ethics / IRB / waiver / consent / governance wording is finalized and consistent across disclosures, drafts, and any portal field.
- [ ] Repository / archive details, release identifier, and access pathway are consistent everywhere they appear.

### 6. Run the AI checks

- [ ] AI disclosure route is finalized as either `use` or `no use`.
- [ ] AI disclosure wording is consistent with `papers/common/AI_USE_DISCLOSURE.md`.
- [ ] AI wording remains consistent with the journal note that AI technologies are not accepted as authors.
- [ ] Final placement of the AI disclosure is confirmed if the portal or manuscript workflow requires it.

### 7. Run the file-assembly checks

- [ ] Final manuscript upload file exists.
- [ ] Final title-page file exists if the portal requires separate upload.
- [ ] Final cover-letter file exists if the portal requires separate upload.
- [ ] Final figure files exist for all selected main-text figures.
- [ ] Final table files exist for all selected main-text tables.
- [ ] Captions remain explicitly non-causal and non-promotional after layout and export.
- [ ] File names match the current naming plan.

### 8. Run the final 5-item figure/table lock checks

- [ ] The current main-text set still totals `<=5` figures/tables combined.
- [ ] If the current recommended set is unchanged, it remains:
  - `Figure 2`
  - `Figure 3`
  - `Figure 4`
  - `Figure 5`
  - `Table 4`
- [ ] Any alternate swap preserves provenance visibility, replay-window visibility, governance-state visibility, and explicit non-claims.
- [ ] No selected visual reframes replay as causal inference.
- [ ] No selected visual reframes ranking stability as therapeutic superiority.

### 9. Run the supplementary decision check

- [ ] Supplementary upload is either explicitly `no` or explicitly defined with actual files.
- [ ] No supplementary placeholder is being used as a promise of a file that does not exist.
- [ ] No main-text overflow depends on supplementary because local policy remains uncertain.
- [ ] If supplementary files are used, they are named consistently with the final naming plan.

### 10. Final portal checks

- [ ] Any field not documented locally is handled as `manual check at submission portal`.
- [ ] No undocumented portal field has been guessed from nearby text.
- [ ] Final upload package still matches the non-causal, non-superiority, and non-readiness boundary of `Paper 2`.

## Current known manual checks

- final BMJ article-type label
- author metadata consistency
- cover-letter signer identity
- funding and COI closure
- repository / archive details and release identifier
- controlled-access or restriction wording
- ethics / governance wording
- AI-use yes/no finalization and placement
- final 5-item asset export presence
- supplementary yes/no finalization

## Stop conditions

Do not treat `P2` as upload-ready if any of the following is still true:

- the article-type label is unresolved;
- author metadata is unresolved;
- funding or COI wording is unresolved;
- availability wording is unresolved;
- ethics or governance wording is unresolved;
- AI-use route is unresolved;
- final figure/table assets do not exist;
- the final main-text set exceeds the `5 total figures/tables` cap;
- the package has drifted toward causal or comparative-effectiveness framing.
