# PAPER2_BUNDLE_CONTRACT_v1

## Scope

This document freezes the machine-readable contract for the governed synthetic Paper 2 release bundle produced by `python -m myopia_twin.cli.run_paper2_release_bundle`.

This contract is:

- research-only
- synthetic-only
- non-causal
- not clinical validation
- not a clinical decision support artifact

## Canonical Contract Surface

The canonical contract is now defined by:

- [paper2_bundle_manifest.schema.json](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/data/schemas/paper2_bundle_manifest.schema.json)
- [paper2_release_bundle.schema.json](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/data/schemas/paper2_release_bundle.schema.json)
- [bundle_contract.py](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/src/myopia_twin/paper2/bundle_contract.py)

The governed bundle contains exactly two artifact bundles:

- `stress_test_bundle`
- `happy_path_demo_bundle`

## Per-Bundle Artifact Manifest

Each bundle artifact manifest must validate against `paper2-release-bundle-artifact-v1`.

Required governed fields include:

- `model_version`
- `priors_version`
- `release_gate_version`
- `seeds`
- `cohort_type`
- `support_summary`
- `abstention_summary`
- `artifact_inventory`

`artifact_inventory` is the per-bundle checksum inventory for reproducibility and release review.

## Top-Level Release Bundle Manifest

The release-root manifest must validate against `paper2-release-bundle-v1`.

Required governed fields include:

- `model_version`
- `priors_version`
- `release_gate_version`
- `bundles`
- `summary_markdown`
- `checksums_filename`
- `checksums_entry_count`

The checksum file remains the canonical release-root checksum inventory.

## Relation To release_builder

`release_builder.py` and `release_bundle.py` are still separate release surfaces:

- `release_builder.py` governs the acceptance-snapshot-centered Paper 2 release package.
- `release_bundle.py` governs the synthetic benchmark/demo bundle.

They are now aligned by pattern rather than merged implementation:

- schema-backed manifests
- explicit contract versions
- release-gate-aware provenance
- shared `surface_conformance_summary` blocks for bounded cross-surface comparison
- fail-closed validation before release completion

This is an intentional low-churn adapter strategy, not a large refactor.

## Cross-Surface Conformance

The two release surfaces are not numerically identical artifacts and should not be forced into one manifest schema.

What is now frozen instead is a bounded comparable surface:

- `surface_conformance_summary.model_version`
- `surface_conformance_summary.priors_version`
- `surface_conformance_summary.release_gate_version`
- `surface_conformance_summary.provenance_summary`
- `surface_conformance_summary.support_summary`
- `surface_conformance_summary.abstention_summary`
- `surface_conformance_summary.research_boundary`

The machine-readable registry for those checks lives in:

- [paper2_release_surface_conformance_v1.json](/home/tangodelta/Escritorio/Myopia Digital Twin/data/contracts/paper2_release_surface_conformance_v1.json)

## Boundary Warnings

- `happy_path_demo_bundle` is a technical demo artifact only.
- `happy_path_demo_bundle` must not be presented as clinical validation.
- `stress_test_bundle` remains the falsification-facing internal benchmark reference.
- No bundle output upgrades model-conditioned synthetic behavior into real-world efficacy evidence.

## Design Decisions

### Evidence Established

- The repo already had a governed synthetic release bundle with manifests, checksums, docs, and tests.
- The repo already had schema-backed governance release machinery in `release_builder.py`.

### Working Hypothesis

- The same contract discipline used for acceptance releases reduces drift risk for the synthetic release bundle.

### Design Decision

- Use two schemas and one helper validator module instead of merging both release pipelines.
- Keep bundle names fixed to `stress_test_bundle` and `happy_path_demo_bundle` in v1.
- Keep checksum inventory as a separate release-root file, referenced by manifest, instead of embedding all root checksums inline.

### Speculation

- Future unification of all Paper 2 release surfaces into one deeper contract layer is possible but not required for this v1 cutover.
