# Release Posture Rebaseline v2

## Purpose

Freeze an explicit post-`P014` through `P018` release posture so the repo does not keep stale residuals after numeric lineage, credibility packaging, site/device qualification, starter-packet closure, and recalibration scaffolding.

This document is operational and governance-oriented.
It does not change equations, inference canon, or clinical semantics.

## Evidence Established

- Frozen prior lineage is now coefficient-level and runtime-term-complete.
- The credibility pack is machine-readable and can cite release posture, COU, lineage, policy, and no-claim boundaries from one index.
- Site/device qualification and harmonization are now governed by a machine-readable policy and runtime helper.
- A deidentified, schema-validated pilot site starter packet now exists.
- The recalibration scaffold is explicitly bounded as planning infrastructure only.
- `COU_CLINICAL_DECISION_SUPPORT` remains blocked.

## Design Decision

- The canonical machine-readable posture artifacts remain:
  - `data/contracts/release_posture_status_v1.json`
  - `data/contracts/context_of_use_registry_v1.json`
- `B04` and `B05` no longer remain open release-blocker families for the current repo scope.
- `COU_PILOT_DATA_INGESTION` remains `partial` even though `B05` closes, because local site execution and a real adjudicated canonical freeze are still absent.
- Optional research-only layers remain repo-posture-unblocked only when prompt-local scientific preconditions are also satisfied.

## Rebaseline Summary

- `remaining_p0_count = 0`
- `remaining_p1_count = 1`
- `remaining_p2_count = 1`
- `canonical_contract_cutover_status = acceptable_shim_complete`
- `release_gates_status = active`
- `pilot_qc_closure_status = site_policy_and_starter_packet_closed_research_only`
- `paper2_release_bundle_status = governed_bundle_present_contract_hardened`

## Residuals Closed Since v1

### B04 coefficient-level provenance packaging

Closed.

Evidence:

- `data/priors/frozen_population_v1_lineage.json`
- `data/priors/frozen_runtime_terms_v1_lineage.json`
- `src/myopia_twin/governance/prior_lineage.py`
- `docs/implementation/PRIOR_NUMERIC_TRACEABILITY_v1.md`
- `tests/test_prior_lineage.py`

### B05 pilot-grade provenance/QC release-surface closure

Closed for the current repo scope.

Evidence:

- `docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md`
- `data/contracts/device_harmonization_policy_v1.json`
- `src/myopia_twin/io/device_harmonization.py`
- `docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md`
- `data/schemas/pilot_site_packet.schema.json`
- `src/myopia_twin/io/pilot_site_packet.py`
- `tests/test_device_harmonization_policy.py`
- `tests/test_pilot_site_packet.py`

Important boundary:

- this does not mean a real site has been opened or that a canonical pilot freeze exists;
- it means the repo now exposes the required governed artifacts instead of leaving that surface as residual release debt.

## Residuals Still Open

### B02 legacy leakage into release posture

Still open at `P1`.

The remaining problem is older historical release-facing language, not the machine-readable posture path.

### B06 Paper 2 compatibility residue

Still open at `P2`.

The release path is fail-closed, but compatibility-oriented collection tooling still exposes non-release residue.

## Context-Of-Use Posture

The repo is currently positioned as:

- allowed for theory dissemination
- allowed for synthetic benchmark/release bundles
- partial for pilot data ingestion
- partial for individual research reports
- blocked for clinical decision support

### Why `COU_PILOT_DATA_INGESTION` remains partial

Because the repo now has:

- provenance/QC gates
- device harmonization policy
- qualification artifacts
- a validated site starter packet

but still does not have:

- local site execution/sign-off already completed
- an adjudicated canonical pilot freeze
- any clinical intake certification claim

So the correct posture is still `partial`, with human review required.

## P013 Multimodal Recheck Implication

The `defer_until_traceability` conclusion from `P013` is no longer supported by the same residuals it originally cited.

What is now materially satisfied:

- line-by-line numeric traceability
- release-facing credibility packaging
- site/device qualification policy
- pilot starter-packet closure

What still blocks treating that decision as fully superseded:

- lack of a real adjudicated canonical pilot freeze
- continued `partial` pilot COU with human review

So `P013` is materially superseded **in part**, but not fully superseded into `implement_now`.

## Boundary

This rebaseline does not imply:

- clinical readiness
- external validation
- release of clinical decision support
- a green light to implement raw multimodal translators without a prompt-local scientific gate
- any change to the canonical core dynamics
