# Release Blockers Audit v2

## Scope

Rebaseline of `B01..B07` after:

- `P002_CANONICAL_CONTRACT_CUTOVER`
- machine-readable release gates
- pilot/QC closure
- Paper 2 governed release bundle
- external data registry sync

This document supersedes `RELEASE_BLOCKERS_AUDIT_v1.md` for current release-posture assessment.

## Executive Result

- `remaining_p0_count = 0`
- no blocker currently justifies stopping all new optional research-only layers at repo posture level
- the main residual release debt is now consolidation and hardening, not missing cutover of the canonical surface

## Truth Labels

### Evidence Established

- Every blocker below is re-evaluated against current code, docs, contracts, and tests.

### Design Decision

- Closed blockers remain listed for traceability, but do not count toward `remaining_p0_count`.

## Rebaselined Blockers

### B01. Canonical Counterfactual Contract Cutover

- `previous_severity`: `P0`
- `current_severity`: `none`
- `status`: `closed`
- `why_it_changed`:
  - the public CLI path now emits the canonical contract
  - the legacy counterfactual report surface is a shim, not a second truth
- `evidence`:
  - `src/myopia_twin/cli/report_patient.py`
  - `src/myopia_twin/reporting/output_contract.py`
  - `src/myopia_twin/report/counterfactual_report.py`
  - `tests/test_report_patient_cli.py`
  - `tests/test_counterfactual_outputs.py`
- `user_facing_risk_now`:
  - residual filename legacy only
- `scientific_risk_now`:
  - low

### B02. Legacy Quarantine Leakage Into Release Posture

- `previous_severity`: `P0`
- `current_severity`: `P1`
- `status`: `degraded_not_release_blocking`
- `why_it_changed`:
  - actual certification posture already excludes legacy from v1
  - residual leakage now lives mainly in older rc1 docs and manifests, not in the canonical gating path
- `evidence`:
  - `Makefile` `certify-v1`
  - `docs/implementation/V1_CERTIFICATION_MATRIX.md`
  - `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md`
  - `tests/test_release_manifest_v1.py`
- `remaining_problem`:
  - `docs/implementation/RELEASE_CHECKLIST_v0.1.0-rc1.md` still mentions `make test-legacy`
  - older release artifacts still reference rc1-era legacy-adjacent docs
- `fix_strategy`:
  - isolate legacy release-path language from current machine-readable posture
- `can_be_fixed_next`: `yes`

### B03. Release Gates And VVUQ Signals Split Across Too Many Artifacts

- `previous_severity`: `P1`
- `current_severity`: `none`
- `status`: `closed_by_rebaseline_artifacts`
- `why_it_changed`:
  - the repo now has an explicit machine-readable posture layer in addition to the release-gate registry
- `evidence`:
  - `data/contracts/release_gate_registry_v1.json`
  - `data/contracts/release_posture_status_v1.json`
  - `data/contracts/context_of_use_registry_v1.json`
  - `src/myopia_twin/governance/release_gates.py`
  - `src/myopia_twin/governance/release_posture.py`
- `residual_note`:
  - old rc1 docs remain, but the repo no longer needs prose inference to decide posture

### B04. Coefficient-Level Provenance Not Unified At Release Surface

- `previous_severity`: `P1`
- `current_severity`: `P2`
- `status`: `partially_closed`
- `why_it_changed`:
  - coefficient provenance is already machine-readable and runtime-loadable
- `evidence`:
  - `data/priors/frozen_population_v1_provenance.json`
  - `src/myopia_twin/governance/prior_traceability.py`
  - `docs/research/FROZEN_PRIOR_PROVENANCE_v1.md`
- `remaining_problem`:
  - no dedicated release-facing packaged provenance bundle yet

### B05. Pilot-Grade Provenance/QC Closure Not A Top-Level Release Gate

- `previous_severity`: `P1`
- `current_severity`: `P2`
- `status`: `baseline_complete_with_release_doc_residual`
- `why_it_changed`:
  - runtime and tests now enforce pilot/QC closure baseline, and the new posture artifacts reference it explicitly
- `evidence`:
  - `docs/implementation/PILOT_DATA_CLOSURE_v1.md`
  - `src/myopia_twin/io/patient_loader.py`
  - `src/myopia_twin/io/qc_rules.py`
  - `tests/test_patient_loader.py`
  - `tests/test_qc_rules.py`
- `remaining_problem`:
  - some older rc1 release-facing docs have not been fully rebased to this newer posture language

### B06. Paper 2 Artifact Governance Allows Legacy Flat Fallback

- `previous_severity`: `P1`
- `current_severity`: `P2`
- `status`: `release_block_closed_compatibility_residual`
- `why_it_changed`:
  - release-grade assembly now blocks `legacy_flat_fallback`
  - governed release bundles exist for stress and happy-path synthetic artifacts
- `evidence`:
  - `src/myopia_twin/paper2/release_builder.py`
  - `src/myopia_twin/paper2/release_bundle.py`
  - `tests/test_paper2_release_builder.py`
  - `tests/test_paper2_release_bundle.py`
  - `data/contracts/release_gate_registry_v1.json`
- `remaining_problem`:
  - collection assembly and schemas still expose `allow_legacy_flat_fallback` for compatibility tooling

### B07. External Data Registry Human-vs-Machine Drift

- `previous_severity`: `P1`
- `current_severity`: `none`
- `status`: `closed`
- `why_it_changed`:
  - doc manifests, machine-readable registry, and sync tests now fail together on drift
- `evidence`:
  - `data/external/registry.yaml`
  - `src/myopia_twin/data_registry/doc_sync.py`
  - `tests/test_registry_doc_sync.py`
  - `docs/data/REGISTRY_SYNC_POLICY_v1.md`

## Remaining P0 Count

`0`

## Ordered Residual Priorities

1. isolate legacy release-path language from current posture artifacts
2. harden Paper 2 bundle contract surface
3. package coefficient provenance more cleanly at release level

## P7-Style Optional Research Layer Gate

`allowed_by_repo_posture = true`

Interpretation:

- the repo-level release posture no longer has a `P0` blocker preventing optional research-only layers
- prompt-local scope and scientific boundaries still apply

## Brief Changelog

- `v2`: explicit post-`P002..P006` rebaseline with machine-readable posture artifacts and current blocker severities.
