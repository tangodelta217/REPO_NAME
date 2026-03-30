# P1 Upload Order Checklist

## Scope

Operational upload-order checklist for `Paper 1` under the current `Vision Research` target.

This checklist is for internal use before portal upload.
It is not confirmation that upload is already complete.

## Sequence

### 1. Freeze the source package

- [ ] Confirm that the active source files are the current `papers/paper1/` artifacts, not stale local copies.
- [ ] Confirm that the current target remains `Vision Research`.
- [ ] Confirm that the manuscript is still being packaged as a `theoretical / computational paper with a falsifiable mathematical contribution`.

### 2. Confirm the manuscript-facing text package

- [ ] Main manuscript source is [P1_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_MASTER.md).
- [ ] Title page source is [P1_TITLE_PAGE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_TITLE_PAGE.md).
- [ ] Abstract source is [P1_ABSTRACT.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_ABSTRACT.md).
- [ ] Cover letter source is [P1_COVER_LETTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_COVER_LETTER.md).
- [ ] Technical supplement source is [P1_TECHNICAL_SUPPLEMENT.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_TECHNICAL_SUPPLEMENT.md) if the supplementary route is used.

### 3. Run the final source-content checks

- [ ] Abstract length is still `<=250` words in local source.
- [ ] Title, abstract, and cover letter still align on `theoretical / computational paper with a falsifiable mathematical contribution`.
- [ ] No wording has drifted toward `validation study`, `clinical tool`, `decision support`, or `causal effect`.
- [ ] Intended use / non-use remains visible.

### 4. Run the author and declaration checks

- [ ] Author list is consistent across title page and portal metadata.
- [ ] Affiliations are consistent across title page and portal metadata.
- [ ] Corresponding-author name, email, and address are consistent across title page, cover letter, and portal metadata.
- [ ] Funding wording is consistent across title page, disclosures, and portal metadata.
- [ ] COI wording is consistent across title page, disclosures, and portal metadata.
- [ ] Acknowledgements are either present consistently or intentionally omitted consistently.

### 5. Run the availability and AI checks

- [ ] Data availability wording is finalized and consistent across disclosures and any portal field.
- [ ] Code availability wording is finalized and consistent across disclosures and any portal field.
- [ ] Repository URL, release tag, and access posture are consistent everywhere they appear.
- [ ] AI disclosure route is finalized as either `use` or `no use`.
- [ ] AI disclosure wording is consistent with `papers/common/AI_USE_DISCLOSURE.md`.
- [ ] If AI tools were used, the declaration is placed where the current journal note requires it.

### 6. Run the file-assembly checks

- [ ] Final manuscript upload file exists.
- [ ] Final title-page file exists if the portal requires separate upload.
- [ ] Final cover-letter file exists if the portal requires separate upload.
- [ ] Final figure files exist for all selected main-text figures.
- [ ] Final table files exist for all selected main-text tables.
- [ ] Captions remain manuscript-safe after layout and export.
- [ ] File names match the current naming plan.

### 7. Run the figure/table presence checks

- [ ] `Fig 1` through `Fig 4` are present if the current main-text set is unchanged.
- [ ] `Table 1` through `Table 4` are present if the current main-text set is unchanged.
- [ ] No figure or table has been added beyond the current assembly plan without explicit editorial review.
- [ ] No conceptual figure has been visually reframed as empirical evidence.

### 8. Run the supplementary decision check

- [ ] Supplementary upload is either explicitly `no` or explicitly defined with actual files.
- [ ] No supplementary placeholder is being used as a promise of a file that does not exist.
- [ ] If the supplementary route is `yes`, the current source is [P1_TECHNICAL_SUPPLEMENT.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_TECHNICAL_SUPPLEMENT.md).
- [ ] If supplementary files are used, they are named consistently with the final naming plan.

### 9. Final portal checks

- [ ] Portal article type is confirmed as `Research article`.
- [ ] Any field not documented locally is handled as `manual check at submission portal`.
- [ ] No undocumented portal field has been guessed from nearby text.
- [ ] Final upload package still matches the non-validation and non-causal boundary of `Paper 1`.

## Current known manual checks

- author metadata consistency
- cover-letter signer identity
- funding and COI closure
- repository URL / release tag / access posture
- AI-use yes/no finalization
- final figure/table export presence
- supplementary yes/no finalization

## Stop conditions

Do not treat `P1` as upload-ready if any of the following is still true:

- author metadata is unresolved;
- funding or COI wording is unresolved;
- availability wording is unresolved;
- AI-use route is unresolved;
- final figure/table assets do not exist;
- the package has drifted toward validation-study or clinical-tool framing.
