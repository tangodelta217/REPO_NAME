# Paper 2 Release Bundle Spec v1

## Status

Accepted as a governed release-packaging layer for synthetic Paper 2 artifacts.

## Purpose

Convert the existing Paper 2 synthetic benchmark from a runnable experiment package into a reproducible release bundle with explicit manifests, cohort identity, release-gate lineage, and presentation posture.

This layer does not change the benchmark science, the fitter, or the dynamic core.

## Truth Hierarchy

### Evidence Established

- The benchmark is synthetic and research-only.
- Abstention-aware evaluation is a first-class outcome, not a failure to hide.
- The deterministic v1 runtime, provenance-aware observation, and set-valued inference remain the underlying engines.

### Working Hypothesis

- A governed release bundle reduces ambiguity between internal falsification artifacts and presentation-ready technical demos.
- A clean synthetic demo cohort is useful for software presentation when it is clearly separated from the stress cohort.

### Design Decision

- The release bundle has two governed artifacts:
  - `stress_test_bundle`
  - `happy_path_demo_bundle`
- `stress_test_bundle` keeps the full falsification posture:
  - recovery
  - visit ablation
  - provenance degradation
  - misspecification
  - ranking stability
- `happy_path_demo_bundle` is a technical demo artifact and only includes:
  - recovery
  - visit ablation
  - ranking stability
- Each bundle must ship its own `bundle_manifest.json`.
- Each bundle manifest must include:
  - `model_version`
  - `priors_version`
  - `release_gate_version`
  - `seeds`
  - `cohort_type`
  - `support_summary`
  - `abstention_summary`
- The top-level bundle also ships:
  - `paper2_release_bundle_manifest.json`
  - `paper2_release_bundle_summary.md`
  - `paper2_release_bundle_checksums_sha256.txt`

### Speculation

- Using these artifacts as if they were external validation.
- Treating the happy-path cohort as evidence that the model is clinically validated.

## Artifact Roles

### stress_test_bundle

Primary internal Paper 2 artifact.

Use it for:

- internal falsification
- regression benchmarking
- governance review of abstention, blocking, and misspecification behavior

Do not use it as a polished demo artifact.

### happy_path_demo_bundle

Secondary technical-demo artifact.

Use it for:

- engineering demos
- reproducibility walkthroughs
- presentation of the canonical clean path

Do not use it as external validation or clinical evidence.

## Manifest Requirements

Each bundle manifest records:

- release contract version
- producer and source context
- model version
- prior version
- release-gate version
- deterministic seed
- cohort type
- included benchmark slices
- support summary
- abstention summary
- explicit boundary warnings
- file inventory with checksums

## Cohort Separation

The happy-path demo cohort is intentionally distinct from the stress cohort.

Operational expectations:

- same-device preference
- canonical cycloplegic refraction
- no forced provenance degradation
- no forced unresolved ortho-k contamination
- no requirement that every case be `supported`, but the bundle must not depend only on blocked cases

## Boundary

- The release bundle is governed and reproducible, not clinically validated.
- The benchmark remains falsifiable and is not tuned to “look better”.
- The happy-path bundle is not a substitute for the stress bundle in internal Paper 2 review.
