# PAPER2_ROCRATE_PROFILE_v1

## Scope

This profile defines the minimal RO-Crate presentation layer for Paper 2 release artifacts.

It is:

- research artifact packaging only
- FAIR-facing and machine-actionable
- non-clinical
- non-causal
- not a claim of archive publication, DOI assignment, or external validation

## Covered Surfaces

The profile supports two already-governed Paper 2 surfaces without merging them:

- `paper2_release_bundle`
  - synthetic benchmark and demo bundle
  - root manifest: `paper2_release_bundle_manifest.json`
- `paper2_governance_release`
  - acceptance-snapshot-centered governance package
  - root manifest: `paper2_release_manifest.json`

## Minimal RO-Crate Payload

The RO-Crate export is intentionally minimal but valid.

Required crate members:

- `ro-crate-metadata.json`
- the surface root manifest
- the surface checksum inventory
- the human-readable top summary artifact for that surface
- the surface-specific minimum supporting manifests:
  - bundle manifests for `paper2_release_bundle`
  - acceptance snapshot, acceptance table, threshold note, collection manifest, and lineage manifest for `paper2_governance_release`

The crate does not attempt a full research-object ontology for every downstream benchmark file in this v1 cut.

## Shared Conformance Surface

Both Paper 2 release surfaces now expose a `surface_conformance_summary` block.

That block exists to support bounded cross-surface checks without refactoring the two pipelines into one implementation.

Required shared version tuple:

- `model_version`
- `priors_version`
- `release_gate_version`

Required conformance families:

- `provenance_summary`
- `support_summary`
- `abstention_summary`
- `research_boundary`

The canonical machine-readable check registry is:

- [paper2_release_surface_conformance_v1.json](/home/tangodelta/Escritorio/Myopia Digital Twin/data/contracts/paper2_release_surface_conformance_v1.json)

## What The Conformance Layer Checks

At minimum, the conformance layer checks:

- shared version tuple exact match
- provenance minimum on both surfaces
- checksum inventory presence on both surfaces
- support-summary presence and non-empty machine-readable structure on both surfaces
- abstention-summary presence and internal coherence on both surfaces
- research-only boundary language on both surfaces

The conformance layer does not require numerical identity between the governance release package and the synthetic release bundle.

That would be the wrong invariant because the two surfaces package different artifact families for different purposes.

## FAIR Boundary

### Evidence Established

- The repo already had governed Paper 2 manifests, checksums, and schema-backed release surfaces.
- The repo already had research-only boundary language for Paper 2 bundle/release packaging.

### Working Hypothesis

- A minimal RO-Crate wrapper plus an explicit conformance registry is enough to make the release surfaces easier to archive and inspect without a larger packaging refactor.

### Design Decision

- Keep the RO-Crate export minimal and additive.
- Keep `release_builder.py` and `release_bundle.py` separate.
- Use `surface_conformance_summary` as the low-churn comparable surface.

### Speculation

- A richer future crate could enumerate every copied benchmark artifact, schema, and provenance sidecar with deeper semantic relations.
- A future archive route may add DOI-specific or repository-specific metadata once those facts are actually fixed.
