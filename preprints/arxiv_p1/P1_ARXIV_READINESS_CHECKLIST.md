# P1 arXiv Readiness Checklist

## Status Legend

- `READY`
- `NEEDS_HUMAN_INPUT`
- `MISSING_ASSET`

## Checklist

| item | status | note |
|---|---|---|
| arXiv-facing main manuscript exists | `READY` | `P1_ARXIV_MAIN.md` created |
| arXiv-facing abstract exists | `READY` | `P1_ARXIV_ABSTRACT.md` created |
| preprint notice is present | `READY` | not peer reviewed wording included |
| primary category suggestion exists | `READY` | `q-bio.QM` |
| optional secondary category suggestion exists | `READY` | `q-bio.TO` |
| journal compatibility note exists | `READY` | Vision Research compatibility note included with human-check caveat |
| author list and affiliations are closed | `READY` | Carolina Picotti; Mariano Millañanco with confirmed affiliations inserted |
| corresponding author is closed | `READY` | Mariano Millañanco (`marmilfer@alum.us.es`) |
| arXiv submitter is confirmed | `READY` | Mariano Millañanco |
| chosen arXiv route is `source submission` | `READY` | `v1` is now staged as a clean source bundle for arXiv processing |
| no ancillary files are planned for `v1` | `READY` | technical supplement reserved for future version only |
| figures and tables are designated for integration in the compiled main manuscript | `READY` | `Fig. 1`, `Fig. 2`, `Figure 3A`, and `Figure 3B` compile from bundle figure assets, `Figure 4` renders as a main-text table, and `Table 1A`, `Table 1B`, and `Table 2-4` remain in-manuscript |
| PDF export plan exists | `READY` | `P1_ARXIV_PDF_EXPORT_PLAN.md` created |
| PDF validation report exists | `READY` | `P1_ARXIV_PDF_VALIDATION_REPORT.md` created |
| source-submission notes exist | `READY` | `P1_ARXIV_SOURCE_SUBMISSION_NOTES.md` created |
| source-bundle inventory exists | `READY` | `P1_ARXIV_SOURCE_BUNDLE_INVENTORY.md` created |
| staging inventory exists | `READY` | `preprints/arxiv_p1/staging/P1_ARXIV_STAGING_INVENTORY.md` created |
| final public PDF exists | `READY` | `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf` present locally |
| `source_bundle/` exists | `READY` | clean arXiv source directory created |
| source bundle contains only required files | `READY` | one main `.tex` plus the four referenced figure PDFs |
| source bundle does not depend on external repo paths | `READY` | all figure references are relative to `source_bundle/` |
| source bundle compiles successfully repo-local | `READY` | `xelatex -interaction=nonstopmode -halt-on-error P1_arxiv_v1.tex` succeeded from within `source_bundle/` |
| compiled-from-bundle PDF is consistent with the validated public PDF | `READY` | same normalized extracted text hash (`537ab4ee07a3adc1e15ce32fb1e9ff309113f1cae966002ca2aff08b47d2417d`) and same page count (`15`) |
| section `7` display-math layout is corrected | `READY` | `Y_{0:T}` now renders as inline math, the feasible-set block is multiline, and the section no longer breaks awkwardly across pages |
| `Fig. 1`, `Fig. 2`, `Figure 3A`, and `Figure 3B` are visibly integrated in the compiled manuscript | `READY` | integrated figure section present and figure assets compile successfully |
| `Fig. 1`, `Fig. 3`, and `Figure 4` were replaced for publication readability | `READY` | `Fig. 1` is now horizontal, `Fig. 3A/3B` are separate integrated panels, and `Figure 4` is now a native table |
| `Table 1A`, `Table 1B`, and `Table 2-4` are visible inside the final PDF | `READY` | main-text tables are rendered inside the document |
| machine-readable PDF validation is complete | `READY` | text extraction succeeded with `mutool draw -F txt` |
| fonts are embedded / legible | `READY` | `pdffonts` reports embedded fonts |
| no rasterized print-to-PDF output is inferred | `READY` | text is extractable and `pdfimages -list` reports no raster image layer |
| JavaScript is absent | `READY` | `pdfinfo` reports `JavaScript: no` |
| file size is reasonable | `READY` | final PDF size is `133135` bytes |
| endorsement/account-side arXiv clearance is resolved if required | `NEEDS_HUMAN_INPUT` | may or may not be needed; not confirmable repo-local |
| submitter-side arXiv deposit action remains | `NEEDS_HUMAN_INPUT` | package is ready for posting, but posting itself remains a human action |

## Current Decision

`READY_AFTER_HUMAN_INPUT`

Reason:

The arXiv route is now a clean `source submission`: the source bundle exists, compiles locally without external paths, and yields a PDF consistent with the validated public manuscript PDF. `Fig. 1`, `Fig. 2`, `Figure 3A`, `Figure 3B`, the native `Figure 4` table, `Table 1A`, `Table 1B`, and `Table 2-4` remain integrated in the compiled manuscript. The remaining closure items are human-side: arXiv deposit by the submitter and any endorsement or account-side clearance if the active category path requires it.
