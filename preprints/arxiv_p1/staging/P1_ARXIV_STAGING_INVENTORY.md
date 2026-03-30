# P1 arXiv Staging Inventory

## Purpose

Expected staging inventory for the public `P1` arXiv package.

This file records package intent only. It does not create exported assets or an arXiv-ready upload bundle.

## Expected inventory

| item | role in arXiv package | source file | arXiv disposition | current status |
|---|---|---|---|---|
| source bundle | primary upload set for arXiv source submission | `preprints/arxiv_p1/source_bundle/` | `upload bundle` | `present, cleaned, and revalidated repo-local after figure redesign` |
| final public PDF | local validation baseline for the source bundle output, with integrated `Fig. 1`, `Fig. 2`, `Figure 3A`, `Figure 3B`, native `Figure 4` table, `Table 1A`, `Table 1B`, and `Table 2-4` | derived from `preprints/arxiv_p1/P1_ARXIV_MAIN.md` | `local verification artifact; not required as separate upload file` | `present at preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf` |
| abstract | submission abstract and package cross-check | `preprints/arxiv_p1/P1_ARXIV_ABSTRACT.md` | `supporting package file` | `present as markdown` |
| figures used by main manuscript | `Fig. 1`, `Fig. 2`, `Figure 3A`, and `Figure 3B` compiled into the manuscript from source-bundle assets | `papers/paper1/figures/P1_FIGURE_TABLE_SELECTION.md`; `papers/paper1/figures/P1_CAPTIONS.md`; `papers/paper1/figures/P1_PRODUCTION_SPECS.md` | `included inside source_bundle/figures/ because the main `.tex` references them directly` | `public figure assets present in both final_pdf/figures/ and source_bundle/figures/; Fig. 1 and Figure 3 were replaced with radically simpler compositions, and Fig. 2 was simplified to a single upper-row arrow plus the two lateral state arrows` |
| tables used by main manuscript | `Figure 4` boundary table plus `Table 1A`, `Table 1B`, and `Table 2-4` rendered inside the manuscript PDF | `papers/paper1/figures/P1_FIGURE_TABLE_SELECTION.md`; `papers/paper1/figures/P1_CAPTIONS.md`; `papers/paper1/figures/P1_PRODUCTION_SPECS.md` | `inside the single PDF; not separate upload files` | `rendered inside the final PDF; no separate table assets required` |
| technical supplement | formal notation, operator definitions, proof-status details, identifiability table, failure modes | `papers/paper1/manuscript/P1_TECHNICAL_SUPPLEMENT.md` | `not uploaded in v1; reserved for future version only` | `source exists locally` |
| readiness checklist | preprint readiness audit | `preprints/arxiv_p1/P1_ARXIV_READINESS_CHECKLIST.md` | `supporting package file` | `present` |
| submission notes | arXiv category, submitter, endorsement, and packaging notes | `preprints/arxiv_p1/P1_ARXIV_SUBMISSION_NOTES.md` | `supporting package file` | `present` |
| source-submission notes | route-specific source-bundle validation and posting notes | `preprints/arxiv_p1/P1_ARXIV_SOURCE_SUBMISSION_NOTES.md` | `supporting package file` | `present` |
| source-bundle inventory | exact file list for the clean upload bundle | `preprints/arxiv_p1/P1_ARXIV_SOURCE_BUNDLE_INVENTORY.md` | `supporting package file` | `present` |

## Non-redundancy rule

- Do not upload separate table files for `Table 1A`, `Table 1B`, or `Table 2-4`; they must stay inside the compiled manuscript.
- Do not upload unused assets, notes, templates, backups, or internal workflow files with the source bundle.
- No ancillary files are planned for `v1`.

## Current blockers

- submitter-side arXiv deposit action remains outside repo-local execution;
- possible endorsement or account-side arXiv clearance may still be required depending on the submitter/category path.
