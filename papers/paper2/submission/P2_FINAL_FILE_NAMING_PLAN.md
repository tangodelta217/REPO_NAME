# P2 Final File Naming Plan

## Scope

Internal naming convention proposal for the final `Paper 2` upload package under the current `BMJ Open Ophthalmology` target.

This file proposes filename stems only.
It does not confirm that the final assets already exist.

## Naming rules

- Keep `P2` as the paper prefix in all filenames.
- Keep the filename body descriptive but neutral.
- Use zero-padded numbering for figures and tables.
- Keep one naming family per asset class.
- Use the extension required by the final export workflow or portal.
- Preserve the current main-text set numbering if the recommended `5-item` lock remains unchanged.

## Extension placeholders

Use one of these placeholder patterns until the actual export format is confirmed:

- `<manuscript-ext>`
- `<text-ext>`
- `<figure-ext>`
- `<table-ext>`
- `<supp-ext>`

Examples:

- `docx`, `pdf`, `tex` only if that export is actually chosen
- do not hard-code an extension in this plan before the export workflow is confirmed

## Proposed filename stems

### Main manuscript

- `P2_BMJO_Main_Manuscript.<manuscript-ext>`

### Title page

- `P2_BMJO_Title_Page.<text-ext>`

### Cover letter

- `P2_BMJO_Cover_Letter.<text-ext>`

### Structured abstract if exported separately

- `P2_BMJO_Structured_Abstract.<text-ext>`

Only use a separate abstract file if the portal or workflow actually requires one.

### Main-text figures under the current recommended lock

- `P2_Fig02_Treatment_Provenance_And_Episode_Construction.<figure-ext>`
- `P2_Fig03_Replay_Windows_And_Block_Reasons.<figure-ext>`
- `P2_Fig04_Governance_State_Summary.<figure-ext>`
- `P2_Fig05_Model_Conditioned_Ranking_Stability.<figure-ext>`

### Main-text table under the current recommended lock

- `P2_Table04_Boundaries_Exclusions_And_Non_Claims.<table-ext>`

### Alternates only if the current 5-item set changes

- `P2_Fig01_Release_Backed_Package_Overview.<figure-ext>`
- `P2_Table01_Intended_Use_And_Non_Use.<table-ext>`
- `P2_Table02_Replay_And_Governance_Semantics.<table-ext>`
- `P2_Table03_Evidence_Layer_Separation.<table-ext>`

Only prepare alternate filenames if an actual alternate asset is exported.

### Supplementary only if later committed

- `P2_Supp01_<short_slug>.<supp-ext>`
- `P2_Supp02_<short_slug>.<supp-ext>`

Do not create supplementary filenames unless actual supplementary assets are committed.

## Current status by asset class

- manuscript upload asset: `not yet assembled`
- title-page upload asset: `not yet assembled as a final upload file`
- cover-letter upload asset: `not yet assembled as a final upload file`
- structured-abstract upload asset: `not separately assembled`
- main-text figure assets: `not yet exported`
- main-text table assets: `not yet exported`
- supplementary assets: `not committed`

## Manual check at submission portal

- If the portal enforces a filename pattern not documented locally, treat that as a manual portal check.
- If the portal rejects punctuation or uppercase letters, adapt the stems conservatively at upload time without changing the underlying asset mapping.
- If the final main-text set changes, keep numbering aligned with the actual selected items and do not silently renumber exported files.

## Boundary reminder

Filename choices must remain neutral.
Do not encode causal, comparative-effectiveness, superiority, approval, or readiness language into final filenames.
