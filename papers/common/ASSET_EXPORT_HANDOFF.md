# Asset Export Handoff

## Purpose

Operational handoff for final figure/table export before any staging or bundle assembly.

This document is:

- docs-only;
- editorial-only;
- science-preserving;
- not a substitute for the human export step.

It does not create binaries, confirm a staging path, choose file extensions, or alter manuscript claims.

## Current repo-visible status

- authoritative staging path: not resolved from the current repo state
- repo-visible final exported figure/table assets: none found
- final export format and extension: not yet chosen by a human operator
- final figure/table staging inside `submission_bundle/`: not present for either paper

## Source documents

- `papers/paper1/figures/P1_SUBMISSION_ASSEMBLY_PLAN.md`
- `papers/paper1/figures/P1_FIGURE_TABLE_SELECTION.md`
- `papers/paper1/submission/P1_FINAL_FILE_NAMING_PLAN.md`
- `papers/paper2/figures/P2_SUBMISSION_ASSEMBLY_PLAN.md`
- `papers/paper2/figures/P2_FIGURE_TABLE_SELECTION.md`
- `papers/paper2/submission/P2_FINAL_FILE_NAMING_PLAN.md`
- `papers/common/FINAL_ASSET_STAGING_AUDIT.md`

## Human handoff sequence

1. Complete `papers/common/ASSET_STAGING_PATH_TEMPLATE.md`.
2. Export the required main-text assets listed below.
3. Record the chosen filename, extension, and staged path in the paper-specific export checklist.
4. Only after those fields are filled can Codex stage or bundle the exported assets without ambiguity.

## Required main-text assets

These are the current required export targets for the active main-text sets.

### Paper 1

| paper | figure/table number | canonical title | manuscript section served | naming stem expected | extension | current status | current-pass action |
|---|---|---|---|---|---|---|---|
| `P1` | `Fig 1` | `Conceptual framing of the clinical problem` | `Clinical problem and intended use` | `P1_Fig01_Clinical_Problem_And_Scope` | `to be chosen by human` | `missing final export` | `export now` |
| `P1` | `Fig 2` | `Canonical deterministic state-space backbone` | `Canonical state-space specification` | `P1_Fig02_Canonical_State_Space_Backbone` | `to be chosen by human` | `missing final export` | `export now` |
| `P1` | `Fig 3` | `Observation and control semantics` | `Observation and control semantics` | `P1_Fig03_Observation_And_Control_Semantics` | `to be chosen by human` | `missing final export` | `export now` |
| `P1` | `Fig 4` | `Inference boundary and counterfactual boundary` | `Inference boundary by regimes A/B/C/D`; `Counterfactual semantics as model-conditioned` | `P1_Fig04_Inference_And_Counterfactual_Boundary` | `to be chosen by human` | `missing final export` | `export now` |
| `P1` | `Table 1` | `Canonical state, observations, controls, and key parameter roles` | `Canonical state-space specification`; `Observation and control semantics` | `P1_Table01_Canonical_State_Outputs_Controls` | `to be chosen by human` | `missing final export` | `export now` |
| `P1` | `Table 2` | `Frozen population layer and reading rules` | `Population layer as frozen operating point` | `P1_Table02_Frozen_Operating_Point` | `to be chosen by human` | `missing final export` | `export now` |
| `P1` | `Table 3` | `Claims boundary for Paper 1` | `Claims permitted / claims not permitted` | `P1_Table03_Claims_Boundary_Truth_Hierarchy` | `to be chosen by human` | `missing final export` | `export now` |
| `P1` | `Table 4` | `Limitations and falsifiers of the Paper 1 framework` | `Limitations and falsifiers` | `P1_Table04_Limitations_And_Falsifiers` | `to be chosen by human` | `missing final export` | `export now` |

### Paper 2

| paper | figure/table number | canonical title | manuscript section served | naming stem expected | extension | current status | current-pass action |
|---|---|---|---|---|---|---|---|
| `P2` | `Figure 2` | `Treatment provenance and episode construction` | `Why treatment provenance matters`; `Cohort freeze and episode construction` | `P2_Fig02_Treatment_Provenance_And_Episode_Construction` | `to be chosen by human` | `missing final export` | `export now` |
| `P2` | `Figure 3` | `Observed-treatment replay windows and explicit block reasons` | `Observed-treatment replay windows` | `P2_Fig03_Replay_Windows_And_Block_Reasons` | `to be chosen by human` | `missing final export` | `export now` |
| `P2` | `Figure 4` | `Governance-state summary under frozen cohorts` | `Results under frozen cohorts`; `Sensitivity / robustness / known boundaries` | `P2_Fig04_Governance_State_Summary` | `to be chosen by human` | `missing final export` | `export now` |
| `P2` | `Figure 5` | `Ranking stability as a model-conditioned evidence layer` | `Ranking stability methodology`; `Results under frozen cohorts` | `P2_Fig05_Model_Conditioned_Ranking_Stability` | `to be chosen by human` | `missing final export` | `export now` |
| `P2` | `Table 4` | `Known boundaries, exclusions, and non-claims` | `Applicability and non-use`; `Limitations` | `P2_Table04_Boundaries_Exclusions_And_Non_Claims` | `to be chosen by human` | `missing final export` | `export now` |

## Alternates already documented

These items are documented alternates or backups.
They are not part of the current required main-text export set.

### Paper 1

No committed figure/table alternates are documented for the current `P1` pass beyond the required main-text set above.

### Paper 2

| paper | figure/table number | canonical title | manuscript section served | naming stem expected | extension | current status | current-pass action |
|---|---|---|---|---|---|---|---|
| `P2` | `Table 2` | `Analysis strata and governance-state semantics` | `Observed-treatment replay windows`; `Results under frozen cohorts` | `P2_Table02_Replay_And_Governance_Semantics` | `to be chosen by human` | `missing final export` | `hold unless a priority item fails clean assembly or the main set changes` |
| `P2` | `Figure 1` | `Study scope and frozen release flow` | `Introduction`; `Problem statement` | `P2_Fig01_Release_Backed_Package_Overview` | `to be chosen by human` | `missing final export` | `hold unless a priority item fails clean assembly or the main set changes` |
| `P2` | `Table 1` | `Intended use, intended non-use, and truth hierarchy for Paper 2` | `Applicability and non-use`; `Discussion` | `P2_Table01_Intended_Use_And_Non_Use` | `to be chosen by human` | `missing final export` | `hold unless a priority item fails clean assembly or the main set changes` |
| `P2` | `Table 3` | `Frozen empirical outputs by evidence layer` | `Results under frozen cohorts`; `Sensitivity / robustness / known boundaries` | `P2_Table03_Evidence_Layer_Separation` | `to be chosen by human` | `missing final export` | `hold unless a priority item fails clean assembly or the main set changes` |

## Not to export now

These items are documented as optional, hold, or not committed.
Do not export them in the current pass from this handoff packet.

### Paper 1

| paper | figure/table number | canonical title | manuscript section served | naming stem expected | extension | current status | current-pass action |
|---|---|---|---|---|---|---|---|
| `P1` | `n/a` | `Graphical abstract candidate` | `not assigned in the current manuscript package` | `not defined in current naming plans` | `to be chosen by human` | `missing final export` | `do not export in the current pass` |
| `P1` | `n/a` | `Highlights candidate` | `not assigned in the current manuscript package` | `not defined in current naming plans` | `to be chosen by human` | `missing final export` | `do not export in the current pass` |

`P1` backup-only material remains `none committed` in the current selection plan, so no backup-only asset row is opened here.

### Paper 2

| paper | figure/table number | canonical title | manuscript section served | naming stem expected | extension | current status | current-pass action |
|---|---|---|---|---|---|---|---|
| `P2` | `n/a` | `Synthetic recovery overview figure` | `not assigned in the current main-text set` | `not defined in current naming plans` | `to be chosen by human` | `missing final export` | `do not export in the current pass` |
| `P2` | `n/a` | `Forecast plus low-confidence summary figure` | `not assigned in the current main-text set` | `not defined in current naming plans` | `to be chosen by human` | `missing final export` | `do not export in the current pass` |
| `P2` | `n/a` | `Cohort flow and exclusion table` | `not assigned in the current main-text set` | `not defined in current naming plans` | `to be chosen by human` | `missing final export` | `do not export in the current pass` |
| `P2` | `n/a` | `Provenance completeness and replay-eligibility count table` | `not assigned in the current main-text set` | `not defined in current naming plans` | `to be chosen by human` | `missing final export` | `do not export in the current pass` |
| `P2` | `n/a` | `Reproducibility and provenance appendix table` | `not assigned in the current main-text set` | `not defined in current naming plans` | `to be chosen by human` | `missing final export` | `do not export in the current pass` |

## Guardrails

- Do not renumber figures or tables.
- Do not choose or infer file extensions in this document.
- Do not treat alternates as part of the required export set unless a human explicitly changes the selection.
- Do not use supplementary material as an overflow path.
- Do not interpret this handoff as completion of the export itself.
