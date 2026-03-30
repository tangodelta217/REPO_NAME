# Legacy And Compat Residual Cleanup v1

## Purpose

Freeze one explicit answer for the two remaining residual families after the `P020` rebaseline:

- `B02` rc1 legacy-language residue
- `B06` Paper 2 compatibility residue outside release packaging

This note narrows and classifies those surfaces.
It does not reopen the scientific canon, release posture, or Paper 2 benchmark design.

The machine-readable companion is:

- `data/contracts/legacy_residual_status_v1.json`

## Evidence Established

- Current governed release posture already lives in:
  - `data/contracts/release_posture_status_v1.json`
  - `docs/implementation/RELEASE_POSTURE_REBASELINE_v2.md`
- Historical rc1 artifacts still exist in-repo for audit/regression reasons:
  - `release/research_rc1_manifest.json`
  - `docs/implementation/TAG_DECISION_v0.1.0-rc1.md`
  - `docs/implementation/RELEASE_CHECKLIST_v0.1.0-rc1.md`
  - `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md`
- `docs/implementation/V1_CERTIFICATION_MATRIX.md` previously looked too generic for a historical rc1 artifact and is now explicitly labeled as historical.
- `release_builder.py` already blocks `legacy_flat_fallback` from release packaging.
- `artifact_contracts.py` still preserves `legacy_flat_fallback` when no aggregated collection manifest exists and no aggregated bundle layout is detected.
- `acceptance_input_assembler.py` now writes `allow_legacy_flat_fallback = false` for the canonical aggregated collection manifest.

## Working Hypothesis

- The remaining residual risk is now mostly interpretation risk, not runtime-governance ambiguity.
- Explicitly classifying residual paths as `legacy_doc_only`, `non_release_surface`, or `explicitly_regression_only` is enough here; a deeper Paper 2 or release refactor is not needed.

## Design Decision

- Keep both residual families open, but narrower:
  - `B02` stays open because historical rc1 materials still exist and still need explicit human reading as historical.
  - `B06` stays open because compatibility fallback still exists in validation tooling, even though it is not release-eligible.
- Freeze three path classes:
  - `legacy_doc_only`
  - `non_release_surface`
  - `explicitly_regression_only`
- Do not update `release_posture_status_v1.json` in this pass because neither residual closes materially enough to change repo-wide severity counts.

## Explicit Answers

### B02

Current reading:

- current public release posture should be read from the rebaseline and machine-readable posture artifacts;
- rc1 documents remain only as historical or regression-facing material.

What changed now:

- `V1_CERTIFICATION_MATRIX.md` explicitly says it is historical and not the current release posture.
- new tests check that current public release-path surfaces do not carry `rc1` tag language.

What remains open:

- the historical rc1 packet still exists in the tree and still has regression/audit value.

### B06

Current reading:

- aggregated Paper 2 collection assembly is canonical only when it emits the explicit collection manifest and lineage manifest;
- `legacy_flat_fallback` is not a release surface.

What changed now:

- the aggregated assembler no longer advertises `allow_legacy_flat_fallback = true`;
- new tests freeze the fallback as `regression_only` / `non_release_surface`.

What remains open:

- `artifact_contracts.py` still preserves `legacy_flat_fallback` for conservative regression coverage when old flat layouts are validated outside the release path.

## Residual Classification

### `legacy_doc_only`

- `docs/implementation/V1_CERTIFICATION_MATRIX.md`
- `docs/implementation/TAG_DECISION_v0.1.0-rc1.md`
- `docs/implementation/RELEASE_CHECKLIST_v0.1.0-rc1.md`
- `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md`

### `explicitly_regression_only`

- `release/research_rc1_manifest.json`
- `src/myopia_twin/paper2/artifact_contracts.py` fallback path when no aggregated collection manifest exists
- `tests/test_paper2_artifact_contracts.py` legacy fallback coverage

### `non_release_surface`

- `src/myopia_twin/paper2/acceptance_input_assembler.py`

Correct reading:

- these paths may remain useful;
- none of them should be read as the current public release claim surface.

## Speculation

- Removing every rc1 artifact now.
- Deleting legacy fallback coverage before all regression consumers are retired.
- Treating compatibility validation paths as if they were canonical release packaging.
- Reinterpreting historical rc1 decisions as the current release posture.

## Outcome

- `B02`: narrowed, still open
- `B06`: narrowed, still open
- repo-wide release posture counts unchanged
- public-current release surfaces are cleaner because rc1 language is no longer needed there

## Boundary

This cleanup does not:

- change equations, priors, or inference
- change Paper 2 scientific thresholds or benchmark design
- delete useful regression paths
- upgrade any historical or compatibility path into a current release claim
