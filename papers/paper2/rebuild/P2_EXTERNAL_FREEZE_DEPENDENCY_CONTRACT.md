# P2 External Freeze Dependency Contract

## Scope

This note reverse-engineers the exact external dependency contract for recovering the missing Paper 2 frozen public-release artifacts.

It is repo-first and code-first.

It does not:

- rebuild the manuscript;
- polish the PDF;
- invent missing outputs;
- treat internal notes as substitute evidence.

## Binary Conclusion

A real public preprint is technically feasible only if the missing external freeze and bundle roots can be recovered in a contract-valid form.

If those roots cannot be recovered, Paper 2 remains blocked for genuine public preprint release.

## Short Changelog

1. Inspected the Paper 2 release, acceptance-snapshot, ranking, analysis, synthetic-recovery, freeze, and cohort-freeze CLIs and supporting modules.
2. Mapped each missing artifact to its direct generator and upstream dependency chain.
3. Reconstructed the smallest complete external input contract and the release critical path.

## Evidence Base

Inspected directly:

- `src/myopia_twin/cli/freeze_paper2_release.py`
- `src/myopia_twin/paper2/release_builder.py`
- `src/myopia_twin/cli/build_paper2_threshold_note.py`
- `src/myopia_twin/paper2/acceptance_snapshot.py`
- `src/myopia_twin/cli/run_paper2_ranking.py`
- `src/myopia_twin/cli/run_paper2_analysis.py`
- `src/myopia_twin/cli/run_paper2_synthetic_recovery.py`
- `src/myopia_twin/cli/assemble_paper2_acceptance_input.py`
- `src/myopia_twin/paper2/acceptance_input_assembler.py`
- `src/myopia_twin/cli/build_paper2_freeze.py`
- `src/myopia_twin/cli/build_paper2_cohort_freeze.py`
- `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`
- `docs/implementation/PAPER2_ACCEPTANCE_SNAPSHOT_PIPELINE_v1.md`
- `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
- `docs/implementation/PAPER2_EXECUTABLE_FREEZE_PIPELINE_v1.md`
- `docs/implementation/PAPER2_COHORT_FREEZE_PIPELINE_v1.md`
- `src/myopia_twin/paper2/schemas/bundles/*.json`

## No Hidden Environment Contract Found

No producer CLI inspected here requires a repo-defined environment variable for Paper 2 release generation.

Observed environment handling is test-only:

- tests add `PYTHONPATH` so subprocess CLIs can import `src/`;
- the production CLIs themselves declare explicit filesystem arguments instead.

## Inferred Placeholder Roots

The following root names are inferred placeholders for the external handoff. They are not repo-confirmed path facts.

- `<external_freeze_dir>`
- `<external_cohort_freeze_dir>`
- `<external_analysis_bundle_dir>`
- `<external_ranking_bundle_dir>`
- `<external_synthetic_recovery_bundle_dir>`
- `<external_collection_root>`
- `<external_release_dir>`
- `<external_canonical_bundle_root_or_manifest>`

## Exact Generator Chain

### 1. Ranking bundle

Direct generator:

- `python -m myopia_twin.cli.run_paper2_ranking <external_cohort_freeze_dir> --output-dir <external_ranking_bundle_dir> [--min-replay-windows N]`

Required root:

- `<external_cohort_freeze_dir>`

Required files under that root:

- `cohort_freeze_manifest.json`
- `cluster_manifest.csv`

Upstream dependency implied by the cohort-freeze contract:

- canonical patient-bundle inputs resolving per bundle to:
  - `patient_longitudinal.json`
  - `qc_summary.json`
  - `blocked_cases.json`
  - `provenance_manifest.json`
  - `raw_bundle_manifest.json`

Outputs from this generator:

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`
- `artifact_bundle_provenance.json`

### 2. Synthetic-recovery bundle

Direct generator:

- `python -m myopia_twin.cli.run_paper2_synthetic_recovery <external_cohort_freeze_dir> --output-dir <external_synthetic_recovery_bundle_dir> [--replicates N] [--seed N]`

Required root:

- `<external_cohort_freeze_dir>`

Required file under that root:

- `cohort_freeze_manifest.json`

Outputs from this generator:

- `replay_design_manifest.json`
- `synthetic_truth_manifest.json`
- `synthetic_recovery_results.csv`
- `parameter_recovery_error.csv`
- `recovery_block_reasons.csv`
- `paper2_recovery_report.md`
- `artifact_bundle_provenance.json`

### 3. Analysis bundle

Direct generator:

- `python -m myopia_twin.cli.run_paper2_analysis <external_freeze_dir_or_external_cohort_freeze_dir> --output-dir <external_analysis_bundle_dir> [--seed N] [--bootstrap-replicates N] [--resampling-unit eye_series|patient|site_cluster] [--beta-c-library ...] [--sigma-axial-length-mm ...] [--sigma-spherical-equivalent-D ...] [--coarse-grid-points N] [--refine-grid-points N]`

Required root:

- `<external_freeze_dir_or_external_cohort_freeze_dir>`

Accepted direct manifests:

- `freeze_manifest.json`, or
- `cohort_freeze_manifest.json`

Additional cohort-mode file:

- `patient_index.csv`

Optional but consumed when present:

- `cluster_manifest.csv`

Outputs from this generator:

- `bootstrap_settings_manifest.json`
- `profile_likelihood_settings_manifest.json`
- `al_forecast_metrics.csv`
- `se_forecast_metrics.csv`
- `low_confidence_summary.csv`
- `identifiability_summary.csv`
- `artifact_bundle_provenance.json`

### 4. Acceptance-input collection root

Direct generator:

- `python -m myopia_twin.cli.assemble_paper2_acceptance_input --analysis-bundle <external_analysis_bundle_dir> --ranking-bundle <external_ranking_bundle_dir> --synthetic-recovery-bundle <external_synthetic_recovery_bundle_dir> --output-root <external_collection_root>`

Required roots:

- `<external_analysis_bundle_dir>`
- `<external_ranking_bundle_dir>`
- `<external_synthetic_recovery_bundle_dir>`

Required outputs of this assembler:

- `paper2_acceptance_input_manifest.json`
- `paper2_acceptance_lineage_manifest.json`

The assembler validates:

- each bundle root;
- each bundle's `artifact_bundle_provenance.json`;
- required bundle outputs from the externalized bundle contracts;
- source-revision coherence when available.

### 5. Governance snapshot outputs

Direct generator:

- `python -m myopia_twin.cli.build_paper2_threshold_note <external_freeze_dir> <external_collection_root> [--config-path config/paper2_acceptance_v1.json] [--output-dir <external_collection_root>]`

Required roots:

- `<external_freeze_dir>`
- `<external_collection_root>`

Required direct files under `<external_freeze_dir>`:

- `freeze_manifest.json`
- `adjudication_table.csv`
- `analysis_population_table.csv`
- `exclusion_log.csv`

Required bundle surfaces under `<external_collection_root>`:

- `analysis_bundle/`
- `ranking_bundle/`
- `synthetic_recovery_bundle/`

Required bundle artifacts consumed through that root:

- analysis bundle:
  - `bootstrap_settings_manifest.json`
  - `profile_likelihood_settings_manifest.json`
  - `al_forecast_metrics.csv`
  - `se_forecast_metrics.csv`
  - `low_confidence_summary.csv`
  - `identifiability_summary.csv`
- ranking bundle:
  - `ranking_stability_table.csv`
  - `ranking_block_reasons.csv`
  - `treatment_provenance_manifest.json`
- synthetic recovery bundle:
  - `parameter_recovery_error.csv`
  - `synthetic_recovery_results.csv`
  - `recovery_block_reasons.csv`
  - `replay_design_manifest.json`
  - `synthetic_truth_manifest.json`

Repo-visible config:

- default `config/paper2_acceptance_v1.json`

Outputs from this generator:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

### 6. Final release package

Direct generator:

- `python -m myopia_twin.cli.freeze_paper2_release --collection-root <external_collection_root> --output-release-dir <external_release_dir>`

Required root:

- `<external_collection_root>`

Required direct files under `<external_collection_root>`:

- `paper2_acceptance_input_manifest.json`
- `paper2_acceptance_lineage_manifest.json`
- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

Required bundle roots under `<external_collection_root>`:

- `analysis_bundle/`
- `ranking_bundle/`
- `synthetic_recovery_bundle/`

Outputs from this generator:

- `paper2_release_manifest.json`
- `paper2_release_checksums_sha256.txt`
- copied collection manifests
- copied governance outputs
- copied validated bundle contents
- copied schema inventory

## Required Root Shapes

### Expected `<external_freeze_dir>` shape

```text
<external_freeze_dir>/
  freeze_manifest.json
  adjudication_table.csv
  analysis_population_table.csv
  exclusion_log.csv
```

How it is normally built:

- `python -m myopia_twin.cli.build_paper2_freeze ... --output-dir <external_freeze_dir>`

Required upstream source surface:

- canonical patient artifacts:
  - `patient_longitudinal.json`
  - `qc_summary.json`
  - `blocked_cases.json`
  - `provenance_manifest.json`
- one or more raw bundle manifests:
  - `raw_bundle_manifest.json`

Input class:

- canonical artifacts: likely generated and institutionally controlled
- raw bundle manifests: likely internal-only or controlled-access
- freeze dir itself: generated

### Expected `<external_cohort_freeze_dir>` shape

```text
<external_cohort_freeze_dir>/
  cohort_freeze_manifest.json
  patient_index.csv
  cluster_manifest.csv
  cohort_adjudication_table.csv
  cohort_analysis_population_table.csv
  cohort_exclusion_log.csv
  cohort_denominator_summary.csv
```

How it is normally built:

- `python -m myopia_twin.cli.build_paper2_cohort_freeze --input-dir <external_canonical_bundle_root_or_manifest> --output-dir <external_cohort_freeze_dir>`
- or
- `python -m myopia_twin.cli.build_paper2_cohort_freeze --manifest-path <external_bundle_manifest> --output-dir <external_cohort_freeze_dir>`

Required upstream source surface:

- one or more canonical bundle directories, each resolving to:
  - `patient_longitudinal.json`
  - `qc_summary.json`
  - `blocked_cases.json`
  - `provenance_manifest.json`
  - `raw_bundle_manifest.json`

Input class:

- canonical bundle collection: likely internal-only or controlled-access
- cohort freeze root: generated

### Expected `<external_collection_root>` shape before governance outputs

```text
<external_collection_root>/
  analysis_bundle/
    bootstrap_settings_manifest.json
    profile_likelihood_settings_manifest.json
    al_forecast_metrics.csv
    se_forecast_metrics.csv
    low_confidence_summary.csv
    identifiability_summary.csv
    artifact_bundle_provenance.json
  ranking_bundle/
    treatment_provenance_manifest.json
    observed_treatment_replay_windows.csv
    ranking_stability_table.csv
    ranking_block_reasons.csv
    paper2_ranking_report.md
    artifact_bundle_provenance.json
  synthetic_recovery_bundle/
    replay_design_manifest.json
    synthetic_truth_manifest.json
    synthetic_recovery_results.csv
    parameter_recovery_error.csv
    recovery_block_reasons.csv
    paper2_recovery_report.md
    artifact_bundle_provenance.json
  paper2_acceptance_input_manifest.json
  paper2_acceptance_lineage_manifest.json
```

After governance output generation, the same root must also contain:

```text
  paper2_acceptance_snapshot.json
  paper2_acceptance_table.csv
  paper2_threshold_note.md
```

Input class:

- bundle roots: generated
- collection manifests: generated
- governance outputs: generated

## Artifact-Level Mapping

| Missing artifact | Direct generator | Required root(s) | Required upstream artifacts | Input type | Release role |
| --- | --- | --- | --- | --- | --- |
| `paper2_release_manifest.json` | `myopia_twin.cli.freeze_paper2_release` | `<external_collection_root>` | collection manifests, governance outputs, validated bundle roots | generated from assembled collection | final release package manifest |
| `paper2_release_checksums_sha256.txt` | `myopia_twin.cli.freeze_paper2_release` | `<external_collection_root>` | same as above | generated from assembled collection | final checksum inventory |
| `paper2_acceptance_snapshot.json` | `myopia_twin.cli.build_paper2_threshold_note` | `<external_freeze_dir>`, `<external_collection_root>` | freeze surface, analysis bundle, ranking bundle, synthetic recovery bundle, `config/paper2_acceptance_v1.json` | generated from freeze plus bundles | minimum public empirical surface |
| `paper2_acceptance_table.csv` | `myopia_twin.cli.build_paper2_threshold_note` | `<external_freeze_dir>`, `<external_collection_root>` | same as above | generated from freeze plus bundles | minimum public empirical surface |
| `paper2_threshold_note.md` | `myopia_twin.cli.build_paper2_threshold_note` | `<external_freeze_dir>`, `<external_collection_root>` | same as above | generated from freeze plus bundles | governance wording companion |
| `treatment_provenance_manifest.json` | `myopia_twin.cli.run_paper2_ranking` | `<external_cohort_freeze_dir>` | `cohort_freeze_manifest.json`, `cluster_manifest.csv`, upstream canonical bundle provenance links | generated from cohort freeze | provenance evidence for ranking and figure design |
| `observed_treatment_replay_windows.csv` | `myopia_twin.cli.run_paper2_ranking` | `<external_cohort_freeze_dir>` | same as above | generated from cohort freeze | required for real replay-window figures and callouts |
| `ranking_stability_table.csv` | `myopia_twin.cli.run_paper2_ranking` | `<external_cohort_freeze_dir>` | same as above | generated from cohort freeze | ranking evidence layer |
| `ranking_block_reasons.csv` | `myopia_twin.cli.run_paper2_ranking` | `<external_cohort_freeze_dir>` | same as above | generated from cohort freeze | blocked-state evidence layer |
| `paper2_ranking_report.md` | `myopia_twin.cli.run_paper2_ranking` | `<external_cohort_freeze_dir>` | same as above | generated from cohort freeze | human-readable ranking bundle narrative |

## Critical Integration Tension

### Exact technical tension

`run_paper2_ranking` and `run_paper2_synthetic_recovery` are explicitly cohort-freeze producers.

`build_paper2_threshold_note`, as currently written, requires single-freeze filenames:

- `freeze_manifest.json`
- `adjudication_table.csv`
- `analysis_population_table.csv`
- `exclusion_log.csv`

It does not accept cohort-freeze filenames directly.

### Practical meaning

Recovering only `<external_cohort_freeze_dir>` is not sufficient for the exact current governance-build path.

One additional condition must also hold:

- either the external owner can provide a compatible `<external_freeze_dir>` surface alongside the cohort freeze;
- or the external environment already contains a staged governance root that satisfies the current CLI contract without code changes.

This is a real integration risk, not a documentation preference.

## Minimal Complete External Input Contract

The smallest complete external contract that can satisfy the current code path is:

1. A valid `<external_cohort_freeze_dir>`.
2. A valid `<external_freeze_dir>` with single-freeze filenames required by `build_paper2_threshold_note`.
3. The ability to generate:
   - `<external_analysis_bundle_dir>`
   - `<external_ranking_bundle_dir>`
   - `<external_synthetic_recovery_bundle_dir>`
4. The ability to assemble those three bundles into `<external_collection_root>`.
5. The repo-visible acceptance config:
   - `config/paper2_acceptance_v1.json`
6. The ability to write `<external_release_dir>`.

If any of those six conditions are institutionally unavailable, the real public release path remains blocked.

## What Is Required By Contract vs. What Is Required For Public Credibility

Bundle-contract-required ranking artifacts:

- `treatment_provenance_manifest.json`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`

Additional ranking outputs not required by the contract but still needed for a credible public preprint:

- `observed_treatment_replay_windows.csv`
- `paper2_ranking_report.md`

Reason:

- the bundle validator can accept the ranking bundle without treating those two files as required artifacts;
- the public manuscript and main-text figure plan still need them for real figure callouts, replay-window reporting, and non-circular Results prose.

## Recoverability Statement

Technical generation paths exist in the repo.

Recoverability is therefore conditionally feasible, not guaranteed.

The code path is usable only if the external owner can surface:

- the missing freeze-compatible root(s);
- the cohort freeze root;
- the upstream canonical bundle provenance chain required to regenerate them, if the roots themselves were not preserved.
