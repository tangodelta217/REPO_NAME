# P1 arXiv PDF Export Plan

## Purpose

Control plan for the validated public PDF baseline used by the arXiv `source submission` package for `P1`.

This file is `docs-and-packaging only`. It does not create figures, does not invent layout assets, and does not authorize silent omission of the integrated visual apparatus used by the public manuscript.

## Source Used for Export

- primary manuscript source: `preprints/arxiv_p1/P1_ARXIV_MAIN.md`
- abstract cross-check source: `preprints/arxiv_p1/P1_ARXIV_ABSTRACT.md`
- figure integration references: `papers/paper1/figures/P1_FIGURE_TABLE_SELECTION.md`, `papers/paper1/figures/P1_CAPTIONS.md`, `papers/paper1/figures/P1_PRODUCTION_SPECS.md`
- table integration references: `papers/paper1/figures/P1_FIGURE_TABLE_SELECTION.md`, `papers/paper1/figures/P1_CAPTIONS.md`, `papers/paper1/figures/P1_PRODUCTION_SPECS.md`
- not valid as public source: `papers/paper1/review_pdf/P1_review_draft.pdf`, because it is marked `INTERNAL DRAFT` and `NOT FOR EXTERNAL SUBMISSION`

## Repo-Local Input Check

Current repo-local export status:

- `Fig. 1`, `Fig. 2`, `Figure 3A`, and `Figure 3B` were derived from approved conceptual sources in `P1_PRODUCTION_SPECS.md`, `P1_CAPTIONS.md`, `P1_FIGURE_INVENTORY.md`, and the current `P1` manuscript flow;
- `Figure 4` is now rendered natively as a main-text table inside the manuscript source;
- the resulting public figure assets now exist in `preprints/arxiv_p1/final_pdf/figures/`;
- the public manuscript PDF now exists at `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`.

## Exact Export Steps

1. Confirm that final public assets for `Fig. 1`, `Fig. 2`, `Figure 3A`, and `Figure 3B` exist and match the current `P1` manuscript flow, and confirm that `Figure 4` remains a native main-text table.
2. Assemble a single public manuscript PDF from `preprints/arxiv_p1/P1_ARXIV_MAIN.md`, keeping `Table 1A`, `Table 1B`, and `Table 2-4` inside the manuscript body.
3. Ensure the exported PDF contains no `INTERNAL DRAFT`, `NOT FOR EXTERNAL SUBMISSION`, `portal upload`, or other internal-only labels.
4. Write the final file to `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`.
5. Run validation checks on that PDF:
   - `pdfinfo preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
   - `mutool draw -F txt -o - preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
   - `pdffonts preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
6. Perform manual visual inspection to confirm:
   - `Fig. 1`, `Fig. 2`, `Figure 3A`, and `Figure 3B` are visibly integrated;
   - `Figure 4` is present as a table rather than a diagram;
   - tables are visible in the document;
   - page flow is public-facing and not review-facing.

## PDF Validation Checklist

- one PDF only
- all figures integrated
- tables visible in the document
- readable fonts embedded, if verifiable with available tooling
- no JavaScript, if verifiable with available tooling
- machine-readable text extraction
- file size reasonable for arXiv upload

## Export Risks

- a PDF exported without `Fig. 1`, `Fig. 2`, `Figure 3A`, `Figure 3B`, or without the native `Figure 4` table would be non-compliant with the public manuscript baseline used to validate the source bundle;
- using the internal review PDF as a shortcut would leak `INTERNAL DRAFT` and `NOT FOR EXTERNAL SUBMISSION` language;
- flattening text into images would fail machine-readable extraction;
- font substitution or partial embedding could reduce readability or trigger arXiv PDF issues.
