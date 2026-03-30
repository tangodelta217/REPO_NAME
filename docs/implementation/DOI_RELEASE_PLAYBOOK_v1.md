# DOI Release Playbook v1

## Purpose

Describe the manual steps required to move from the current repo state to honest DOI/archive readiness.

This playbook is operational only.
It does not authorize inventing any missing metadata in advance.

## Evidence Established

- The repo already has consistent citation metadata.
- The repo already has FAIR-facing Paper 2 packaging, manifests, checksums, and RO-Crate minimum support.
- The repo does not yet freeze a software license or canonical repository URL.

## Design Decision

- Do not create `.zenodo.json` until the required fields are actually fixed in-repo.
- Do not backfill DOI fields into `CITATION.cff` or `codemeta.json` until a real archive step has completed.

## Manual Sequence

1. Fix the software license decision in the repo root.
2. Fix the canonical repository URL.
3. Decide the real archive/deposition route.
4. Re-run:
   - `python scripts/check_research_metadata.py`
   - `python scripts/check_archive_readiness.py`
5. Only after steps 1-4 are truly closed, create `.zenodo.json` if the chosen archive requires it.
6. Cut or confirm the release tag/version that will be archived.
7. Execute the manual archive/deposition step.
8. Only after the archive returns a real DOI or persistent identifier:
   - update `CITATION.cff`
   - update `codemeta.json`
   - update any archive-readiness contract/doc that references the assigned identifier

## Required Fields Before `.zenodo.json`

At minimum:

- explicit software license
- canonical repository URL
- real archive/deposition target
- stable software title and version
- verified creators metadata already intended for publication

If any of these remain unresolved, `.zenodo.json` should not be created.

## What Must Stay Honest

- no placeholder DOI
- no placeholder license
- no placeholder canonical public URL hidden as if it were final
- no archive target implied before humans choose one

## Boundary

This playbook does not:

- choose the license
- choose the repository host
- choose the archive provider
- assign a DOI
- alter the repo scientific boundary
