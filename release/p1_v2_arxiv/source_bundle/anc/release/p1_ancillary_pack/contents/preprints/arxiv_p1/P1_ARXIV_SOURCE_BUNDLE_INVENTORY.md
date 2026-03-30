# P1 arXiv Source Bundle Inventory

## Bundle Root

`preprints/arxiv_p1/source_bundle/`

## Included Files

| file | role | required for compile | referenced by main `.tex` |
|---|---|---|---|
| `P1_arxiv_v1.tex` | main arXiv manuscript source | `yes` | `yes` |
| `figures/P1_Fig01_Clinical_Problem_And_Scope.pdf` | `Fig. 1` | `yes` | `yes` |
| `figures/P1_Fig02_Canonical_State_Space_Backbone.pdf` | `Fig. 2` | `yes` | `yes` |
| `figures/P1_Fig03A_State_vs_Observation.pdf` | `Figure 3A` | `yes` | `yes` |
| `figures/P1_Fig03B_Control_and_OrthoK_Branch.pdf` | `Figure 3B` | `yes` | `yes` |

## Excluded by Design

- compiled PDF artifacts
- `.aux`, `.log`, `.out`, and other build by-products
- review PDFs
- markdown notes and readiness docs
- technical supplement
- journal-specific packaging files
- standalone `Fig. 4` asset files, because `Figure 4` is now rendered as a native table inside `P1_arxiv_v1.tex`
- unused figures, tables, backups, or templates

## Validation Notes

- all figure references in `P1_arxiv_v1.tex` are relative to `source_bundle/`
- no missing figure files were detected
- no external bundle dependencies were detected
- local compilation from `source_bundle/` succeeded

## Decision

This bundle is clean and self-contained for arXiv source submission.
