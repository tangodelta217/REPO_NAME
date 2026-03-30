# Paper2 Synthetic Recovery Pipeline v1

## Purpose

This pipeline materializes pilot-informed synthetic replay for `parameter_recovery_error` without treating fitted real-patient parameters as latent truth.

It exists to:

- derive a replay design envelope from adjudicated cohort freezes;
- generate synthetic cohorts from the frozen model and frozen priors;
- refit those synthetic cohorts with the current runtime;
- emit auditable recovery outputs by `regime`, `horizon`, `device_stratum`, and `track`.

It does not:

- modify thresholds;
- approve Paper 2;
- recalibrate the model;
- reinterpret observed clinical fits as ground truth.

## Replay Design Contract

`src/myopia_twin/paper2/replay_design.py` derives templates from a cohort freeze using already adjudicated, auditable patient bundles and treatment replay windows.

Required preserved fields per template:

- visit cadence and `months_from_baseline`;
- `regime`;
- `horizon_months`;
- `analysis_track`;
- `device_stratum`;
- `cycloplegia_stratum`;
- `ortho_k_stratum`;
- treatment provenance pattern;
- switching and adherence pattern;
- blocked / missingness pattern.

Required outputs:

- `replay_design_manifest.json`
- `replay_design_cells.csv`

Rules:

- only auditable cohort-freeze cases define templates;
- `mixed_unharmonized` never becomes `fit_template_eligible`;
- empty strata are emitted explicitly;
- `primary_D` and `sensitivity_only` stay separated.

## Truth-Manifest Contract

`src/myopia_twin/paper2/synthetic_replay.py` generates synthetic patients and truth manifests from replay templates.

Truth generation rules:

- latent child parameters are sampled from the frozen child parameter box only;
- observed fitted parameters from real data are never reused as truth;
- visit timing, treatment path, device metadata, cycloplegia state, ortho-k state, and blocked patterns are copied from the replay template;
- this pipeline currently adds no new measurement-noise layer.

Required outputs:

- `synthetic_truth_manifest.json`
- `synthetic_patient_index.csv`
- `synthetic_generation_log.csv`

## Recovery Analysis Contract

`src/myopia_twin/analysis/parameter_recovery.py` refits the synthetic cohort with the current harness and reports:

- case-level recovery status;
- `parameter_recovery_error`;
- aggregate summaries by `track / regime / horizon / device_stratum`;
- explicit block reasons.

Required outputs:

- `synthetic_recovery_results.csv`
- `parameter_recovery_error.csv`
- `recovery_block_reasons.csv`
- `paper2_recovery_report.md`

## Blocked-State Semantics

Blocked states remain visible and are never silently converted to `0`, `pass`, or approval.

Typical blocked reasons:

- `blocked_mixed_unharmonized`
- `blocked_no_treatment_provenance`
- `blocked_ortho_k_not_unlock_eligible`
- `blocked_no_evaluable_counterfactual_window`
- runtime fit-support blockers inherited from current regime classification

Interpretation rule:

- blocked cells are part of the scientific result because they quantify where the pilot-informed design envelope does not support fit-dependent recovery.

## Invariants

- real fitted parameters are never latent truth;
- `same_device` and `harmonized_device` always remain separated;
- `primary_D` and `sensitivity_only` always remain separated;
- `mixed_unharmonized` stays outside fit-dependent evaluable recovery cells;
- blocked and empty cells remain explicit;
- no threshold number is modified or interpreted as approved.

## Failure Modes

- cohort freeze missing or malformed required manifests;
- synthetic replay directory missing generated patient index or truth files;
- runtime fit support fails on a nominally eligible synthetic case;
- empty or blocked strata dominate a horizon;
- user interprets recovery outputs as threshold approval or as clinical validation.

When these occur, the pipeline should emit explicit blocked rows, block reasons, or fail early on missing artifacts. It must not fabricate evaluable cells.
