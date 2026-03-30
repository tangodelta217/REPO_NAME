# P1 v2 Asset Inventory

## Purpose

Track the assets required by the `P1_v2` manuscript bootstrap.

This inventory is manuscript-facing.
It does not replace the governed ancillary pack or figure/table plan.

## Master Source

- `papers/paper1/p1_v2/P1_v2_main.tex`

## Section Source Files

Required:

- `papers/paper1/p1_v2/sections/01_abstract.tex`
- `papers/paper1/p1_v2/sections/02_introduction_scope.tex`
- `papers/paper1/p1_v2/sections/03_canonical_state_space.tex`
- `papers/paper1/p1_v2/sections/04_observation_treatment_semantics.tex`
- `papers/paper1/p1_v2/sections/05_inferential_boundary.tex`
- `papers/paper1/p1_v2/sections/06_scenarios_multimodal_boundary.tex`
- `papers/paper1/p1_v2/sections/07_falsifiability_limitations.tex`
- `papers/paper1/p1_v2/sections/08_discussion.tex`
- `papers/paper1/p1_v2/sections/09_software_companion.tex`

## Figure Assets

| asset_id | status | intended placement | source |
|---|---|---|---|
| `P1_v2_Fig01_Backbone_Model` | `required_ready` | main text | `figures/p1_v2/P1_v2_Fig01_Backbone_Model.svg` |
| `P1_v2_Fig02_Observation_Provenance_Control` | `required_ready` | main text | `figures/p1_v2/P1_v2_Fig02_Observation_Provenance_Control.svg` |
| `P1_v2_Fig03_Regimes_And_Inferential_Boundary` | `required_ready` | main text | `figures/p1_v2/P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg` |
| `P1_v2_Fig04_Companion_Artifact_Surface` | `optional_ready` | main text or appendix | `figures/p1_v2/P1_v2_Fig04_Companion_Artifact_Surface.svg` |
| `P1_v2_Fig00_Clinical_Problem_And_Scope` | `pending_not_generated` | optional main text | pending per `P1_FIGURE_TABLE_PLAN_v2.md` |

## Table Assets

| asset_id | status | intended placement | source |
|---|---|---|---|
| `P1_v2_Table01_Truth_Hierarchy_Claims_Boundary` | `required_ready` | main text | `figures/p1_v2/P1_v2_Table01_Truth_Hierarchy_Claims_Boundary.md` |
| `P1_v2_Table02_Limitations_And_Falsifiers` | `required_ready` | main text | `figures/p1_v2/P1_v2_Table02_Limitations_And_Falsifiers.md` |
| `P1_v2_Table03_Artifact_Aware_NonClaims_Enforcement` | `optional_ready` | main text or appendix | `figures/p1_v2/P1_v2_Table03_Artifact_Aware_NonClaims_Enforcement.md` |
| `P1_v2_Table04_Frozen_Operating_Point_Summary` | `pending_not_generated` | appendix or ancillary reference | pending per `P1_FIGURE_TABLE_PLAN_v2.md` |

## Appendix Assets

| asset_id | status | source |
|---|---|---|
| `P1_PROOF_APPENDIX_v1` | `required_ready` | `docs/research/P1_PROOF_APPENDIX_v1.md` |
| `P1_PROOF_APPENDIX_v1_tex` | `required_ready` | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` |

## Companion / Governance Assets

| asset_id | status | source |
|---|---|---|
| `P1_ARTIFACT_PACK_v1` | `required_ready` | `docs/research/P1_ARTIFACT_PACK_v1.md` |
| `P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1` | `required_ready` | `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md` |
| `P1_SOFTWARE_COMPANION_STATEMENT_v1` | `required_ready` | `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md` |
| `CREDIBILITY_EVIDENCE_PACK_v1` | `required_ready` | `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md` |

## Boundary

This inventory does not authorize:

- replacement of main-text science by governance prose
- validation plots
- clinical-readiness positioning
- DOI, license, or public-URL claims

