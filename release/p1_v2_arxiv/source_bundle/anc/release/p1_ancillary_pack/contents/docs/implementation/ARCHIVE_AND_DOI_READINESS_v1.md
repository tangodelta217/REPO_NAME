# Archive And DOI Readiness v1

## Purpose

Freeze one explicit archive/DOI-readiness surface for the repo without inventing:

- DOI
- software license
- canonical repository URL
- archive route
- affiliations or other metadata not already verifiable in-repo

The machine-readable companion is:

- `data/contracts/archive_readiness_status_v1.json`

## Evidence Established

- `CITATION.cff`, `codemeta.json`, `src/myopia_twin.__version__`, and `pyproject.toml` are already synchronized at `0.1.0`.
- The repo already has bounded research-software citation metadata and explicit placeholder handling for unresolved repository/archive facts.
- Paper 2 release packaging already has:
  - schema-backed bundle manifests;
  - checksum inventories;
  - a minimal RO-Crate profile;
  - a machine-readable surface-conformance contract.
- The repo still has no explicit top-level software license file.
- The repo still exposes `HUMAN_INPUT_REQUIRED_REPOSITORY_URL` instead of a fixed canonical repository URL.
- No DOI, archive identifier, or final deposit route is frozen in the repo.

## Working Hypothesis

- The repo is beyond “metadata absent” and beyond “archive packaging absent”.
- The honest current state is that metadata and packaging are internally consistent, but archive deposition metadata is not yet sufficiently closed to support `.zenodo.json` or DOI-readiness claims.

## Design Decision

- Canonical status vocabulary for this layer:
  - `metadata_ready_not_archivable`
  - `archive_ready_no_doi`
  - `doi_ready_pending_manual_archive_step`
  - `archive_blocked`
- Final status for the current repo state: `metadata_ready_not_archivable`.
- Reason:
  - metadata is consistent;
  - archive-facing release packaging exists;
  - but explicit `license` and `canonical_repo_url` remain unresolved, so archive deposition metadata cannot be closed honestly.

## Explicit Answers

### 1. What is already ready?

Already ready:

- citation metadata consistency
- public version consistency
- explicit research-only boundary wording
- Paper 2 RO-Crate minimum profile
- Paper 2 manifest/checksum/conformance packaging

### 2. What still blocks real DOI/archive closure?

Still missing:

- explicit software license decision
- canonical repository URL
- fixed archive route / manual deposition target
- enough verified fields to create `.zenodo.json` honestly

### 3. Why this is not `archive_blocked`

It is not `archive_blocked` because:

- the current metadata does not drift internally;
- release packaging surfaces are already governed and machine-actionable;
- the current limitation is missing manual/archive facts, not broken packaging.

### 4. Why this is not `archive_ready_no_doi`

It is not `archive_ready_no_doi` because:

- archive-ready deposition metadata still requires a license and canonical repository URL;
- without those, even a DOI-less archive route cannot be declared honestly as ready.

## Current Status Matrix

| Surface | Current reading | Status |
|---|---|---|
| `CITATION.cff` vs `codemeta.json` | consistent | pass |
| Public version | `0.1.0` consistent across package and metadata | pass |
| License | explicit absence, no invented value | unresolved_blocker |
| Canonical repo URL | explicit placeholder only | unresolved_blocker |
| RO-Crate / Paper 2 conformance | present and tested | pass |
| Checksums / manifests | present and tested | pass |
| `.zenodo.json` readiness | insufficient facts | not_supported_yet |

## Boundary

This layer does not imply:

- DOI already assigned
- repository already archived publicly
- open-source licensing already granted
- archive publication route already chosen
- any change to scientific or clinical posture
