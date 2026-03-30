# Paper2 Cohort Freeze Pipeline v1

## Scope

This document defines the cohort-level executable freeze pipeline that extends the existing single-patient Paper 2 freeze into a deterministic multi-patient, multi-site, cluster-aware freeze.

This extension is:

- architecture-only;
- science-preserving;
- traceability-preserving.

It does not:

- alter the mathematical model;
- alter fitter semantics;
- alter frozen priors;
- alter threshold config semantics;
- collapse patient-level and site-level denominators silently.

## Bundle Contract

Each cohort bundle must resolve to exactly one canonical patient bundle with the following files:

- `patient_longitudinal.json`
- `qc_summary.json`
- `blocked_cases.json`
- `provenance_manifest.json`
- `raw_bundle_manifest.json`

The cohort builder accepts either:

- an input directory containing one or more such bundle directories; or
- a JSON/YAML manifest with an explicit `bundles` list.

Manifest entries may be:

- a bundle directory path; or
- a mapping with explicit file paths.

## Required Validations

Before the cohort freeze is built, the builder validates:

- no `patient_id` collisions across bundles;
- no `visit_id` collisions across bundles;
- single-site consistency per bundle when `site_id` is available;
- absence of `phi_contamination_detected=true` in raw bundle manifests;
- internal patient-id consistency across:
  - `patient_longitudinal.json`
  - `qc_summary.json`
  - `blocked_cases.json`
  - `provenance_manifest.json`

Chronology failures and incomplete adjudication are not silently ignored; they propagate into cohort-level global flags and remain visible to downstream analysis.

## Outputs

The cohort freeze emits:

- `cohort_freeze_manifest.json`
- `patient_index.csv`
- `cluster_manifest.csv`
- `cohort_adjudication_table.csv`
- `cohort_analysis_population_table.csv`
- `cohort_exclusion_log.csv`
- `cohort_denominator_summary.csv`

## Cluster Semantics

### `site_id` cluster

Primary cluster axis for cohort bootstrap at site level.

- if `site_id` is present, `cluster_id = site:<site_id>`;
- if `site_id` is missing, `cluster_id` falls back to an auditable freeze-scope-derived placeholder.

### `freeze_scope` cluster

Administrative cluster axis spanning the whole cohort freeze:

- `cluster_id = freeze_scope:<freeze_scope>`

This is traceability metadata, not external validation.

### Baseline-period cluster

Optional temporal grouping derived from baseline visit date.

Supported labels:

- `YYYY-MM` for `month`
- `YYYY-Qn` for `quarter`
- `YYYY` for `year`

This axis is optional and remains descriptive unless explicitly used later.

## Denominator Semantics

### `cohort_analysis_population_table.csv`

This table remains an eye-series-level analysis table.

To make that explicit, it carries:

- `denominator_level = eye_series`

It preserves empty strata and keeps:

- metric
- track
- regime
- horizon
- device stratum
- cycloplegia stratum
- ortho-k stratum

### `cohort_denominator_summary.csv`

This file exposes denominator levels separately for the same analysis cell:

- `eye_series_count`
- `patient_count`
- `site_cluster_count`

and their corresponding unlock-eligible subsets:

- `included_for_unlock_eye_series_count`
- `included_for_unlock_patient_count`
- `included_for_unlock_site_cluster_count`

This is the mechanism that prevents silent mixing of patient-level and site-level denominators.

## Collision Policy

### `patient_id` collision

Hard error. The cohort freeze is not built.

### `visit_id` collision

Hard error. The cohort freeze is not built.

### Multi-site bundle

Hard error when a single canonical bundle exposes more than one `site_id`.

### PHI flag

Hard error when a raw bundle manifest declares `phi_contamination_detected=true`.

## Invariants

- empty strata are emitted explicitly;
- `mixed_unharmonized` remains outside unlock fit-dependent analysis;
- `primary_D` and `sensitivity_only` remain separate;
- patient-level and site-level denominators remain separate and visible;
- `cluster_manifest.csv` always exposes auditable `cluster_id`, and `site_id` when applicable.

## Cohort Analysis Compatibility

`run_paper2_analysis` can consume the cohort freeze directly.

It supports:

- `--resampling-unit eye_series`
- `--resampling-unit patient`
- `--resampling-unit site_cluster`

Strata remain preserved during bootstrap under all supported resampling units.

## Insufficiency Warnings

When `--resampling-unit site_cluster` is used and the freeze contains fewer than two site clusters, the analysis pipeline emits an explicit interpretation warning.

That warning:

- is printed at runtime;
- is stored in `bootstrap_settings_manifest.json`;
- does not alter the scientific verdict;
- does not upgrade the cohort into external validation.

## Failure Modes

### Missing required bundle files

Hard error. The bundle is not accepted into the cohort freeze.

### Invalid manifest structure

Hard error for malformed JSON/YAML manifests or empty bundle lists.

### Cohort with zero valid bundles

Hard error. No cohort freeze is emitted.

### Cohort with chronology failure or incomplete adjudication

The cohort freeze may still be built, but the global flags stay visible and downstream analysis may refuse to run.

## Boundary

This pipeline materializes cohort-scale traceability and denominator accounting.

It does not:

- perform external validation automatically;
- settle cluster-level transportability;
- generate threshold approval;
- reinterpret the current Paper 2 scientific block.
