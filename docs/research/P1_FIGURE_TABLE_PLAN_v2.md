# P1 Figure/Table Plan v2

## Purpose

Freeze the active publication-ready figure/table set for `P1_v2`.

Builder:

- `scripts/generate_p1_figures.py`

Output directory:

- `figures/p1_v2/`

Inventory artifact:

- `figures/p1_v2/P1_v2_inventory.json`

## Evidence Established

- The active frozen set is `4` figures and `3` tables.
- The figures are vector journal-upload assets.
- The tables are manuscript-facing tables with synchronized source files in `figures/p1_v2/`.

## Design Decision

- Keep `Fig 1-4` as the journal-upload figure set.
- Keep `Table 1-3` as the active manuscript-facing table set.
- Do not create a fourth table or a scope-setting `Fig 00` just for symmetry.

## Frozen Asset Set

### Figures

| asset_id | role | surface role |
|---|---|---|
| `P1_v2_Fig01_Backbone_Model` | canonical deterministic backbone | `journal_upload_figure_asset` |
| `P1_v2_Fig02_Observation_Provenance_Control` | observation, provenance, and control semantics | `journal_upload_figure_asset` |
| `P1_v2_Fig03_Regimes_And_Inferential_Boundary` | regime-dependent inferential boundary | `journal_upload_figure_asset` |
| `P1_v2_Fig04_Companion_And_Availability_Boundary` | governed companion and availability boundary | `journal_upload_figure_asset` |

### Tables

| asset_id | role | surface role |
|---|---|---|
| `P1_v2_Table01_Truth_Hierarchy_Claims_Boundary` | truth hierarchy / claim boundary | `manuscript_embedded_table_source` |
| `P1_v2_Table02_Limitations_And_Falsifiers` | scientific falsifiers / limitations | `manuscript_embedded_table_source` |
| `P1_v2_Table03_Availability_And_Companion_Boundary` | availability / companion posture | `manuscript_embedded_table_source` |

## Repo-Only Nonselected Items

- `P1_v2_Fig00_Clinical_Problem_And_Scope`
- `P1_v2_Table04_Frozen_Operating_Point_Summary`

These remain outside the point6 visual freeze.

## Reading Rules

- keep all figures conceptual and non-empirical
- keep `Fig 4` companion-facing rather than result-like
- keep `Table 1` about truth hierarchy, not file-level provenance
- keep `Table 2` about scientific falsifiers, not internal blocker labels
- keep `Table 3` about availability/companion posture, not raw repo inventory
