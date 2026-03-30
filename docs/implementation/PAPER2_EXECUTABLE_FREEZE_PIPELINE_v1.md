# Paper2 Executable Freeze Pipeline v1

## Scope

This note describes the executable freeze-level pipeline that materializes the Paper 2 pilot governance already defined in:

- `docs/research/PAPER2_PILOT_ANALYSIS_PLAN_v1.md`
- `docs/research/PAPER2_CASE_ADJUDICATION_RULES_v1.md`
- `docs/research/PAPER2_DATA_FREEZE_POLICY_v1.md`
- `docs/research/PAPER2_THRESHOLD_UNLOCK_MATRIX_v1.csv`

It is architecture-only and science-preserving:

- no equation changes;
- no prior changes;
- no threshold changes;
- no new clinical semantics.

## Inputs

Required inputs:

- `patient_longitudinal.json`
- `qc_summary.json`
- `blocked_cases.json`
- `provenance_manifest.json`
- one or more raw bundle manifests with freeze-level flags:
  - `phi_contamination_detected`
  - `chronology_failure_detected`
  - `adjudication_complete`

Typical source path:

1. build canonical artifacts from `examples/raw_pilot_bundle_example/` or a real deidentified bundle via `python -m myopia_twin.cli.build_patient_longitudinal`;
2. feed the four canonical artifacts plus raw bundle manifest(s) into `python -m myopia_twin.cli.build_paper2_freeze`.

## Outputs

The freeze builder emits:

- `adjudication_table.csv`
- `analysis_population_table.csv`
- `exclusion_log.csv`
- `freeze_manifest.json`

### `adjudication_table.csv`

One row per adjudicated entity:

- `visit`
- `eye_series`
- `horizon_cell`
- `metric_analysis_set`

Status vocabulary is fixed:

- `included_for_unlock`
- `included_descriptive_only`
- `blocked_pending_adjudication`
- `excluded_from_unlock_dataset`

### `analysis_population_table.csv`

Aggregated population table with explicit stratification by:

- metric
- analysis track
- regime `A/B/C/D`
- horizon `12m/24m/36m`
- device stratum
- cycloplegia stratum
- ortho-k stratum

Empty strata are emitted explicitly with:

- `total_count = 0`
- `empty_stratum = true`

### `exclusion_log.csv`

Subset of adjudication rows whose status is not `included_for_unlock`.

### `freeze_manifest.json`

Deterministic manifest with:

- input file paths;
- global freeze flags;
- adjudication counts;
- source bundle status;
- blocked-case summary;
- reproducibility note.

## Executable Flow

1. Load canonical patient/QC/provenance artifacts.
2. Load raw manifest(s) and derive freeze-global flags.
3. Recompute normalized patient record and current regime classification from `patient_longitudinal.json`.
4. Build horizon cells for `12m`, `24m`, and `36m`.
5. Adjudicate:
   - visits;
   - eye-series;
   - horizon cells;
   - metric-specific analysis sets.
6. Aggregate metric rows into an explicit analysis-population table.
7. Emit deterministic CSV/JSON artifacts.

## Invariants

The executable pipeline hard-enforces the following:

- `mixed_unharmonized` device history is never unlock-eligible.
- incomplete or unknown cycloplegia is outside fit-dependent unlock.
- ortho-k with incomplete or unknown washout is descriptive-only.
- ortho-k with contamination `possible`, `present`, or `unknown` is descriptive-only.
- PHI contamination excludes the case from the unlock dataset.
- chronology failure excludes the case from the unlock dataset.
- empty strata are not collapsed silently.
- `parameter_recovery_error` remains blocked pending pilot-informed synthetic replay.

## Analysis Track Mapping

Metric-specific analysis sets are emitted with fixed tracks:

- `parameter_recovery_error` -> `synthetic_replay_required`
- `AL_forecast_MAE_mm` -> `scientific`
- `SE_forecast_MAE_D` -> `scientific`
- `ranking_stability` -> `primary_D`, `sensitivity_only`
- `low_confidence_rate` -> `operational`, `scientific`

This keeps the freeze table aligned with the unlock matrix and avoids implicit population drift.

## CLI

Dry-run:

```bash
python -m myopia_twin.cli.build_paper2_freeze \
  artifacts/build_patient_longitudinal/patient_longitudinal.json \
  artifacts/build_patient_longitudinal/qc_summary.json \
  artifacts/build_patient_longitudinal/blocked_cases.json \
  artifacts/build_patient_longitudinal/provenance_manifest.json \
  --raw-manifest examples/raw_pilot_bundle_example/raw_bundle_manifest.json \
  --freeze-label smoke-freeze \
  --dry-run
```

Write outputs:

```bash
python -m myopia_twin.cli.build_paper2_freeze \
  artifacts/build_patient_longitudinal/patient_longitudinal.json \
  artifacts/build_patient_longitudinal/qc_summary.json \
  artifacts/build_patient_longitudinal/blocked_cases.json \
  artifacts/build_patient_longitudinal/provenance_manifest.json \
  --raw-manifest examples/raw_pilot_bundle_example/raw_bundle_manifest.json \
  --freeze-label smoke-freeze \
  --output-dir artifacts/paper2_freeze
```

## Failure Modes

Expected hard failures:

- missing raw manifest;
- invalid JSON in canonical or raw manifest inputs;
- canonical payload cannot be normalized;
- canonical payload cannot be reclassified;
- write failure in output directory.

Expected non-fatal scientific outcomes:

- descriptive-only status due to noncanonical cycloplegia;
- descriptive-only status due to ortho-k washout or contamination;
- descriptive-only status due to unavailable `12m/24m/36m` horizon;
- blocked `parameter_recovery_error` because replay is not yet materialized.

These non-fatal outcomes are not implementation bugs. They are the intended freeze-level encoding of the current Paper 2 governance.
