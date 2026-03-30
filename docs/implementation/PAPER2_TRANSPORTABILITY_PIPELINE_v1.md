# Paper2 Transportability Pipeline v1

## Purpose

This pipeline adds a research-only transportability validation layer on top of cohort freezes.

It quantifies:

- temporal variation in observed performance;
- internal-external generalizability across site clusters;
- heterogeneity by regime, horizon, track, and device stratum;
- explicit insufficiency when fold structure or evaluable test data are not strong enough for stable interpretation.

This layer does not:

- update the model;
- recalibrate the model;
- change frozen priors;
- compare against thresholds;
- approve any acceptance claim.

## Split Semantics

### Temporal holdout

Temporal folds are built from `patient_index.csv` using:

- `baseline_period` when available;
- otherwise `baseline_date`.

Folds are deterministic and persisted in `validation_split_manifest.json` and `fold_index.csv`.

### IECV by site cluster

Site-cluster folds are leave-one-site-cluster-out folds.

They remain cluster-aware and never collapse site clusters into a single pooled test cell.

### Leave-one-freeze-scope-out

If multiple `freeze_scope` values are present in a cohort freeze, the split builder can emit leave-one-freeze-scope-out folds as part of the IECV inventory.

## Denominator Semantics

Transportability outputs preserve:

- fold-level patient counts;
- fold-level site-cluster counts;
- fold-level evaluable eye-series counts.

They do not silently replace one denominator with another.

Metric tables remain cell-level summaries, while denominator provenance remains visible in:

- `fold_index.csv`
- row-level count columns in validation tables

## Insufficiency Semantics

The pipeline emits explicit insufficiency flags when:

- the fold test scope is empty;
- the fold train scope is empty;
- test evaluable eye-series are below `--min-test-eye-series`;
- IECV train scope has fewer than `--min-site-clusters`;
- a horizon is empty;
- a stratum exists in the test scope but no evaluable cells are available;
- no test data exist for a given cell;
- `mixed_unharmonized` would otherwise enter fit-dependent evaluation.

Absence of evidence is never converted into:

- zero performance;
- pass;
- transportability approval.

## Invariants

- no collapsing across site clusters;
- no collapsing across device strata;
- no collapsing of `primary_D` with `sensitivity_only`;
- `mixed_unharmonized` never enters fit-dependent performance cells;
- empty folds and empty strata remain explicit;
- no model updating, recalibration, or threshold comparison occurs in this sprint;
- outputs stay compatible with later acceptance snapshots.

## Failure Modes

### Non-cohort input

The CLI expects a cohort freeze with:

- `cohort_freeze_manifest.json`
- `patient_index.csv`

### Missing split manifest ingredients

If cohort-freeze tables required for split construction are missing, the pipeline fails rather than auto-inferring hidden folds.

### Sparse cohorts

Sparse or single-cluster cohorts are still emitted, but insufficiency warnings remain visible in:

- `validation_split_manifest.json`
- validation tables
- `transportability_report.md`

### Empty fit-dependent cells

If AL or SE validation cells are empty, the corresponding rows are still emitted and flagged.

## Outputs

- `validation_split_manifest.json`
- `fold_index.csv`
- `temporal_validation_table.csv`
- `iecv_validation_table.csv`
- `heterogeneity_summary.csv`
- `transportability_report.md`

## Boundary

This pipeline is transportability quantification and reporting only.

It is not:

- model updating;
- model selection;
- threshold unlocking;
- clinical validation for care.
