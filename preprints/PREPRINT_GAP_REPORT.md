# Preprint Gap Report

## Status Columns

- `READY_NOW`
- `READY_AFTER_HUMAN_INPUT`
- `NOT_FOR_POSTING`

## Report

| package | READY_NOW | READY_AFTER_HUMAN_INPUT | NOT_FOR_POSTING |
|---|---|---|---|
| `P1 / arXiv` | `P1_ARXIV_MAIN.md`, `P1_ARXIV_ABSTRACT.md`, `P1_ARXIV_SUBMISSION_NOTES.md`, `P1_ARXIV_SOURCE_SUBMISSION_NOTES.md`, `P1_ARXIV_SOURCE_BUNDLE_INVENTORY.md`, `P1_ARXIV_READINESS_CHECKLIST.md`, `P1_ARXIV_PDF_EXPORT_PLAN.md`, `P1_ARXIV_PDF_VALIDATION_REPORT.md`, `preprints/arxiv_p1/staging/P1_ARXIV_STAGING_INVENTORY.md`, category suggestion `q-bio.QM` with optional `q-bio.TO`, public preprint note, journal-compatibility note, closed author metadata, confirmed corresponding author, confirmed submitter, chosen `source submission` route, clean `source_bundle/`, no ancillary files in `v1`, tables assigned to in-manuscript rendering, public figure assets for `Fig. 1-4`, final public PDF `P1_arxiv_v1.pdf`, repo-local PDF validation passed, repo-local source-bundle compilation passed, section `7` typesetting corrected, refreshed `Fig. 1 / Fig. 3 / Fig. 4` legibility | submitter-side arXiv deposit action; possible endorsement or account-side arXiv clearance if required by the submitter/category path | none |
| `P2 / medRxiv` | `P2_MEDRXIV_MAIN.md`, `P2_MEDRXIV_ABSTRACT.md`, `P2_MEDRXIV_RESEARCH_CHECKLIST.md`, `P2_MEDRXIV_SCREENING_NOTES.md`, `P2_MEDRXIV_READINESS_CHECKLIST.md`, explicit research-only and non-clinical-use wording, observational-methodological article framing, visible note `This companion manuscript is not being posted publicly at this stage.`, authors and affiliations inserted literally (`Carolina Picotti`; `Hospital Santa Bárbara, Puertollano, Spain`; `Mariano Millañanco`; `Universidad de Sevilla, Seville, Spain`), corresponding metadata inserted literally (`Corresponding author: Mariano Millañanco`; `Corresponding email: marmilfer@alum.us.es`), author identifiers inserted literally (`Mariano Millañanco: https://orcid.org/0009-0009-3204-7317 (Universidad de Sevilla, Seville, Spain)`; `Carolina Picotti: ORCID registration pending (Hospital Santa Bárbara, Puertollano, Spain)`), exact Ethics and Exemption / Consent Statement / Data Governance / Data Availability / Funding / Conflicts of Interest / PPI / AI Disclosure / Asset and Metadata Screening blocks inserted literally, scientific text frozen pending future publication fields, internal review PDF `preprints/medrxiv_p2/final_pdf/P2_companion_review_v1.pdf`, internal PDF validation report `P2_INTERNAL_PDF_VALIDATION_REPORT.md` | not used for current P2 companion closure; residual open items remain inside `NOT_FOR_POSTING`: `Carolina Picotti: ORCID registration pending (Hospital Santa Bárbara, Puertollano, Spain)` and any future human external-posting steps only if needed | current statuses = `COMPANION_DRAFT`, `NOT_FOR_POSTING`, `PUBLICATION_FIELDS_PENDING`; companion manuscript to `P1`; `This companion manuscript is not being posted publicly at this stage.`; not being advanced to `READY_AFTER_HUMAN_INPUT` for external posting |

## Decision Logic

- `P1` now follows a clean arXiv `source submission` route, has a final public PDF as a validated baseline, and passed repo-local validation for source-bundle compilation, figure integration, section `7` layout correction, table visibility, embedded fonts, absence of JavaScript, and consistency between the bundle-compiled PDF and the validated baseline. It is therefore `READY_AFTER_HUMAN_INPUT`.
- `P2` now has a science-preserving companion manuscript package aligned to an observational methodological evaluation, its visible author metadata and the provided ethics/data/funding/COI/PPI/AI/screening statements have been inserted literally, its scientific text is frozen pending future publication fields, and a repo-local internal review PDF has been generated without changing posting status. It is intentionally being held as `COMPANION_DRAFT` under `NOT_FOR_POSTING` with `PUBLICATION_FIELDS_PENDING`, and it is not being advanced to `READY_AFTER_HUMAN_INPUT` for external posting.

## Current Package Decisions

- `P1 / arXiv`: `READY_AFTER_HUMAN_INPUT`
- `P2 / medRxiv`: `NOT_FOR_POSTING`
