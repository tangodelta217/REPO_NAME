# P1 Final File Naming Plan

## Scope

Internal naming convention proposal for the final `Paper 1` upload package under the current `Vision Research` target.

This file proposes filename stems only.
It does not confirm that the final assets already exist.

## Naming rules

- Keep `P1` as the paper prefix in all filenames.
- Keep the paper title out of the filename body except where a short descriptive slug is useful.
- Use zero-padded numbering for figures and tables.
- Keep one naming family per asset class.
- Use the extension required by the final export workflow or portal.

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

- `P1_VR_Main_Manuscript.<manuscript-ext>`

### Title page

- `P1_VR_Title_Page.<text-ext>`

### Cover letter

- `P1_VR_Cover_Letter.<text-ext>`

### Abstract if exported separately

- `P1_VR_Abstract.<text-ext>`

Only use a separate abstract file if the portal or workflow actually requires one.

### Figures

- `P1_Fig01_Clinical_Problem_And_Scope.<figure-ext>`
- `P1_Fig02_Canonical_State_Space_Backbone.<figure-ext>`
- `P1_Fig03_Observation_And_Control_Semantics.<figure-ext>`
- `P1_Fig04_Inference_And_Counterfactual_Boundary.<figure-ext>`

### Tables

- `P1_Table01_Canonical_State_Outputs_Controls.<table-ext>`
- `P1_Table02_Frozen_Operating_Point.<table-ext>`
- `P1_Table03_Claims_Boundary_Truth_Hierarchy.<table-ext>`
- `P1_Table04_Limitations_And_Falsifiers.<table-ext>`

### Supplementary only if later committed

- `P1_Supp01_<short_slug>.<supp-ext>`
- `P1_Supp02_<short_slug>.<supp-ext>`

Do not create supplementary filenames unless actual supplementary assets are committed.

## Current status by asset class

- manuscript upload asset: `not yet assembled`
- title-page upload asset: `not yet assembled as a final upload file`
- cover-letter upload asset: `not yet assembled as a final upload file`
- figure assets: `not yet exported`
- table assets: `not yet exported`
- supplementary assets: `not committed`

## Manual check at submission portal

- If the portal enforces a filename pattern not documented locally, treat that as a manual portal check.
- If the portal rejects punctuation or uppercase letters, adapt the stems conservatively at upload time without changing the underlying asset mapping.
- Do not rename files in a way that changes figure or table numbering.

## Boundary reminder

Filename choices must remain neutral.
Do not encode validation, clinical, causal, or efficacy language into final filenames.
