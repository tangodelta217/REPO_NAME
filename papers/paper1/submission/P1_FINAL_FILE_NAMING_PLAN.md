# P1 Final File Naming Plan

## Purpose

Freeze the final repo-side naming plan for the point5 submission package.

This plan distinguishes:

- target-neutral submission assets
- arXiv source assets
- ancillary companion assets

## Evidence Established

- The active compiled manuscript asset is `P1_v2_main.pdf`.
- The active source asset for source-package purposes is `P1_v2_main.tex`.
- No standalone figure or table upload files are frozen in the current `P1_v2` package.

## Design Decision

- Keep the repo-frozen filenames as the canonical local names.
- Allow portal-side renaming only as a thin presentation layer.
- Do not invent standalone figure/table filenames for assets that are not part of the current package.

## Frozen Local Names

### Main submission package

- `P1_v2_main.pdf`
- `P1_TITLE_PAGE.md`
- `P1_ABSTRACT.md`
- `P1_COVER_LETTER.md`
- `P1_DISCLOSURES.md`
- `P1_DATA_CODE_AVAILABILITY_DRAFT.md`
- `P1_PORTAL_UPLOAD_MAP.md`
- `P1_UPLOAD_ORDER_CHECKLIST.md`

### arXiv-facing source package

- `P1_v2_main.tex`
- `p1_v2_arxiv_manifest.json`

### ancillary companion pack

- `p1_ancillary_manifest.json`

## Optional Portal-Side Presentation Names

Use only if a journal portal prefers presentation-oriented filenames:

- `P1_VR_Main_Manuscript.pdf`
- `P1_VR_Title_Page.md`
- `P1_VR_Abstract.md`
- `P1_VR_Cover_Letter.md`
- `P1_VR_Declarations.md`
- `P1_VR_Data_Code_Availability.md`

These presentation names are optional.
They do not replace the frozen repo-local names.

## Explicit Non-Names

Do not create or freeze names for:

- standalone figure uploads
- standalone table uploads
- supplementary files not explicitly selected
- DOI/archive artifacts not yet frozen

## Speculation

- If a concrete portal rejects `.md` helper filenames, the human upload step may convert or paste those editorial inputs without changing the frozen package mapping.
