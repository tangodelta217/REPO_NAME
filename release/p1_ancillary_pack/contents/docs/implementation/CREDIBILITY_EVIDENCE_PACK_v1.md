# Credibility Evidence Pack v1

## Purpose

This pack gives one canonical answer to:

- what the repo supports;
- under which context of use;
- through which contracts, runtime surfaces, and tests;
- with which explicit limits and blocked claims.

The machine-readable companion is:

- `data/contracts/credibility_evidence_index_v1.json`

This pack consolidates existing evidence.
It does not reopen the scientific canon, unfreeze clinical claims, or change runtime dynamics.

## Evidence Established

- The repo release scope remains `internal_research_v1_non_clinical`.
- `remaining_p0_count = 0` in the current release posture.
- `COU_CLINICAL_DECISION_SUPPORT` remains explicitly `blocked`.
- Public output statuses, individual ranking eligibility, and Paper 2 release gating are machine-readable.
- Frozen prior provenance and line-by-line lineage are now both machine-readable.
- Pilot capture, device provenance, ortho-k washout, and no-claim boundaries are already enforced by runtime/docs/tests rather than prose alone.
- Site/device qualification and a deidentified pilot starter packet are now explicit governed surfaces rather than residual planning notes.

## Working Hypothesis

- One explicit credibility pack reduces overclaim risk more effectively than dispersing the same evidence across release docs, pilot docs, provenance notes, and Paper 1 claim ledgers.
- A small machine-readable index is enough for auditability here; a larger governance refactor is not needed in this prompt.

## Design Decision

- The canonical credibility pack for this repo version is the pair:
  - `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md`
  - `data/contracts/credibility_evidence_index_v1.json`
- `src/myopia_twin/governance/evidence_index.py` is the loader for the new index.
- This pack aggregates existing posture/contracts/policies. It does not replace:
  - `data/contracts/release_posture_status_v1.json`
  - `data/contracts/context_of_use_registry_v1.json`
  - `data/contracts/release_gate_registry_v1.json`

## Speculation

- Reclassifying current `partial` contexts as `allowed` without more site/device evidence.
- Presenting synthetic bundles as clinical validation.
- Treating lineaged frozen priors as transportable clinical norms.
- Treating model-conditioned ranking as clinically settled therapeutic advice.

## Repo Answer In One Page

### Allowed

- `COU_THEORY_DISSEMINATION`
- `COU_SYNTHETIC_BENCHMARK`

### Partial

- `COU_PILOT_DATA_INGESTION`
- `COU_INDIVIDUAL_RESEARCH_REPORT`

### Blocked

- `COU_CLINICAL_DECISION_SUPPORT`

Correct reading:

- the repo is usable for bounded internal research, theory communication, synthetic benchmarking, and support-aware research reporting;
- it is not clinically ready and not a care-facing decision engine.

## What Supports That Answer

### Context-of-use posture

The machine-readable authority is:

- `data/contracts/context_of_use_registry_v1.json`
- `data/contracts/release_posture_status_v1.json`

The index includes every `COU_*` entry with:

- status;
- blocked claims;
- residual blockers;
- verifying artifacts and tests.

### Release gates

The machine-readable authority is:

- `data/contracts/release_gate_registry_v1.json`

The pack consolidates four release-facing gate surfaces:

- public output status semantics;
- individual ranking support gate;
- Paper 2 artifact release gate;
- local-first release runner.

These surfaces answer:

- when public outputs can be called `supported`;
- when ranking must abstain or degrade;
- when Paper 2 release must fail closed;
- which release-facing claims remain blocked locally.

### Prior lineage and provenance

The pack consolidates:

- `data/priors/frozen_population_v1_provenance.json`
- `data/priors/frozen_population_v1_lineage.json`
- `data/priors/frozen_runtime_terms_v1_lineage.json`

Covered families in the index:

- reference anchors and nominal population scalars;
- `beta_C` and `beta_N` signatures;
- child parameter boxes;
- `beta_C` sensitivity library;
- runtime closure terms outside the population JSON.

Correct reading:

- frozen terms are auditable and unit/time-basis explicit;
- they are still mostly `design_choice` operating-point closures, not clinical constants.

### Bundle contracts

The pack separates two governed release surfaces:

- Paper 2 acceptance governance release package
- synthetic Paper 2 release bundle

The acceptance release is enforced by:

- `src/myopia_twin/paper2/release_builder.py`
- release and collection schemas
- fail-closed artifact validation

The synthetic bundle is enforced by:

- `src/myopia_twin/paper2/release_bundle.py`
- `src/myopia_twin/paper2/bundle_contract.py`
- schema-validated bundle manifests and checksums

Neither surface authorizes clinical validation or care claims.

### Pilot and clinical policy boundaries

The pack consolidates three policy surfaces:

- pilot measurement protocol
- device harmonization policy
- ortho-k washout/canonicality policy

These policies answer:

- what the canonical pair is;
- what provenance is mandatory;
- when mixed-device data requires review or blocks canonical use;
- when post-ortho-k SE/K cannot be read as native.

### No-claims that stay central

The pack freezes two repo-wide no-claim boundaries from Paper 1:

- no claim of clinical validation or care readiness
- no claim of clinically settled therapeutic ranking

Those boundaries are not only manuscript notes.
They are reinforced by:

- blocked `COU_CLINICAL_DECISION_SUPPORT`
- release runner checks
- runtime/report disclaimers
- counterfactual policy and release-gate semantics

## Residuals Still Open

This pack does not erase residual work already recorded in posture.

Open residuals that still matter:

- `B02`: older historical release-facing language still needs fuller isolation from current posture.
- `B06`: Paper 2 release is governed, but non-release compatibility residue still exists around collection tooling.
- `COU_PILOT_DATA_INGESTION` remains `partial` because local site execution and an adjudicated canonical pilot freeze do not yet exist.

Prompt-local conclusion:

- the repo can now answer what it supports and what it does not support from one bounded pack;
- the next highest-value step is no longer prior traceability or site/device policy closure;
- remaining governance work is narrower and should not be confused with clinical readiness.

## How To Use This Pack

Use the machine-readable index when you need:

- item-by-item status lookup;
- blocked claims by surface;
- source/test pointers for audits.

Use this markdown when you need:

- a human-readable repo-level credibility summary;
- one place to explain allowed / partial / blocked use without scattered prose.

## Boundary

This pack does not authorize:

- clinical decision support;
- care recommendations;
- external validation claims;
- causal interpretation of model-conditioned counterfactuals;
- reinterpretation of frozen priors as universal clinical norms.
