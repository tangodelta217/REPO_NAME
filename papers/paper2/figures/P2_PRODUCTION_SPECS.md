# P2 Production Specs

## Purpose

Operational production specifications for the current `Paper 2` figure and table set prioritized under the `BMJ Open Ophthalmology` main-text cap.

These specs are written to let a human or design tool materialize the selected assets without ambiguity about:

- the message each piece must carry;
- the caveats each piece must keep visible;
- the artifacts that govern content;
- what is still blocked by missing local source files or human export decisions.

This file is:

- docs-only;
- editorial-only;
- science-preserving;
- aligned to the current `research-only / observational / model-conditioned` framing.

It does not:

- create images;
- recalculate any result;
- authorize new counts;
- move essential boundaries to supplementary material;
- permit causal or therapeutic-ranking drift.

## Shared P2 production assumptions

- The current main-text target set remains:
  - `Figure 2`
  - `Figure 3`
  - `Figure 4`
  - `Figure 5`
  - `Table 4`
- `Paper 2` visuals must not read as therapeutic league tables, clinical-readiness dashboards, or causal diagrams.
- Blocked, empty, not-run, and insufficient-evidence states remain part of the result surface and must stay visible.
- Several named closed-release source artifacts are referenced in repo docs but are not currently repo-visible as files. The production specs below therefore distinguish:
  - `source contract present locally`
  - `exact release artifact not visible locally`
- Missing local visibility of a closed artifact is an export blocker, not a reason to invent substitute data.

## P2 summary matrix

| item | type | staging priority | conceptual or data-derived | current repo source status | human export still needed | ready for design brief |
|---|---|---|---|---|---|---|
| `Figure 2` | `figure` | `required main-text / highest` | `hybrid conceptual plus closed-artifact-derived` | source contract present locally; exact release artifact not visible locally | `yes` | `yes` |
| `Figure 3` | `figure` | `required main-text / highest` | `data-derived from closed artifacts` | source contract present locally; exact release artifact not visible locally | `yes` | `yes` |
| `Figure 4` | `figure` | `required main-text / highest` | `data-derived from closed artifacts` | source contract present locally; exact release artifact not visible locally | `yes` | `yes` |
| `Figure 5` | `figure` | `required main-text / highest` | `data-derived from closed artifacts` | source contract present locally; exact release artifact not visible locally | `yes` | `yes` |
| `Table 4` | `table` | `required main-text / highest` | `curated manuscript table from source docs` | governing source docs visible locally | `yes` | `yes` |

## Figure 2

- Purpose: show how frozen cohort inputs become treatment-provenance episodes and then replay-eligibility gates.
- Message to reader: provenance is a scientific gate on interpretability, not a confounding solution and not a causal-adjustment layer.
- Source artifact(s): `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`; `papers/paper2/manuscript/P2_MASTER.md`; `papers/paper2/figures/P2_CAPTIONS.md`; `papers/paper2/figures/P2_FIGURE_INVENTORY.md`; named release artifact `treatment_provenance_manifest.json`.
- Manuscript section served: `Why Provenance and Exposure History Matter`; `Frozen Cohorts, Episode Construction, and Replay Eligibility`.
- Exact content blocks:
  1. `Frozen input block`: show deterministic links from freeze-level inputs such as patient longitudinal data, QC, blocked cases, provenance manifest, and raw bundle manifest.
  2. `Episode reconstruction block`: show eye-level episode construction with explicit fields carried forward.
  3. `Eligibility gate block`: show how provenance completeness, washout, contamination, and switching/adherence information determine replay eligibility.
  4. `Boundary footer`: show that provenance gating preserves research-only interpretability and does not remove confounding.
- Must-show labels:
  - `treatment_class`
  - `exposure_start`
  - `exposure_stop`
  - `adherence_status`
  - `adherence_evidence_source`
  - `switch_event`
  - `washout_status`
  - `contamination_status`
  - `provenance_completeness_flag`
  - `reason_codes`
  - `replay eligibility gate`
- Must-show caveats:
  - `Provenance is a gate, not a confounding solution`
  - `Ortho-k washout and contamination stay separate blockers`
  - `Research-only`
- Must-not-imply interpretations:
  - causal adjustment;
  - clean trial-like treatment arms;
  - adjudicated treatment effect estimation.
- Recommended layout: left-to-right 4-column flow with one row per logic stage. Use a narrow right-side or bottom strip for `blocked because...` examples. Keep the gate visually central rather than decorative.
- Caption intent: preserve the current caption's emphasis on treatment-provenance episode construction and replay-eligibility determination.
- Risk of misreading: if rendered like a patient journey or intervention workflow, reviewers may read provenance as clinical protocol rather than empirical gating logic.
- Staging priority: `required main-text / highest`.
- Conceptual or data-derived: `hybrid conceptual plus closed-artifact-derived`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `source contract and field list are present locally, but the named release artifact is not repo-visible in the current checkout`.
- Production dependencies:
  - `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
  - current `P2` caption set
- Export blockers:
  - repo-visible `treatment_provenance_manifest.json` not found;
  - final example rows or counts cannot be inserted without the frozen artifact;
  - human export and final staging path unresolved.
- Suggested filename stem: `P2_Fig02_Treatment_Provenance_And_Episode_Construction`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Figure 3

- Purpose: keep deterministic replay-window construction and explicit block reasons visible in the main empirical narrative.
- Message to reader: replay windows are a bounded consistency-audit layer with explicit eligibility states and block reasons, not a hidden preprocessing step and not a causal design.
- Source artifact(s): `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`; `papers/paper2/manuscript/P2_MASTER.md`; `papers/paper2/figures/P2_CAPTIONS.md`; named release artifacts `observed_treatment_replay_windows.csv` and `ranking_block_reasons.csv`.
- Manuscript section served: `Rebound and Discontinuation`; `Frozen Cohorts, Episode Construction, and Replay Eligibility`; `Ranking Stability as a Model-Conditioned Evidence Layer`.
- Exact content blocks:
  1. `Window selection rule`: the latest training cut that still admits the requested evaluation horizon.
  2. `Replay window schema`: patient, eye, horizon, observed treatment strategy, training cut, evaluation cut, analysis track, device stratum, cycloplegia stratum, ortho-k stratum.
  3. `Eligibility-state block`: replay-eligible and blocked statuses shown as distinct visible outcomes.
  4. `Block-reason block`: representative reason codes such as `prior_dominated_signal`, `adherence_ambiguous`, `confounding_sensitive`, and `no_evaluable_counterfactual_window`.
- Must-show labels:
  - `12m`
  - `24m`
  - `36m`
  - `training_cut`
  - `evaluation_cut`
  - `replay_eligibility_status`
  - `reason_codes`
  - `model-conditioned replay`
  - `consistency audit only`
- Must-show caveats:
  - blocked windows are part of the result surface, not zero-performance cells;
  - replay remains observational and non-causal;
  - no evaluable window must remain explicit if present.
- Must-not-imply interpretations:
  - quasi-experimental design;
  - treatment-effect estimation;
  - clean analyzable sequence after exclusions.
- Recommended layout: top ribbon for the deterministic selection rule, center matrix or swimlane for window structure by patient-eye-horizon, and right-side legend for eligibility states plus block reasons. Keep blocked windows visible inside the same panel family.
- Caption intent: preserve the current caption on deterministic replay-window construction with explicit block reasons.
- Risk of misreading: if only eligible windows are shown, the figure will overstate support; if block reasons are reduced to tiny legend text, the non-causal boundary becomes too easy to miss.
- Staging priority: `required main-text / highest`.
- Conceptual or data-derived: `data-derived from closed artifacts`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `the field contract and selection rule are present locally, but the named CSV outputs are not repo-visible in the current checkout`.
- Production dependencies:
  - `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
  - `papers/common/CROSS_PAPER_TERMINOLOGY.md`
  - current `P2` caption set
- Export blockers:
  - repo-visible `observed_treatment_replay_windows.csv` not found;
  - repo-visible `ranking_block_reasons.csv` not found;
  - final example windows or counts cannot be inserted without the frozen outputs;
  - human export and staging path unresolved.
- Suggested filename stem: `P2_Fig03_Replay_Windows_And_Block_Reasons`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Figure 4

- Purpose: display the governance-state surface under frozen cohorts without collapsing it into pass/fail language.
- Message to reader: `evaluable`, `blocked`, `empty`, `not-run`, and `insufficient-evidence` are distinct states that define where interpretation is supported and where it is not.
- Source artifact(s): `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`; `papers/paper2/manuscript/P2_MASTER.md`; `papers/paper2/figures/P2_CAPTIONS.md`; named release artifacts `paper2_acceptance_snapshot.json` and `paper2_acceptance_table.csv`.
- Manuscript section served: `Measurement Comparability and Instrumentation`; `Results Under Frozen Cohorts`.
- Exact content blocks:
  1. `Matrix axes`: use the released reporting strata, such as regime, horizon, track, and device context, according to the acceptance output actually present.
  2. `Governance-state tiles`: show each state as a categorical tile or cell family.
  3. `Legend and semantics`: define each governance state explicitly.
  4. `Threshold note callout`: keep `blocked` or `unapproved` threshold status visible as governance context, not as a missing-figure footnote.
- Must-show labels:
  - `evaluable`
  - `blocked`
  - `empty`
  - `not-run`
  - `insufficient-evidence`
  - `unapproved pending governance` if the released output carries threshold state nearby
- Must-show caveats:
  - these are semantic categories, not performance grades;
  - blocked does not mean failed efficacy;
  - absence of a clean cell is not editorial omission.
- Must-not-imply interpretations:
  - pass/fail matrix;
  - approval heatmap;
  - all strata equally supported or equally comparable.
- Recommended layout: categorical matrix heatmap with discrete legend and pattern plus color coding. Use neutral categories, not good/bad colors. If thresholds are noted, use a side callout rather than a green/red badge.
- Caption intent: preserve the caption's emphasis on governance-state summary and the prohibition on binary compression.
- Risk of misreading: if the palette reads green for `evaluable` and red for `blocked`, the figure will be overread as approval or performance.
- Staging priority: `required main-text / highest`.
- Conceptual or data-derived: `data-derived from closed artifacts`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `release-package contract is present locally, but the named governance snapshot and acceptance table are not repo-visible in the current checkout`.
- Production dependencies:
  - `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
  - current `P2` caption set
- Export blockers:
  - repo-visible `paper2_acceptance_snapshot.json` not found;
  - repo-visible `paper2_acceptance_table.csv` not found;
  - final matrix axes cannot be fixed without the actual acceptance output;
  - human export and staging path unresolved.
- Suggested filename stem: `P2_Fig04_Governance_State_Summary`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Figure 5

- Purpose: show ranking stability only as a bounded, model-conditioned evidence layer with caveats kept visually inseparable from the output.
- Message to reader: ranking stability is replay-qualified, model-conditioned, and stratum-specific; it is not a best-treatment result, not therapeutic superiority, and not comparative effectiveness.
- Source artifact(s): `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`; `papers/paper2/manuscript/P2_MASTER.md`; `papers/paper2/figures/P2_CAPTIONS.md`; named release artifacts `ranking_stability_table.csv`, `ranking_block_reasons.csv`, and `paper2_ranking_report.md`.
- Manuscript section served: `Ranking Stability as a Model-Conditioned Evidence Layer`; `Results Under Frozen Cohorts`.
- Exact content blocks:
  1. `Stratum headers`: separate `primary_D` from `sensitivity_only` and separate `same_device` from `harmonized_device`.
  2. `Visible ranking layer`: show stability output only inside supported replay-eligible windows.
  3. `Blocked and unsupported visibility`: keep blocked or unsupported strata visible in the same figure family.
  4. `Caveat channel`: show reason flags such as `prior_dominated_signal`, `confounding_sensitive`, `unsupported_counterfactual`, `adherence_ambiguous`, and `no_evaluable_counterfactual_window`.
  5. `Boundary footer`: `Model-conditioned`, `Research-only`, `Not therapeutic superiority`, and `mixed_unharmonized excluded from fit-dependent evaluable claims`.
- Must-show labels:
  - `model-conditioned`
  - `replay-eligible only`
  - `primary_D`
  - `sensitivity_only`
  - `same_device`
  - `harmonized_device`
  - `mixed_unharmonized excluded`
  - `confounding-sensitive`
  - `prior-dominated`
- Must-show caveats:
  - no global winner across the figure;
  - stability remains observational and bounded;
  - blocked or weakly supported strata remain visible rather than silently dropped.
- Must-not-imply interpretations:
  - therapeutic league table;
  - best treatment;
  - pooled superiority across strata;
  - causal treatment benefit.
- Recommended layout: use small-multiple stratum cards or a banded matrix with one row family per stratum. Keep the ranking output and the caveat channel side by side. Avoid podiums, medal colors, or a single descending list across the whole page.
- Caption intent: preserve the current caption's emphasis on ranking stability as a model-conditioned evidence layer with explicit caveat channels.
- Risk of misreading: this is the highest-risk visual in `Paper 2`; if caveats become visually secondary, the figure will read like a therapeutic leaderboard.
- Staging priority: `required main-text / highest`.
- Conceptual or data-derived: `data-derived from closed artifacts`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `the governing pipeline contract is present locally, but the named ranking outputs are not repo-visible in the current checkout`.
- Production dependencies:
  - `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
  - `papers/common/CROSS_PAPER_BOUNDARY_CHECK.md`
- Export blockers:
  - repo-visible `ranking_stability_table.csv` not found;
  - repo-visible `ranking_block_reasons.csv` not found;
  - repo-visible `paper2_ranking_report.md` not found;
  - final within-stratum ordering and blocked-row display cannot be finalized without frozen outputs;
  - human export and staging path unresolved.
- Suggested filename stem: `P2_Fig05_Model_Conditioned_Ranking_Stability`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Table 4

- Purpose: keep exclusions, non-claims, blocked thresholds, and interpretation limits visible in main text under the BMJ compression cap.
- Message to reader: the boundaries of `Paper 2` are part of the result surface, not cleanup notes to be hidden elsewhere.
- Source artifact(s): `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`; `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`; `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`; `papers/paper2/manuscript/P2_MASTER.md`; `papers/paper2/figures/P2_CAPTIONS.md`.
- Manuscript section served: `Washout and Residual Treatment Effects`; `Measurement Comparability and Instrumentation`; `Applicability and Non-Use`; `Limitations`.
- Exact content blocks:
  1. `Governance and threshold rows`: blocked or unapproved thresholds remain visible and are not treated as missing numbers.
  2. `Replay-boundary rows`: replay is observational, model-conditioned, and non-causal.
  3. `Measurement and provenance rows`: `mixed_unharmonized` exclusion, device-context restrictions, cycloplegia dependence, ortho-k washout and contamination constraints.
  4. `Interpretation-limit rows`: no therapeutic superiority, no clinical validation, no default external transportability, no threshold approval.
- Must-show labels:
  - `blocked / unapproved threshold`
  - `non-causal replay`
  - `mixed_unharmonized`
  - `washout / contamination`
  - `not clinical validation`
  - `not therapeutic superiority`
  - `not routine-care readiness`
- Must-show caveats:
  - this table is main-text by design;
  - exclusions and non-claims are scientific boundaries, not optional notes.
- Must-not-imply interpretations:
  - final approval path;
  - stronger ranking claim than the manuscript allows;
  - supplement-only limitations handling.
- Recommended layout: 4 columns. Recommended column logic is `boundary or exclusion`, `where it enters`, `what remains visible`, and `must not be inferred`. Use grouped rows by `Governance`, `Replay`, `Measurement`, and `Non-use`.
- Caption intent: preserve the caption's emphasis on known boundaries, exclusions, and non-claims.
- Risk of misreading: if compressed into footnotes or a single `limitations` paragraph, the main-text boundary of the paper becomes too easy to miss.
- Staging priority: `required main-text / highest`.
- Conceptual or data-derived: `curated manuscript table from source docs`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `governing source docs are visible locally and sufficient for the table; no new numeric extraction is required in this pass`.
- Production dependencies:
  - `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`
  - `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
- Export blockers:
  - human editorial compression to fit the final main-text layout;
  - final export format and staging path unresolved.
- Suggested filename stem: `P2_Table04_Boundaries_Exclusions_And_Non_Claims`
- Acceptable file-format options: `.docx`, `.xlsx`, `.pdf`, `.svg`, `.pptx`
- Ready for design brief: `yes`
