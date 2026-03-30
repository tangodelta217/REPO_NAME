# Release Posture Rebaseline v1

## Purpose

Freeze an explicit post-`P002` through `P006` release posture so future prompts do not need to infer go/no-go state from dispersed markdown.

This document is operational and governance-oriented.
It does not change equations, inference canon, or clinical semantics.

## Evidence Established

- The public patient-reporting path now emits the canonical reporting/output contract.
- Release gates for public statuses and Paper 2 release posture are machine-readable in `data/contracts/release_gate_registry_v1.json`.
- Pilot/QC closure is baseline-complete at runtime and test-covered.
- Governed Paper 2 release bundles exist and are reproducible.
- External dataset registry drift is now test-detectable and no longer silent.

## Design Decision

- The canonical machine-readable posture artifacts are:
  - `data/contracts/release_posture_status_v1.json`
  - `data/contracts/context_of_use_registry_v1.json`
- Legacy leakage in older rc1 docs is treated as residual documentation debt unless it still changes actual release gating.
- Optional research-only layers may proceed only when `remaining_p0_count == 0` and the prompt preserves the scientific canon.

## Rebaseline Summary

- `remaining_p0_count = 0`
- `canonical_contract_cutover_status = acceptable_shim_complete`
- `release_gates_status = active`
- `pilot_qc_closure_status = baseline_complete`
- `paper2_release_bundle_status = governed_bundle_present_contract_hardened`

## Why There Is No Remaining P0

### B01 Canonical contract cutover

Closed.

Evidence:

- `src/myopia_twin/cli/report_patient.py`
- `src/myopia_twin/reporting/output_contract.py`
- `tests/test_report_patient_cli.py`
- `tests/test_counterfactual_outputs.py`

### B02 Legacy leakage into release posture

No longer `P0`.

Evidence:

- `make certify-v1` does not invoke `make test-legacy`.
- `docs/implementation/V1_CERTIFICATION_MATRIX.md` marks legacy explicitly out of v1 certification scope.
- `tests/test_release_manifest_v1.py` still certifies an internal research rc1 posture with legacy out of scope.

Residual issue:

- older rc1 docs still mention `make test-legacy` in generic release walkthrough language.
- that is documentation leakage and should be isolated, but it no longer blocks the release posture machine-readably.

## Remaining Non-P0 Work

### P1 residual

- `legacy quarantine / deprecation`
  - still needs explicit isolation in older release-facing rc1 docs and manifests.

### P2 residuals

- coefficient provenance packaging as a release-facing bundle surface.
- pilot/QC closure normalization across older rc1 release docs.
- Paper 2 compatibility-layer cleanup around `legacy_flat_fallback`.
- local-first execution of release posture and release gates over concrete repo outputs.

## Context-Of-Use Posture

The repo is currently positioned as:

- allowed for theory dissemination;
- allowed for synthetic benchmark/release bundles;
- partial for pilot data ingestion;
- partial for individual research reports;
- blocked for clinical decision support.

The machine-readable authority is:

- `data/contracts/context_of_use_registry_v1.json`

## P7-Style Optional Research Layers

After this rebaseline, the release posture no longer blocks opening new **research-only**, **optional**, **non-causal** layers solely because of unresolved `P0` release debt.

That does **not** waive prompt-local preconditions.
It only means the repo-level posture no longer has a `P0` blocker preventing such work.

## Boundary

This rebaseline does not imply:

- clinical readiness;
- external validation;
- release of clinical decision support;
- causal interpretability beyond current model-conditioned outputs.
