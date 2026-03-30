# Paper2 Acceptance Snapshot Pipeline v1

## Scope

This document defines the governance-only pipeline that converts a frozen Paper 2 dataset plus frozen analysis outputs into:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

The pipeline is:

- architecture-only;
- science-preserving;
- research-only;
- explicitly non-clinical.

It does not:

- mutate `config/paper2_acceptance_v1.json`;
- lift any blocked threshold;
- compare against a numerical threshold when that threshold is `null`;
- generate any care approval, validation, or automated recommendation statement.

## Inputs

The snapshot builder consumes:

- freeze artifacts:
  - `freeze_manifest.json`
  - `adjudication_table.csv`
  - `analysis_population_table.csv`
  - `exclusion_log.csv`
- analysis artifacts:
  - `bootstrap_settings_manifest.json`
  - `profile_likelihood_settings_manifest.json`
  - `al_forecast_metrics.csv`
  - `se_forecast_metrics.csv`
  - `low_confidence_summary.csv`
  - `identifiability_summary.csv`
  - `ranking_stability_table.csv`
  - `ranking_block_reasons.csv`
  - `treatment_provenance_manifest.json`
  - `parameter_recovery_error.csv`
  - `synthetic_recovery_results.csv`
  - `recovery_block_reasons.csv`
  - `replay_design_manifest.json`
  - `synthetic_truth_manifest.json`
- governance config:
  - `config/paper2_acceptance_v1.json`

## External Contract Schemas

Artifact contracts are now externalized and versioned under:

- `src/myopia_twin/paper2/schemas/manifests/`
- `src/myopia_twin/paper2/schemas/tables/`
- `src/myopia_twin/paper2/schemas/provenance/`
- `src/myopia_twin/paper2/schemas/bundles/`
- `src/myopia_twin/paper2/schemas/collections/`

`artifact_contracts.py` is no longer the source of truth for required fields, enums, primary keys, or contract versions. It now loads those external schemas and validates artifacts against them.

Bundle composition is also externalized. `acceptance_snapshot` now validates bundle-level contracts before treating an artifact as governance-usable.

The aggregated acceptance input root is now also externalized and versioned through:

- `paper2_acceptance_input_manifest.json`
- schema: `src/myopia_twin/paper2/schemas/collections/paper2_acceptance_input_collection.schema.json`
- `schema_id`: `paper2.acceptance_input_collection.schema`
- `schema_version`: `1.0.0`

Cross-bundle lineage for the assembled collection is also externalized and versioned through:

- `paper2_acceptance_lineage_manifest.json`
- schema: `src/myopia_twin/paper2/schemas/collections/paper2_acceptance_lineage.schema.json`
- `schema_id`: `paper2.acceptance_lineage.schema`
- `schema_version`: `1.0.0`

This manifest is no longer fixture-only. It now has a productized assembler:

- module: `src/myopia_twin/paper2/acceptance_input_assembler.py`
- CLI: `python -m myopia_twin.cli.assemble_paper2_acceptance_input`

Bundle-contract resolution is no longer hardcoded in Python. It is resolved through the external registry:

- `src/myopia_twin/paper2/schemas/bundles/paper2_bundle_contract_registry.json`
- `registry_id`: `paper2.bundle_contract_registry`
- `registry_version`: `1.0.0`

## Producer Provenance Sidecar

Relevant Paper 2 producer bundles now emit:

- `artifact_bundle_provenance.json`

This sidecar is currently written by:

- `python -m myopia_twin.cli.run_paper2_analysis`
- `python -m myopia_twin.cli.run_paper2_ranking`
- `python -m myopia_twin.cli.run_paper2_synthetic_recovery`

Provenance schema:

- path: `src/myopia_twin/paper2/schemas/provenance/paper2_artifact_bundle_provenance.schema.json`
- `schema_id`: `paper2.artifact_bundle_provenance.schema`
- `schema_version`: `1.0.0`

Minimum sidecar fields:

- `provenance_contract_version`
- `bundle_kind`
- `bundle_contract_id`
- `bundle_contract_version`
- `producer_id`
- `producer_version`
- `run_id`
- `generated_at_utc`
- `completed_at_utc`
- `entrypoint`
- `argv`
- `output_root_relative`
- `source_context`
- `parameter_fingerprint_sha256`
- `input_artifacts`
- `output_artifacts`
- `upstream_manifests`

`source_context.source_revision_state` remains explicit even when no local `.git` checkout is available. In that case the bundle remains usable for governance only if the state is visible as `unavailable`.

### Bundle Contract Inventory

- `paper2_analysis_bundle`
  - schema: `paper2.analysis_bundle_contract.schema`
  - contract id: `paper2.analysis_bundle_contract.v1`
  - contract version: `paper2-analysis-bundle-contract-v1`
  - allowed producer ids:
    - `myopia_twin.cli.run_paper2_analysis`
- `paper2_ranking_bundle`
  - schema: `paper2.ranking_bundle_contract.schema`
  - contract id: `paper2.ranking_bundle_contract.v1`
  - contract version: `paper2-ranking-bundle-contract-v1`
  - allowed producer ids:
    - `myopia_twin.cli.run_paper2_ranking`
- `paper2_synthetic_recovery_bundle`
  - schema: `paper2.synthetic_recovery_bundle_contract.schema`
  - contract id: `paper2.synthetic_recovery_bundle_contract.v1`
  - contract version: `paper2-synthetic-recovery-bundle-contract-v1`
  - allowed producer ids:
    - `myopia_twin.cli.run_paper2_synthetic_recovery`

### Acceptance Input Collection Manifest

Aggregated `analysis_dir` is now expected to declare its composition with:

- `paper2_acceptance_input_manifest.json`

Minimum root-level fields:

- `schema_id`
- `schema_version`
- `collection_contract_id`
- `collection_contract_version`
- `collection_kind`
- `assembled_at_utc`
- `assembler_id`
- `assembler_version`
- `layout_mode`
- `bundles`
- `allow_legacy_flat_fallback`

Current canonical reading for aggregated collections:

- the assembler writes `allow_legacy_flat_fallback = false`;
- any `legacy_flat_fallback` path remains compatibility-only and non-release;
- release-facing assembly must rely on the explicit aggregated manifest plus lineage sidecar.

Bundle slots currently recognized:

- `analysis_bundle`
- `ranking_bundle`
- `synthetic_recovery_bundle`

Each bundle slot entry records, at minimum:

- `bundle_slot`
- `required`
- `relative_path`
- `bundle_contract_id`
- `bundle_contract_version`
- `bundle_kind`
- `producer_id`
- `producer_version`
- `run_id`
- `source_revision_state`
- `provenance_sidecar_filename`
- optional `parameter_fingerprint_sha256`

### Productive Assembler

The repository now provides a deterministic assembler for `paper2_acceptance_input_manifest.json`.

The same assembler now emits, in the same output root:

- `paper2_acceptance_input_manifest.json`
- `paper2_acceptance_lineage_manifest.json`

CLI inputs:

- `--analysis-bundle <path>`
- `--ranking-bundle <path>`
- `--synthetic-recovery-bundle <path>`
- `--output-root <path>`
- optional `--force-overwrite`
- optional `--dry-run`

The assembler:

- validates each bundle root with the existing bundle/provenance machinery before writing anything;
- reuses validated bundle contract and provenance metadata instead of rebuilding fields ad hoc;
- writes the root manifest with stable bundle-slot ordering;
- writes a lineage manifest with stable bundle-slot ordering and deterministic `run_family_id` derived from the normalized collection hash plus normalized bundle lineage entries;
- fails closed on invalid bundle roots, incompatible available source revisions, or existing manifest without `--force-overwrite`;
- leaves `status`, `evidence_state`, thresholds, and scoring unchanged.

### Acceptance Lineage Manifest

`paper2_acceptance_lineage_manifest.json` records the minimal cross-bundle coherence state for an assembled Paper 2 acceptance input.

Minimum fields:

- `schema_id`
- `schema_version`
- `lineage_contract_id`
- `lineage_contract_version`
- `collection_contract_id`
- `collection_contract_version`
- `collection_manifest_sha256`
- `lineage_mode`
- `assembled_at_utc`
- `assembler_id`
- `assembler_version`
- `run_family_id`
- `bundles`
- `coherence_assertions`

Each bundle lineage entry records, at minimum:

- `bundle_slot`
- `relative_path`
- `bundle_contract_id`
- `bundle_contract_version`
- `bundle_kind`
- `producer_id`
- `producer_version`
- `run_id`
- `source_revision_state`
- optional `source_revision`
- optional `parameter_fingerprint_sha256`
- `provenance_sidecar_filename`
- `bundle_provenance_sha256`

`artifact_contracts.py` now validates lineage-level coherence before allowing aggregated-bundle artifacts to remain governance-usable. It checks, fail-closed:

- lineage schema presence and validity;
- lineage manifest presence for assembled collections;
- `collection_manifest_sha256` binding;
- bundle-slot parity between collection manifest and lineage manifest;
- consistency of bundle metadata with bundle provenance;
- coherence of `source_revision` when multiple bundles declare `source_revision_state = available`.

This lineage layer does not change thresholds, mathematics, priors, or clinical semantics. It only hardens auditability of assembled Paper 2 governance inputs.

### Manifest Schema Inventory

- `bootstrap_settings_manifest.json`
  - schema: `paper2.bootstrap_settings_manifest.schema`
  - version: `1.0.0`
- `profile_likelihood_settings_manifest.json`
  - schema: `paper2.profile_likelihood_settings_manifest.schema`
  - version: `1.0.0`
- `treatment_provenance_manifest.json`
  - schema: `paper2.treatment_provenance_manifest.schema`
  - version: `1.0.0`
- `replay_design_manifest.json`
  - schema: `paper2.replay_design_manifest.schema`
  - version: `1.0.0`
- `synthetic_truth_manifest.json`
  - schema: `paper2.synthetic_truth_manifest.schema`
  - version: `1.0.0`

### Table Schema Inventory

- `al_forecast_metrics.csv`
  - schema: `paper2.al_forecast_metrics.schema`
  - version: `1.0.0`
- `se_forecast_metrics.csv`
  - schema: `paper2.se_forecast_metrics.schema`
  - version: `1.0.0`
- `low_confidence_summary.csv`
  - schema: `paper2.low_confidence_summary.schema`
  - version: `1.0.0`
- `identifiability_summary.csv`
  - schema: `paper2.identifiability_summary.schema`
  - version: `1.0.0`
- `ranking_stability_table.csv`
  - schema: `paper2.ranking_stability_table.schema`
  - version: `1.0.0`
- `ranking_block_reasons.csv`
  - schema: `paper2.ranking_block_reasons.schema`
  - version: `1.0.0`
- `parameter_recovery_error.csv`
  - schema: `paper2.parameter_recovery_error.schema`
  - version: `1.0.0`
- `synthetic_recovery_results.csv`
  - schema: `paper2.synthetic_recovery_results.schema`
  - version: `1.0.0`
- `recovery_block_reasons.csv`
  - schema: `paper2.recovery_block_reasons.schema`
  - version: `1.0.0`

## Bundle-Level Validation

For each bundle root consumed by `acceptance_snapshot`, `artifact_contracts.py` now checks:

- the bundle contract exists and loads from `src/myopia_twin/paper2/schemas/bundles/`;
- `artifact_bundle_provenance.json` declares `bundle_contract_id` and `bundle_contract_version`;
- the declared `bundle_kind` matches the bundle contract;
- `producer_id` is compatible with the bundle contract;
- every required consumed output artifact declared by the bundle contract exists and is listed in provenance;
- any artifact consumed by `acceptance_snapshot` is explicitly listed in the bundle contract;
- mixed consumed outputs from incompatible bundles in one root degrade that root to `insufficient_evidence`;
- extra unconsumed outputs are tolerated only if the bundle contract allows them.

## Root Collection Validation

When `analysis_dir` is an aggregated root, `artifact_contracts.py` validates root-level composition before bundle-level or artifact-level use:

- `paper2_acceptance_input_manifest.json` must exist and validate against the collection schema;
- bundle slots must be unique;
- each required bundle slot must exist at the declared relative path;
- each `bundle_contract_id` and `bundle_contract_version` must resolve through the external bundle registry;
- `bundle_kind`, `producer_id`, `run_id`, and `source_revision_state` declared at root level must remain consistent with each bundle's `artifact_bundle_provenance.json`;
- producer compatibility is checked both against the registry and the bundle contract.

Fail-closed rules:

- missing or invalid collection schema => `insufficient_evidence`
- aggregated subdirs without `paper2_acceptance_input_manifest.json` => `insufficient_evidence`
- missing or invalid bundle registry => `insufficient_evidence`
- unresolved bundle contract id/version => `insufficient_evidence`
- duplicate bundle slots => `insufficient_evidence`
- required bundle missing => explicit `missing_artifact` at artifact level and invalid collection state

Legacy fallback remains conservative:

- if there is no root manifest and no aggregated bundle subdirs, `artifact_contracts.py` permits `legacy_flat_fallback`;
- if aggregated subdirs are present, no heuristic fallback is allowed without the root manifest.
- this fallback is regression-only and must not be read as a canonical release collection mode.

## Outputs

### `paper2_acceptance_snapshot.json`

Machine-readable governance snapshot.

Must expose:

- `freeze_identifier`
- `analysis_plan_version`
- `unlock_matrix_version`
- `config_path`
- per-cell verdict rows
- per-cell `evidence_state`
- per-cell `artifact_summary`
- blocked-state counts
- explicit research-only warning language

`artifact_summary` now also surfaces producer-provenance details when validation succeeds, including:

- artifact schema ref
- provenance schema ref
- collection contract ref
- bundle kind
- bundle contract ref
- collection validation state
- bundle validation state
- bundle slot
- producer id and version
- run id
- generated timestamp
- source revision state
- output SHA-256

### `paper2_acceptance_table.csv`

Flat table representation of the per-cell verdicts.

Must keep visible:

- metric
- regime
- horizon
- track
- device stratum
- denominator
- evidence state
- blocked or candidate-only state

### `paper2_threshold_note.md`

Human-readable threshold note for governance review.

Must state:

- freeze identifier
- analysis plan version
- unlock matrix version
- exact denominator
- regime/horizon strata
- device stratum
- cycloplegia rule applied
- ortho-k rule applied
- bootstrap summary
- profile-likelihood summary
- explicit unapproved or blocked state

## Invariant Rules

### Threshold Invariants

- `null` threshold never produces `pass`.
- `null` threshold never produces automatic approval.
- `null` threshold may yield:
  - `blocked_threshold_missing`
  - `candidate_only_pending_governance`

## What Did Not Change

This pipeline update does not change:

- `config/paper2_acceptance_v1.json`
- Paper 2 scoring formulas
- mathematical model behavior
- frozen priors
- clinical semantics
- the meaning of:
  - `status`
  - `evidence_state`
  - `artifact_summary`

Threshold semantics remain unchanged by the new replay and ranking wiring:

- `null` is still never compared numerically;
- `null` still never yields pass or approval;
- replay/ranking artifacts only affect evidence visibility, not threshold values.

### Cell Visibility Invariants

- no evaluable cell must emit `blocked_no_evaluable_cell`, never silent omission;
- `primary_D` and `sensitivity_only` never collapse into one verdict;
- `same_device` and `harmonized_device` never collapse into one verdict;
- `mixed_unharmonized` is never unlock-eligible and must remain separate.

### Audit Completeness Invariants

- missing bootstrap where required yields `blocked_bootstrap_missing`;
- missing profile audit where required yields `blocked_profile_audit_missing`;
- freeze identifier and denominator remain visible in every emitted artifact;
- `evidence_state` must distinguish:
  - `missing_artifact`
  - `not_run`
  - `insufficient_evidence`
  - `blocked`
  - `empty`
  - `evaluable`
- no output may use wording equivalent to:
  - approved
  - validated for care
  - clinically accepted

`status` and `evidence_state` are intentionally different:

- `status` is the governance verdict;
- `evidence_state` is the artifact/evidence-read verdict.

## Blocked-State Semantics

### `blocked_threshold_missing`

The config contains no numerical threshold for the metric, and the cell is not a candidate-only review track.

### `blocked_no_evaluable_cell`

The freeze-analysis combination produced zero evaluable observations for that exact metric / regime / horizon / track / device cell.

### `blocked_profile_audit_missing`

A profile-likelihood audit is required by the design, but the settings manifest or matching identifiability rows are missing.

### `blocked_bootstrap_missing`

Bootstrap is required by the design, but the bootstrap manifest or metric-level bootstrap summary is missing.

### `blocked_not_supported_by_design`

The cell is intentionally outside the current freeze design, for example:

- `mixed_unharmonized`;
- fit-dependent direct-clinical cells that still remain outside the canonical design envelope.

This state is no longer used for `ranking_stability` or `parameter_recovery_error` when their dedicated artifacts exist and are readable.

## Evidence-State Semantics

### `missing_artifact`

One or more required metric artifacts are absent.

### `not_run`

Metric artifacts exist, but the metric does not appear to have been run at all.

### `insufficient_evidence`

Artifacts exist, but the contract is incomplete, ambiguous, the external schema cannot be loaded, the provenance sidecar is missing or invalid, or version/provenance checks fail.

### `blocked`

The exact cell exists and was attempted, but only blocked cases are visible for that cell.

### `empty`

The exact cell is explicitly empty or has zero denominator.

### `evaluable`

The exact cell has non-zero evaluable evidence and remains eligible for governance visibility, still subject to threshold blocking or candidate-only governance state.

### `blocked_pending_governance`

A numerical threshold exists in config, but the pipeline still does not approve anything automatically. A later governance step would still be required.

### `candidate_only_pending_governance`

The cell is analytically visible and audit-complete enough to appear in a governance note, but it remains explicitly unapproved and blocked from automatic unlock.

## Failure Modes

### Missing Config

If `config/paper2_acceptance_v1.json` is missing, the builder fails hard because threshold-governance context is undefined.

### Missing Freeze Or Analysis Tables

If optional CSV artifacts are absent, the builder does not fabricate evidence. The affected cells remain blocked through:

- `blocked_no_evaluable_cell`
- `blocked_bootstrap_missing`
- `blocked_profile_audit_missing`

depending on what is missing for that exact cell.

### Missing Or Invalid External Schema

If an external schema file is missing, malformed, or incompatible with the artifact kind:

- the artifact does not pass contract validation;
- `evidence_state` degrades to `insufficient_evidence`;
- no threshold comparison or implicit approval is produced.

### Missing Or Invalid Provenance Sidecar

If `artifact_bundle_provenance.json` is missing, unreadable, schema-invalid, or does not register the concrete artifact output with the expected schema ref and SHA-256:

- the artifact does not pass contract validation;
- `evidence_state` degrades to `insufficient_evidence`;
- no threshold comparison or implicit approval is produced.

### Missing Or Invalid Bundle Contract

If the bundle contract is missing, unreadable, incompatible with the provenance sidecar, or disallows the producer or consumed artifact composition:

- the bundle does not pass contract validation;
- `evidence_state` degrades to `insufficient_evidence` for present artifacts in that bundle;
- required missing artifacts remain visible as `missing_artifact`;
- no threshold comparison or implicit approval is produced.

### Empty Strata

Empty strata are preserved in the snapshot and note. They are not collapsed away.

### Care-Like Language

Any wording implying clinical approval would violate repo governance. The pipeline must keep the outputs explicitly research-only and unapproved.

## What Did Not Change

- thresholds and their `null` semantics
- scoring formulas
- mathematical core
- frozen priors
- clinical semantics

## CLI Contract

Entry point:

- `python -m myopia_twin.cli.build_paper2_threshold_note <freeze_dir> <analysis_dir> --output-dir <dir>`

`<analysis_dir>` may be either:

- a single producer bundle root; or
- an aggregate directory containing:
  - `analysis_bundle/`
  - `ranking_bundle/`
  - `synthetic_recovery_bundle/`

This layout change is architecture-only. It does not alter scoring, thresholds, priors, or clinical semantics.

Optional:

- `--config-path`
- `--dry-run`

`--dry-run` computes the snapshot in memory and prints a short deterministic JSON summary without writing files.

## Boundary

This pipeline closes the governance loop from freeze plus analysis to snapshot plus note.

It still does not:

- propose a final approved threshold;
- mutate the acceptance config;
- change any scientific contract;
- authorize care use.
