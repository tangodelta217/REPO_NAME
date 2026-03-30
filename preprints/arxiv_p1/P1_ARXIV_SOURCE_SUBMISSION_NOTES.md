# P1 arXiv Source-Submission Notes

## Route

- target server: `arXiv`
- chosen route: `source submission`
- primary category: `q-bio.QM`
- optional secondary category: `q-bio.TO`
- submitter: `Mariano Millañanco`

## Upload Set

The clean upload bundle is:

- `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.tex`
- `preprints/arxiv_p1/source_bundle/figures/P1_Fig01_Clinical_Problem_And_Scope.pdf`
- `preprints/arxiv_p1/source_bundle/figures/P1_Fig02_Canonical_State_Space_Backbone.pdf`
- `preprints/arxiv_p1/source_bundle/figures/P1_Fig03A_State_vs_Observation.pdf`
- `preprints/arxiv_p1/source_bundle/figures/P1_Fig03B_Control_and_OrthoK_Branch.pdf`

No ancillary files are planned for `v1`.

The technical supplement remains outside the `v1` arXiv deposit and is reserved for a future version only.

## Repo-Local Validation

- the main `.tex` references exactly four figure files and all four exist inside `source_bundle/figures/`
- the `.tex` does not depend on repo paths outside `source_bundle/`
- the bundle compiles successfully from within `source_bundle/` using `xelatex -interaction=nonstopmode -halt-on-error P1_arxiv_v1.tex`
- the compiled-from-bundle PDF is consistent with the validated local baseline at `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
- consistency was verified by:
  - same normalized extracted-text SHA-256: `537ab4ee07a3adc1e15ce32fb1e9ff309113f1cae966002ca2aff08b47d2417d`
  - same page count: `15`
  - same PDF metadata profile (`Creator`, `Producer`, page size, `JavaScript: no`)
  - file-size drift across clean compile passes is acceptable when the normalized extracted text and page count remain unchanged

## Cleanliness Rules

- keep only files required for compilation in `source_bundle/`
- do not include backup files, review PDFs, markdown notes, journal packaging files, or unused assets
- keep `Table 1A`, `Table 1B`, and `Table 2-4` inside the compiled manuscript rather than as separate upload files
- keep `Fig. 1`, `Fig. 2`, `Figure 3A`, and `Figure 3B` only because the main `.tex` references them directly
- keep `Figure 4` as a native main-text table rather than as a standalone graphic asset

## Human Blockers

- final arXiv deposit by `Mariano Millañanco`
- possible endorsement or account-side category clearance if arXiv requires it for the active account/category path

## Current Decision

`READY_AFTER_HUMAN_INPUT`
