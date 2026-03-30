# Paper2 Ranking Evidence Pipeline v1

## Purpose

This pipeline materializes a governance-only evidence layer for `ranking_stability` on cohort freezes.

It exists to answer a limited question:

- when is a model-conditioned ranking output scientifically interpretable enough to remain visible in Paper 2 governance artifacts?

It does not:

- validate causal treatment effects;
- update the model;
- recalibrate the fitter;
- approve any threshold;
- convert counterfactual outputs into clinical efficacy claims.

## Treatment Provenance Contract

Inputs come from a cohort freeze with deterministic links to:

- `patient_longitudinal.json`
- `qc_summary.json`
- `blocked_cases.json`
- `provenance_manifest.json`
- `raw_bundle_manifest.json`

Treatment provenance is reconstructed per eye-series into explicit episodes with:

- `treatment_class`
- `exposure_start`
- `exposure_stop`
- `adherence_status`
- `adherence_evidence_source`
- `switch_event`
- `washout_status`
- `contamination_status`
- `provenance_completeness_flag`
- auditable `reason_codes`

`provenance_completeness_flag` is conservative. Missing adherence evidence, unknown active-treatment adherence, unknown treatment class, or unresolved episode start metadata keep the eye-series out of replay-eligible fit-dependent windows.

Ortho-k washout and contamination remain visible as separate science blockers and are not collapsed into generic provenance missingness.

## Replay Window Semantics

Replay windows are emitted per:

- patient
- eye
- horizon `12m / 24m / 36m`

Each window keeps explicit:

- `replay_window_id`
- `observed_treatment_strategy`
- `training_cut`
- `evaluation_cut`
- `switch_pattern`
- `adherence_pattern`
- `analysis_track`
- `device_stratum`
- `cycloplegia_stratum`
- `ortho_k_stratum`
- `replay_eligibility_status`
- `reason_codes`

Windows are deterministic:

- the chosen window for a given eye/horizon is the latest training cut that still has the requested evaluation horizon available;
- if no such evaluation cut exists, `blocked_no_evaluable_counterfactual_window` is emitted explicitly.

Observed-treatment replay is model-conditioned:

- fit at `training_cut`;
- replay the observed treatment path to `evaluation_cut` using the current deterministic runtime;
- fit again at `evaluation_cut`;
- compare counterfactual ranking orders between replayed and evaluation-fitted states.

This is a consistency audit, not causal validation.

## Blocked-State Semantics

`replay_eligibility_status` may be:

- `replay_eligible`
- `blocked_not_supported_by_design`
- `blocked_no_treatment_provenance`
- `blocked_no_evaluable_counterfactual_window`
- `blocked_cycloplegia_not_canonical`
- `blocked_mixed_unharmonized`
- `blocked_ortho_k_not_unlock_eligible`
- `blocked_training_fit_unsupported`
- `blocked_evaluation_fit_unsupported`

`ranking_block_reasons.csv` is exhaustive.

It keeps, per window:

- `unsupported_counterfactual`
- `prior_dominated_signal`
- `adherence_ambiguous`
- `insufficient_switching_information`
- `confounding_sensitive`
- `no_evaluable_counterfactual_window`

None of these are hidden or converted into zero-performance cells.

## Invariants

- `ranking_stability` is always labeled model-conditioned and research-only.
- `primary_D` and `sensitivity_only` are never collapsed.
- `same_device` and `harmonized_device` are never aggregated into one verdict.
- `mixed_unharmonized` never enters fit-dependent evaluable cells.
- `no_evaluable_counterfactual_window` is emitted explicitly.
- `unsupported_counterfactual`, `prior_dominated_signal`, and `confounding_sensitive` remain visible in CSV and markdown outputs.
- no threshold value is modified, compared, approved, or unlocked by this pipeline.

## Outputs

`run_paper2_ranking.py` emits:

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`

The report must remain explicit about:

- research-only status;
- unapproved status;
- non-causal interpretation;
- blocked and insufficient windows.

## Failure Modes

- Missing cohort freeze files: hard failure.
- PHI or chronology failures: already blocked upstream in freeze construction; this pipeline assumes freeze-level integrity.
- No evaluable replay windows: outputs still emit explicit blocked rows; this is not treated as zero ranking stability.
- Prior-dominated or weakly identified D fits: outputs remain visible with warning flags rather than being silently promoted into primary evidence.
- Ortho-k contamination or incomplete washout: window stays out of replay-eligible fit-dependent interpretation.
- Missing treatment provenance: window is blocked specifically as provenance-incomplete, not as generic unsupported fit.
