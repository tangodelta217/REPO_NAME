# Pilot Raw-To-Canonical Pipeline v1

## Purpose

This document freezes the operational pipeline that converts a deidentified raw pilot bundle into:

- `patient_longitudinal.json`
- `qc_summary.json`
- `blocked_cases.json`
- `provenance_manifest.json`

without changing:

- the deterministic v1 equations;
- the constrained fitter;
- the reporting contract for fit and counterfactual outputs.

## Scope

The pipeline is implemented in:

- `src/myopia_twin/io/pilot_transform.py`
- `src/myopia_twin/io/pilot_bundle_builder.py`
- `src/myopia_twin/cli/build_patient_longitudinal.py`

It sits upstream of:

- `src/myopia_twin/cli/fit_patient.py`
- `src/myopia_twin/cli/report_patient.py`

## Truth Labels

### Evidence Established

- `pilot_visit.schema.json` is the raw visit contract;
- `patient_longitudinal.schema.json` is the canonical patient contract used by the current loader, regime classifier, fitter, and reports;
- canonical C/D support remains blocked when cycloplegia closure, critical device provenance, or orthokeratology washout/contamination closure fail.

### Working Hypothesis

- a bundle-level build step reduces manual transcription drift and makes pre-pilot QC/provenance auditable before fit/report generation.

### Design Decision

- raw visit QC results remain visible in separate JSON artifacts rather than being squeezed into `patient_longitudinal`;
- the canonical patient payload preserves the existing fitter/reporting semantics and does not add new top-level fields to the clinical schema;
- missing `quality_flags` serialization in raw visits is treated as a QC finding in `qc_summary.json`, not as a schema mutation of `patient_longitudinal.json`.

### Speculation

- any attempt to treat the builder as a clinical decision engine;
- any attempt to reinterpret passive environmental metadata as an operationalized `u_ENV` channel.

## Expected Bundle Layout

Required:

- `subject_profiles.json` or `subject_profile.json`
- `visits/*.json`

Optional:

- `device_metadata/*.json`
- `adverse_events/*.json`
- `deviations/*.json`
- `deviations/*.csv`

## Subject Profile Contract

The builder requires a subject profile because `patient_longitudinal` needs patient-level fields that are not present in `pilot_visit`:

- `study_subject_id`
- `patient_id` or fallback to `study_subject_id`
- `sex` with fallback `unknown`
- `parental_myopia_count`
- optional `date_of_birth`
- optional `ethnicity_bucket`

The example bundle is:

- `examples/raw_pilot_bundle_example/`

## Transformation Rules

### Visit-Level Field Mapping

- `visit_date -> visit_date`
- `environment_context -> environment_context`
- `refraction_context.{refraction_class, cycloplegia_status, canonical_deviation_reason} -> refraction_context`
- `device_session_context -> device_session_context`
- `device_metadata -> device_metadata`
- `treatment_context.ortho_k_status -> ortho_k_status`
- `treatment_context.current_treatment_class -> treatment.class`
- `treatment_context.adherence_band -> treatment.adherence_band`, except `not_applicable`, which is omitted from the canonical payload
- `eyes[*].spherical_equivalent_D -> eyes[*].spherical_equivalent_cycloplegic_D`

### Cycloplegia Mapping

- `complete -> true`
- `partial -> false`
- `none -> false`
- `unknown -> null`

This mapping is explicit and does not override the preserved visit-level `refraction_context`.

## QC And Blocking Semantics

Per raw visit, the builder runs `evaluate_pilot_visit_qc()` and serializes:

- declared quality flags;
- derived quality flags;
- blocking quality flags;
- nonblocking quality flags;
- missing required quality flags;
- blocking and nonblocking issue codes;
- matched AE IDs and deviation IDs by visit.

The builder does not change the gating logic. Downstream canonical C/D blocking still comes from the current runtime semantics:

- incomplete cycloplegia;
- noncanonical refraction;
- incomplete washout;
- orthokeratology optical contamination;
- mixed device without harmonization;
- missing critical instrument provenance.

## Output Artifacts

### `patient_longitudinal.json`

Canonical patient payload ready for:

- `fit_patient.py`
- `report_patient.py`
- `load_patient_record()`

### `qc_summary.json`

Bundle-level QC report containing:

- visit-by-visit QC status;
- explicit blocking/nonblocking quality flag serialization;
- schema validation report for the built patient payload;
- regime classification preview;
- summary counts.

### `blocked_cases.json`

Focused report containing:

- visits blocked at raw QC level;
- eyes unsupported for individual fit after canonical build and regime classification;
- explicit unsupported reasons.

### `provenance_manifest.json`

Traceability manifest containing:

- bundle root;
- files consumed;
- selected subject and patient IDs;
- counts for visits, AEs, deviations, and device inventory records;
- device inventory cross-check summary;
- schema paths and builder modules used.

## CLI

Build and write artifacts:

```bash
python -m myopia_twin.cli.build_patient_longitudinal \
  examples/raw_pilot_bundle_example \
  --output-dir /tmp/raw_to_canonical_demo
```

Dry-run without writing:

```bash
python -m myopia_twin.cli.build_patient_longitudinal \
  examples/raw_pilot_bundle_example \
  --patient-id demo-raw-001 \
  --dry-run
```

## Non-Goals

- no fitter changes;
- no report contract changes;
- no new thresholds;
- no environmental control activation;
- no PHI handling beyond deidentified bundle assumptions.

## Related Documents

- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/PILOT_CRF_v1.md`
- `docs/implementation/CLINICAL_INPUT_BRIDGE.md`
