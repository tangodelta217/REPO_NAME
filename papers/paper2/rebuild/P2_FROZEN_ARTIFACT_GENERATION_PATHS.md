# P2 Frozen Artifact Generation Paths

Date: `2026-03-27`

## Purpose

This file documents the concrete generation paths for the missing Paper 2 frozen artifacts.

Important distinction:

- `technical path exists` does **not** mean `public frozen release can be regenerated honestly from current repo-visible materials`.

## Path A: Ranking Bundle Outputs

Artifacts covered:

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`

Primary generator:

- CLI: `python -m myopia_twin.cli.run_paper2_ranking <cohort_freeze_dir> --output-dir <dir>`
- Module: `src/myopia_twin/cli/run_paper2_ranking.py`

Primary computation modules:

- `src/myopia_twin.analysis.ranking_stability`
- `src/myopia_twin.paper2.observed_treatment_replay`
- `src/myopia_twin.report.paper2_ranking_report`

Required inputs:

- `cohort_freeze_manifest.json`
- `cluster_manifest.csv`
- an underlying cohort freeze built from canonical patient bundles

Upstream freeze builders:

- `python -m myopia_twin.cli.build_paper2_cohort_freeze`
- `python -m myopia_twin.cli.build_paper2_freeze`

Repo-visible evidence that the path works:

- `tests/test_run_paper2_ranking_cli.py`
- `tests/paper2_cohort_fixture.py`
- `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`

Practical verdict:

- technically viable: `yes`
- viable for the real missing public frozen release from current repo-visible inputs: `no`

Reason:

- no real cohort freeze root is staged anywhere in the repo;
- only example bundles and test fixtures are available.

## Path B: Governance Snapshot Outputs

Artifacts covered:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

Primary generator:

- CLI: `python -m myopia_twin.cli.build_paper2_threshold_note <freeze_dir> <analysis_dir> --output-dir <dir>`
- Modules:
  - `src/myopia_twin/paper2/acceptance_snapshot.py`
  - `src/myopia_twin/report/paper2_threshold_note.py`

Required inputs from `freeze_dir`:

- `freeze_manifest.json`
- `adjudication_table.csv`
- `analysis_population_table.csv`
- `exclusion_log.csv`

Required inputs from `analysis_dir`:

- `analysis_bundle/bootstrap_settings_manifest.json`
- `analysis_bundle/profile_likelihood_settings_manifest.json`
- `analysis_bundle/al_forecast_metrics.csv`
- `analysis_bundle/se_forecast_metrics.csv`
- `analysis_bundle/low_confidence_summary.csv`
- `analysis_bundle/identifiability_summary.csv`
- `ranking_bundle/ranking_stability_table.csv`
- `ranking_bundle/ranking_block_reasons.csv`
- `ranking_bundle/treatment_provenance_manifest.json`
- `synthetic_recovery_bundle/parameter_recovery_error.csv`
- `synthetic_recovery_bundle/synthetic_recovery_results.csv`
- `synthetic_recovery_bundle/recovery_block_reasons.csv`
- `synthetic_recovery_bundle/replay_design_manifest.json`
- `synthetic_recovery_bundle/synthetic_truth_manifest.json`
- `config/paper2_acceptance_v1.json`

Repo-visible evidence that the path works:

- `tests/test_build_paper2_threshold_note_cli.py`
- `tests/test_paper2_acceptance_snapshot.py`
- `docs/implementation/PAPER2_ACCEPTANCE_SNAPSHOT_PIPELINE_v1.md`

Practical verdict:

- technically viable: `yes`
- viable for the real missing public frozen release from current repo-visible inputs: `no`

Reason:

- none of the required real freeze or bundle inputs are staged locally;
- the only complete examples are synthetic pytest fixtures.

## Path C: Acceptance Input Collection Manifests

Precursor artifacts needed before a release package can be frozen:

- `paper2_acceptance_input_manifest.json`
- `paper2_acceptance_lineage_manifest.json`

Primary generator:

- CLI: `python -m myopia_twin.cli.assemble_paper2_acceptance_input --analysis-bundle <path> --ranking-bundle <path> --synthetic-recovery-bundle <path> --output-root <dir>`
- Module: `src/myopia_twin/paper2/acceptance_input_assembler.py`

Required inputs:

- validated `analysis_bundle`
- validated `ranking_bundle`
- validated `synthetic_recovery_bundle`
- bundle provenance sidecars

Repo-visible evidence that the path works:

- `tests/test_assemble_paper2_acceptance_input_cli.py`
- `tests/test_paper2_acceptance_input_assembler.py`

Practical verdict:

- technically viable: `yes`
- viable for the real missing public frozen release from current repo-visible inputs: `no`

Reason:

- none of the three validated real bundle roots are staged in the repo.

## Path D: Final Release Package

Artifacts covered:

- `paper2_release_manifest.json`
- `paper2_release_checksums_sha256.txt`

Primary generator:

- CLI: `python -m myopia_twin.cli.freeze_paper2_release --collection-root <path> --output-release-dir <dir>`
- Module: `src/myopia_twin/paper2/release_builder.py`

Required inputs:

- `paper2_acceptance_input_manifest.json`
- `paper2_acceptance_lineage_manifest.json`
- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`
- validated `analysis_bundle/`
- validated `ranking_bundle/`
- validated `synthetic_recovery_bundle/`

Repo-visible evidence that the path works:

- `tests/test_freeze_paper2_release_cli.py`
- `tests/test_paper2_release_builder.py`
- `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`

Practical verdict:

- technically viable: `yes`
- viable for the real missing public frozen release from current repo-visible inputs: `no`

Reason:

- the required collection root does not exist anywhere in the current workspace.

## What Repo-Visible Materials Can Actually Produce Today

The repo can produce:

- synthetic or example-derived cohort freezes
- synthetic or fixture-derived ranking outputs
- synthetic or fixture-derived acceptance snapshots
- synthetic or fixture-derived release packages

The repo cannot currently prove that those would match the missing real Paper 2 frozen release artifacts.

## Final Practical Assessment

There is a full technical generation chain.

There is **not** a full public-release regeneration chain from repo-visible real inputs.

That is why the missing artifacts remain a real blocker rather than a mere export chore.
