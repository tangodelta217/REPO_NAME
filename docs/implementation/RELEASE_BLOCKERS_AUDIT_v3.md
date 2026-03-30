# Release Blockers Audit v3

## Scope

Rebaseline of `B01..B07` after:

- `P014_PRIOR_NUMERIC_TRACEABILITY_HARDENING`
- `P015_CREDIBILITY_EVIDENCE_PACK_V1`
- `P016_SITE_DEVICE_QUALIFICATION_AND_HARMONIZATION`
- `P017_PILOT_SITE_STARTER_PACKET`
- `P018_LOCAL_RECALIBRATION_SCAFFOLD_NO_DATA`

This document supersedes `RELEASE_BLOCKERS_AUDIT_v2.md` for current release-posture assessment.

## Executive Result

- `remaining_p0_count = 0`
- `remaining_p1_count = 1`
- `remaining_p2_count = 1`
- the repo-level release posture is still open for bounded research-only layers
- the residual governance debt is now narrower:
  - `B02` legacy rc1 release-language isolation
  - `B06` non-release Paper 2 compatibility residue

## Truth Labels

### Evidence Established

- Every blocker below is re-evaluated against current code, docs, contracts, and tests.
- `P014` closed line-by-line lineage for frozen population leaves and runtime closure terms.
- `P016` closed a machine-readable site/device harmonization and qualification policy.
- `P017` closed a deidentified, schema-validated pilot site starter packet.
- `P018` added recalibration planning boundaries without changing the frozen runtime.

### Design Decision

- Repo-level release blockers are re-scored for the current non-clinical research scope.
- Context-specific limitations that still require local execution or real cohorts are tracked in `COU_*` posture and credibility artifacts, not inflated into repo-wide release blockers unless they actually block the release posture.

## Rebaselined Blockers

### B01. Canonical Counterfactual Contract Cutover

- `previous_severity`: `P0`
- `current_severity`: `none`
- `status`: `closed`
- `why_it_changed`:
  - the public CLI path continues to emit the canonical contract
  - legacy report paths remain shims rather than a second truth
- `evidence`:
  - `src/myopia_twin/cli/report_patient.py`
  - `src/myopia_twin/reporting/output_contract.py`
  - `src/myopia_twin/report/counterfactual_report.py`
  - `tests/test_report_patient_cli.py`
  - `tests/test_counterfactual_outputs.py`

### B02. Legacy Quarantine Leakage Into Release Posture

- `previous_severity`: `P0`
- `current_severity`: `P1`
- `status`: `degraded_not_release_blocking`
- `why_it_changed`:
  - actual certification posture still excludes legacy from v1
  - the remaining problem is older rc1 release walkthrough language, not the machine-readable posture path
- `evidence`:
  - `Makefile`
  - `docs/implementation/V1_CERTIFICATION_MATRIX.md`
  - `docs/implementation/RELEASE_CHECKLIST_v0.1.0-rc1.md`
  - `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md`
  - `tests/test_release_manifest_v1.py`
- `remaining_problem`:
  - older rc1 docs still over-share `legacy` in generic release walkthroughs

### B03. Release Gates And VVUQ Signals Split Across Too Many Artifacts

- `previous_severity`: `P1`
- `current_severity`: `none`
- `status`: `closed_by_machine_readable_rebaseline`
- `why_it_changed`:
  - release posture, gates, COU, and release runner remain machine-readable and test-backed
- `evidence`:
  - `data/contracts/release_gate_registry_v1.json`
  - `data/contracts/release_posture_status_v1.json`
  - `data/contracts/context_of_use_registry_v1.json`
  - `src/myopia_twin/governance/release_gates.py`
  - `src/myopia_twin/governance/release_posture.py`
  - `src/myopia_twin/governance/release_runner.py`

### B04. Coefficient-Level Provenance Not Unified At Release Surface

- `previous_severity`: `P1`
- `current_severity`: `none`
- `status`: `closed_by_lineage_and_credibility_pack`
- `why_it_changed`:
  - frozen population leaves now have coefficient-level lineage
  - runtime-only frozen terms now have explicit lineage with units and time basis
  - the credibility evidence pack now cites those artifacts as release-facing audit surfaces instead of leaving provenance only as family-level notes
- `evidence`:
  - `data/priors/frozen_population_v1_lineage.json`
  - `data/priors/frozen_runtime_terms_v1_lineage.json`
  - `src/myopia_twin/governance/prior_lineage.py`
  - `docs/implementation/PRIOR_NUMERIC_TRACEABILITY_v1.md`
  - `data/contracts/credibility_evidence_index_v1.json`
  - `tests/test_prior_lineage.py`

### B05. Pilot-Grade Provenance/QC Closure Not A Top-Level Release Gate

- `previous_severity`: `P1`
- `current_severity`: `none`
- `status`: `closed_for_repo_scope_with_local_execution_residual`
- `why_it_changed`:
  - pilot intake is no longer only baseline-complete at repo level
  - the repo now has a machine-readable device harmonization policy, qualification schema/example, and a validated starter packet for site opening artifacts
  - the remaining limitations are local execution and real-cohort adjudication, which belong to `COU_PILOT_DATA_INGESTION` posture rather than repo-wide release blocking
- `evidence`:
  - `docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md`
  - `data/contracts/device_harmonization_policy_v1.json`
  - `data/schemas/site_device_qualification.schema.json`
  - `src/myopia_twin/io/device_harmonization.py`
  - `docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md`
  - `data/schemas/pilot_site_packet.schema.json`
  - `src/myopia_twin/io/pilot_site_packet.py`
  - `tests/test_device_harmonization_policy.py`
  - `tests/test_pilot_site_packet.py`
- `remaining_problem`:
  - real site qualification still must be instantiated locally
  - no adjudicated canonical pilot freeze exists yet

### B06. Paper 2 Artifact Governance Allows Legacy Flat Fallback

- `previous_severity`: `P1`
- `current_severity`: `P2`
- `status`: `release_block_closed_compatibility_residual`
- `why_it_changed`:
  - release-grade assembly still fail-closes on `legacy_flat_fallback`
  - the remaining residue is compatibility-oriented collection tooling outside the release path
- `evidence`:
  - `src/myopia_twin/paper2/release_builder.py`
  - `src/myopia_twin/paper2/acceptance_input_assembler.py`
  - `src/myopia_twin/paper2/release_bundle.py`
  - `src/myopia_twin/paper2/bundle_contract.py`
  - `tests/test_paper2_release_builder.py`
  - `tests/test_paper2_release_bundle.py`
  - `tests/test_paper2_bundle_contract.py`
  - `data/contracts/release_gate_registry_v1.json`

### B07. External Data Registry Human-vs-Machine Drift

- `previous_severity`: `P1`
- `current_severity`: `none`
- `status`: `closed`
- `why_it_changed`:
  - docs, machine-readable registry, and sync tests still move together
- `evidence`:
  - `data/external/registry.yaml`
  - `src/myopia_twin/data_registry/doc_sync.py`
  - `tests/test_registry_doc_sync.py`
  - `docs/data/REGISTRY_SYNC_POLICY_v1.md`

## Residuals Closed By P014-P018

- `B04` is closed:
  - line-by-line lineage now covers population leaves and runtime closure terms
  - `units` and `time_basis` are explicit at the term level
- `B05` is closed at repo release-surface level:
  - site/device qualification policy is machine-readable
  - the starter packet is schema-validated and deidentified
  - the remaining gap is local execution, not missing repo governance

## Residuals Still Open

- `B02` remains open at `P1`
- `B06` remains open at `P2`

These are the only release-blocker families still open for the current repo scope.

## Context-Of-Use Implication

`COU_PILOT_DATA_INGESTION` should remain `partial`.

Reason:

- the repo now supports deidentified pilot intake with QC/provenance, device policy, and starter-packet artifacts;
- but real site qualification still needs local completion and human review;
- no adjudicated canonical pilot freeze exists yet.

## Multimodal Translator Implication

The `P013` decision `defer_until_traceability` is only **partially** superseded.

What is now materially satisfied:

- numeric traceability closure
- site/device policy closure
- starter-packet closure

What is still not materially satisfied:

- a real adjudicated canonical pilot freeze with retained canonical cases sufficient to evaluate raw-sidecar transport honestly

So the original `traceability` reason is no longer the main blocker, but the translator decision is not yet fully superseded into `implement_now`.

## Ordered Residual Priorities

1. isolate legacy rc1 release language from current posture (`B02`)
2. reduce Paper 2 compatibility residue outside the release path (`B06`)
3. keep pilot COU explicitly `partial` until local site execution and a real adjudicated canonical freeze exist

## P7-Style Optional Research Layer Gate

`allowed_by_repo_posture = true`

Interpretation:

- the repo-level posture still does not record any `P0` blocker
- that does not waive translator-local preconditions or real-cohort requirements

