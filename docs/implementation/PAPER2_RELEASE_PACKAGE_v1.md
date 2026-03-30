# Paper2 Release Package v1

## Scope

This document defines the deterministic, self-contained Paper 2 governance release package.

It is:

- architecture-only;
- science-preserving;
- research-only;
- explicitly non-clinical.

It does not:

- change thresholds;
- change mathematics or priors;
- reinterpret `blocked`, `empty`, `missing_artifact`, `not_run`, or `insufficient_evidence`;
- create any automatic approval or care-facing validation claim.

## Producer

The release package is built with:

- `python -m myopia_twin.cli.freeze_paper2_release --collection-root <path> --output-release-dir <path>`

Optional flags:

- `--force-overwrite`
- `--dry-run`

The builder consumes an already assembled and validated collection root. It does not rediscover bundles heuristically and it does not bypass the existing collection, bundle, artifact, or lineage validation machinery.

## Preconditions

Before a release is written, the builder requires:

- valid `paper2_acceptance_input_manifest.json`;
- valid `paper2_acceptance_lineage_manifest.json`;
- valid collection/bundle/artifact/provenance wiring under the assembled collection root;
- existing governance outputs in the collection root:
  - `paper2_acceptance_snapshot.json`
  - `paper2_acceptance_table.csv`
  - `paper2_threshold_note.md`

If any of those are missing or invalid, release creation aborts fail-closed.

## Release Contents

The release directory contains, at minimum:

- root manifests:
  - `paper2_acceptance_input_manifest.json`
  - `paper2_acceptance_lineage_manifest.json`
  - `paper2_release_manifest.json`
- governance outputs:
  - `paper2_acceptance_snapshot.json`
  - `paper2_acceptance_table.csv`
  - `paper2_threshold_note.md`
- validated bundle contents:
  - `analysis_bundle/`
  - `ranking_bundle/`
  - `synthetic_recovery_bundle/`
- copied contracts and schemas under `schemas/`
- `paper2_release_checksums_sha256.txt`

The package is therefore self-contained enough to revalidate collection, lineage, bundle provenance, bundle contracts, and artifact schemas without depending on the repo checkout layout.

## Release Manifest

`paper2_release_manifest.json` is validated by:

- `src/myopia_twin/paper2/schemas/releases/paper2_release.schema.json`

Minimum fields:

- `schema_id`
- `schema_version`
- `release_contract_id`
- `release_contract_version`
- `release_kind`
- `release_id`
- `released_at_utc`
- `releaser_id`
- `releaser_version`
- `collection_contract_id`
- `collection_contract_version`
- `lineage_contract_id`
- `lineage_contract_version`
- `collection_manifest_sha256`
- `lineage_manifest_sha256`
- `included_artifacts`
- `schema_inventory`
- `checksum_manifest_filename`
- `release_validation_mode`

## Schema Inventory

The release copies, at minimum:

- collection schema used;
- lineage schema used;
- release schema used;
- bundle registry schema and bundle registry document;
- bundle contracts for analysis, ranking, and synthetic recovery;
- provenance schema used;
- artifact schemas required by those bundle contracts.

`schema_inventory[]` records:

- `schema_role`
- `schema_id`
- `schema_version`
- `relative_path`
- `sha256`

## Checksums

`paper2_release_checksums_sha256.txt` is emitted with:

- stable ordering;
- release-root-relative paths;
- SHA-256 for copied artifacts and copied schema documents.

To avoid circular checksum dependencies:

- the checksum file does not checksum itself;
- the checksum file also excludes `paper2_release_manifest.json`.

The release manifest still records the checksum file itself through `included_artifacts[]`.

## Validation Behavior

The builder validates:

1. collection root contract
2. lineage contract
3. bundle contracts and provenance
4. required bundle artifacts
5. governance snapshot presence and contract version
6. threshold note research-only wording
7. schema inventory completeness
8. copied release revalidation after materialization in the temp directory

No release is written partially. The builder uses temp-dir assembly and only moves into the final destination on success.

## What Did Not Change

This release layer does not change:

- thresholds;
- scoring;
- mathematical model;
- priors;
- clinical semantics;
- the visible distinction between `blocked`, `empty`, `missing_artifact`, `not_run`, `insufficient_evidence`, and `evaluable`.
