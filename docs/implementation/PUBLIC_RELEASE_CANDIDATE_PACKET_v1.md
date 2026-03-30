# Public Release Candidate Packet v1

## Purpose

Freeze one explicit public release-candidate reading for the repo so it can answer, without scattered prose:

- what could already be exposed as a bounded companion release;
- what still blocks an honest public software release candidate;
- which claims remain blocked even if the packet is assembled.

The machine-readable companion is:

- `data/contracts/public_release_candidate_status_v1.json`

This packet does not invent:

- DOI
- software license
- canonical public repository URL
- archive publication route
- clinical readiness
- validated multimodal translator claims

## Evidence Established

- Research-software metadata exists and is internally consistent across `CITATION.cff`, `codemeta.json`, `pyproject.toml`, and `src/myopia_twin/__init__.py`.
- The repo already has a machine-readable credibility pack, release posture, archive-readiness status, and Paper 2 surface-conformance contract.
- Paper 2 bundle packaging and RO-Crate profile are already present as research-only artifact packaging.
- Pilot/site/device policies and multimodal gate status are already governed and referenceable.
- `COU_CLINICAL_DECISION_SUPPORT` remains `blocked`.
- The raw/summarized multimodal translator remains bounded and research-only; it is not validated and must not be publicized as such.

## Working Hypothesis

- The repo can assemble a coherent public-facing release-candidate packet before DOI assignment, but only if it does not hide missing legal/archive facts.
- Missing `license` and missing `canonical_repo_url` are strong enough blockers to keep the current RC status blocked, even though most technical and governance surfaces are already packet-ready.

## Design Decision

- Canonical RC status vocabulary:
  - `release_candidate_blocked`
  - `release_candidate_ready_no_doi`
  - `release_candidate_ready_pending_manual_archive_step`
- Current repo status: `release_candidate_blocked`
- Reason:
  - the packet surface itself is mature enough to assemble;
  - but the repo still lacks an explicit software license and a fixed canonical repository URL;
  - therefore it must not present itself as an honest public software release candidate yet.

## Explicit Answers

### 1. What could already be published as companion material?

Already publishable as bounded companion material:

- research-software metadata with explicit placeholders and no invented DOI/license/URL;
- credibility evidence pack and release posture;
- Paper 2 bundle contract and minimal RO-Crate profile;
- pilot/site/device policy docs;
- multimodal gate and evaluation docs, but only as research-only and non-causal surfaces.

Correct reading:

- these can be exposed as repo documentation and governed companion materials;
- they do not yet justify claiming a public software release is archive-ready.

### 2. What still blocks an honest public RC?

Current blockers:

- missing explicit software license
- missing canonical repository URL
- missing fixed manual archive route

These are external/publication blockers, not scientific-runtime blockers.

### 3. What remains blocked even after assembling this packet?

Still blocked:

- clinical decision support
- clinical readiness / validation claims
- DOI-already-assigned claims
- license-already-fixed claims
- canonical public repository URL claims
- validated multimodal translator claims
- causal or therapeutic claims from multimodal sidecars

## Packet Contents

The public RC packet must include or reference:

### Software metadata

- `CITATION.cff`
- `codemeta.json`
- `docs/implementation/RESEARCH_SOFTWARE_METADATA_PACK_v1.md`

### Credibility and posture

- `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md`
- `docs/implementation/RELEASE_POSTURE_REBASELINE_v2.md`
- `data/contracts/release_posture_status_v1.json`
- `data/contracts/credibility_evidence_index_v1.json`

### Archive / public-release boundary

- `docs/implementation/ARCHIVE_AND_DOI_READINESS_v1.md`
- `data/contracts/archive_readiness_status_v1.json`

### Paper 2 release packaging

- `docs/implementation/PAPER2_BUNDLE_CONTRACT_v1.md`
- `docs/implementation/PAPER2_ROCRATE_PROFILE_v1.md`
- `data/contracts/paper2_release_surface_conformance_v1.json`

### Pilot/site policy surfaces

- `docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md`
- `docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md`
- `docs/clinical/PILOT_SITE_OPENING_CHECKLIST_v1.md`
- `docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md`

### Multimodal bounded surface

- `docs/implementation/MULTIMODAL_TRANSLATOR_GATE_SUPERSESSION_v2.md`
- `docs/research/MULTIMODAL_RAW_TRANSLATORS_v1.md`
- `docs/research/MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL_v1.md`
- `data/contracts/multimodal_translator_gate_status_v2.json`

### Release checks

- `scripts/run_release_gate_check.sh`
- `scripts/check_research_metadata.py`
- `scripts/check_archive_readiness.py`

## Current RC Matrix

| Surface | Current reading | Status |
|---|---|---|
| Software metadata consistency | present and synchronized | pass |
| Credibility pack | present and machine-readable | pass |
| Release posture | present and non-clinical | pass |
| Paper 2 contract / RO-Crate | present and research-only | pass |
| Pilot/site policy packet | present and governed | pass |
| Multimodal translator boundary | present and research-only bounded | pass |
| Explicit software license | absent | blocker |
| Canonical repository URL | absent | blocker |
| DOI / archive route | absent by design | pending_external |

## What Should Not Be Published Yet

Do not publish yet as a final public software release:

- a canonical software archive release
- a DOI-backed software record
- any statement implying licensing is already settled
- any statement implying canonical public repo URL is already fixed
- any statement implying clinical readiness or decision support
- any statement implying the raw translator is validated

## Boundary

Assembling this packet does not imply:

- archive completion
- DOI assignment
- open-source licensing already granted
- public distribution terms already settled
- clinical decision support
- validated multimodal sidecar use
