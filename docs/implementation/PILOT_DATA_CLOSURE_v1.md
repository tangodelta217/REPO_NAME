# Pilot Data Closure v1

## Purpose

Close the end-to-end semantic gaps between pilot intake, `patient_longitudinal`, loader normalization, QC, orthokeratology policy, and provenance-aware observation without changing the core dynamic model.

This note is operational, not a new scientific source of truth.

## Evidence Established

- The canonical clinical pair remains `AL + cycloplegic refraction`.
- Observation provenance must keep cycloplegia status, device lineage, session metadata, and ortho-k contamination state.
- Post-ortho-k non-native eye semantics can block structural use of `SE/K` even when `AL` remains structurally interpretable.
- `u_ENV` is context/exposure, not a therapy episode.

## Working Hypothesis

- A minimal pilot-grade bridge from treatment/adherence history into observation provenance is useful for operational gating even before richer real-world adherence capture exists.
- A minimal visit-level adverse-event context is enough to tie pilot visits to sidecar event logs without embedding a full EHR layer in the runtime contract.

## Design Decision

- `native_eye_not_recovered` and `washout_incomplete` now propagate from input history through loader normalization, ortho-k policy, observation provenance, and QC outputs.
- `cycloplegia_exception` is captured explicitly in pilot-grade visit contracts with `not_applicable / documented_exception / unknown`.
- `adverse_event_context` is intentionally minimal:
  - `status`
  - `event_ids`
- Adherence provenance is intentionally minimal:
  - `source_of_adherence`
  - `adherence_source_instrument`
- `environment_context` now carries an explicit normalization flag indicating context-only semantics, so downstream consumers do not confuse it with a therapy-equivalent control episode.

## Speculation

- Richer adherence instrumentation, detailed exception ontologies, or AE severity semantics may be needed later for real deployment.
- Automatic derivation of observation provenance from longer treatment histories beyond the current visit remains incomplete for combination and mixed-history edge cases.

## Closed Gaps

### 1. Ortho-k Recovery Flags Reach QC

- `native_eye_not_recovered` is now treated as a first-class derived quality flag.
- Pilot QC blocks canonical structural use when ortho-k recovery remains unresolved.
- The flag is visible both in visit payload quality flags and in runtime blocking reasons.

### 2. Treatment/Adherence To Provenance Bridge

- Loader normalization now carries `source_of_adherence` and `adherence_source_instrument`.
- Provenance-aware fit visits receive:
  - `adherence_state`
  - `source_of_adherence`
  - `adherence_source_instrument`
  - cycloplegia exception metadata
- The bridge remains semantic and auditable; it does not imply causal efficacy.

### 3. Explicit Cycloplegia Exception Workflow

- Pilot-grade schemas now require a `cycloplegia_exception` object.
- If refraction is noncanonical because cycloplegia is incomplete and no documented exception exists, QC raises an explicit blocking issue.
- A documented exception does not upgrade the visit to canonical status; it only prevents silent ambiguity.

### 4. Minimal Honest AE Semantics

- Visits now carry `adverse_event_context` with sidecar linkage only.
- Detailed adverse-event content remains in the dedicated AE schema and sidecar files.
- Missing AE capture is represented as `not_captured`, not imputed.

### 5. Environment Context Remains Context

- `environment_context` is preserved end-to-end for traceability.
- A normalization flag now states that it is context-only and not a therapy-equivalent signal.

## Deferred

- No richer AE ontology, severity grading, or causal attribution is added here.
- No PHI/EHR expansion is introduced.
- No full historical reconstruction of provenance from long treatment histories outside the current visit contract is added here.
- `u_ENV` remains passthrough/auditable; it is still not operationalized as an active structural therapy channel in v1 reporting or fitting.

## Operational Outcome

Pilot data can now carry a minimal but explicit chain:

`input schema -> loader normalization -> QC flags/issues -> observation provenance -> runtime support/block posture`

for the critical cases targeted in this pass:

- cycloplegia exceptions
- adherence provenance
- ortho-k unresolved recovery
- minimal AE linkage
- environment context semantics
