# P1 Manuscript Changelog vfinal

## Purpose

Record the final manuscript-surface and package-surface change posture for the `P1` closeout passes tied to points 1 through 5.

This changelog is editorial only.
It does not reopen science, bibliography content, equations, or proof claims.

## Evidence Established

- The active manuscript source now contains the status line:
  - `final human review completed; bibliography hardened; proof-status and repo-facing-language decisions frozen; submission package, arXiv source bundle, and ancillary selection frozen; not yet for external submission pending final human declaration and portal-entry confirmation`
- The current source line is aligned with:
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `papers/paper1/submission/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
- The target-neutral submission bundle, arXiv source bundle, and ancillary companion pack are now separate frozen surfaces rather than one mixed editorial directory.
- The package still does not claim DOI assignment, license freeze, canonical public repository URL freeze, or public software release completion.

## Working Hypothesis

- No scientific manuscript rewrite is needed after point5.
- The remaining risk is human submission metadata and declaration closure, not manuscript or package drift.

## Design Decision

- Freeze `P1_v2` as the active manuscript surface.
- Freeze `papers/paper1/submission_bundle/` as the target-neutral editorial package.
- Freeze `release/p1_v2_arxiv/` as the clean source-compilation package.
- Freeze `release/p1_ancillary_pack/` as the bounded governed companion pack.
- Keep `external_submission_ready = false` until the remaining human-gated fields are confirmed.

## Speculation

- A later human-approved prompt may promote the package to a portal-ready external submission state without changing the scientific manuscript.
- Any such promotion should be treated as a separate event from the point5 package freeze.

## Changes Applied In This Pass

### Package Audit And Assembly

- Added `papers/paper1/submission/P1_FINAL_SUBMISSION_PACKAGE_AUDIT_v1.md`.
- Added `papers/paper1/submission/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md`.
- Rebuilt `papers/paper1/submission_bundle/` as a curated package with:
  - the compiled `P1_v2_main.pdf`
  - portal-facing editorial inputs
  - audit/status surfaces
  - the frozen arXiv and ancillary manifests

### Portal-Facing Surfaces

- Rewrote `P1_PORTAL_UPLOAD_MAP.md` so it reflects the active `P1_v2` package rather than earlier planning surfaces.
- Rewrote `P1_FINAL_FILE_NAMING_PLAN.md` to freeze current package names and to avoid inventing nonexistent figure/table uploads.
- Rewrote `P1_UPLOAD_ORDER_CHECKLIST.md` so it reflects the actual main submission, arXiv bundle, and ancillary split.
- Updated `papers/paper1/manuscript/P1_TITLE_PAGE.md` counts so they match the active `P1_v2` package rather than historical figure-planning notes.

### Manuscript Synchronization

- Updated the live manuscript status line in `papers/paper1/p1_v2/P1_v2_main.tex`.
- Updated `papers/paper1/submission/P1_STATUS_LINE_OPTIONS_v1.md` so the active recommendation matches point5 closure.

### Ancillary And Source Cleanup

- Tightened the ancillary selection by excluding operational pilot starter/opening packets that were broader than the bounded Paper 1 companion purpose.
- Updated `scripts/build_p1_ancillary_pack.py` to rebuild from a clean directory and avoid stale-file carryover.
- Rebuilt the ancillary pack and arXiv source package so both manifests match the active manuscript/package state.

## Explicit Non-Changes

- No equations changed.
- No proofs changed.
- No bibliography content changed.
- No new standalone figure assets were invented.
- No DOI, canonical public repository URL, software-license freeze, archive completion, validated software, clinical readiness, or external submission readiness claim was introduced.

## Residual External Blockers Preserved

- final corresponding-author signature
- final funding and COI wording
- final AI-use route selection
- final data/code availability route selection
- portal-entry confirmation of submission-side fields

## Result

This pass closes point5 honestly: the final submission package, ancillary selection, and source bundle are frozen and synchronized, while `external_submission_ready` remains false pending the remaining human-gated submission actions.
