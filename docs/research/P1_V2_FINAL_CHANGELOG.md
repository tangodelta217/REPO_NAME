# P1 v2 Final Changelog

## Purpose

This document freezes the final editorial and packaging work applied to `P1_v2`
through point5 final submission-package assembly.

It is not a scientific changelog for the model.
It records manuscript-surface and package-surface closure only.

## Scope of This Pass

- tone and clarity cleanup only
- no reopening of equations, priors, inference policy, or claim surface
- no new validation, archive, DOI, license, or clinical-readiness facts
- no new external references unless they are explicitly cited in the live manuscript source and independently verified
- no conversion of submission packaging into public-release packaging

## Final Editorial And Packaging Adjustments

### Manuscript Status Surface

- The live manuscript status line now states:
  - `final human review completed; bibliography hardened; proof-status and repo-facing-language decisions frozen; submission package, arXiv source bundle, and ancillary selection frozen; not yet for external submission pending final human declaration and portal-entry confirmation`
- This closes the repo-side package assembly without promoting `external_submission_ready`.

### Submission Package Freeze

- Added `papers/paper1/submission/P1_FINAL_SUBMISSION_PACKAGE_AUDIT_v1.md`.
- Added `papers/paper1/submission/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md`.
- Rebuilt `papers/paper1/submission_bundle/` as a curated target-neutral package centered on:
  - `P1_v2_main.pdf`
  - portal-facing editorial inputs
  - audit/status surfaces
  - frozen manifests for the arXiv bundle and ancillary pack
- Removed the prior submission-bundle posture where historical planning docs dominated the package.

### Portal-Facing Editorial Surfaces

- Rewrote `P1_PORTAL_UPLOAD_MAP.md` so it now tracks the active `P1_v2` package rather than the older `P1_MASTER.md` manuscript path.
- Rewrote `P1_FINAL_FILE_NAMING_PLAN.md` so it freezes actual current package names and explicitly avoids inventing standalone figure/table names.
- Rewrote `P1_UPLOAD_ORDER_CHECKLIST.md` so it reflects the real package boundary:
  - main manuscript PDF
  - separate arXiv source bundle
  - separate ancillary companion pack

### Ancillary Pack Freeze

- Tightened `data/contracts/p1_artifact_index_v1.json` so the ancillary pack keeps bounded pilot-policy surfaces and excludes operational starter/opening packets.
- Rebuilt `release/p1_ancillary_pack/` from a clean directory to prevent stale-file carryover.
- Kept the ancillary pack research-only, non-clinical, and non-causal.

### arXiv Source Bundle Freeze

- Rebuilt `release/p1_v2_arxiv/` from the live manuscript state after the point5 status-line synchronization.
- Kept the source bundle clean of build artifacts and synchronized to the active manuscript text.

## What Did Not Change

- deterministic three-state backbone
- provenance-aware observation semantics
- set-valued inference and abstention semantics
- orthokeratology direct optical/corneal channel reading
- multimodal as restriction, not dynamics
- blocked claims for clinical decision support, validated multimodal translation, therapeutic superiority, causal ranking, and archive/public-release closure
- the honesty of the availability boundary, which still does not claim DOI, archive completion, canonical public repository URL freeze, or software-license closure

## Compile And Validation Result

- local stack: `pdflatex`
- compile route: two-pass local build from `papers/paper1/p1_v2/`
- package validation:
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `pytest -q tests/test_p1_arxiv_package.py tests/test_p1_submission_status.py`
  - `pytest -q tests/test_archive_readiness.py tests/test_public_release_candidate_packet.py`
- current status:
  - local manuscript compile succeeds
  - arXiv source package rebuild succeeds
  - ancillary pack rebuild succeeds
  - submission bundle rebuild succeeds

## Human Review Boundary

Points 1 through 5 are now closed inside the repo.
This pass still leaves later human/external actions such as:

- final corresponding-author signoff
- final declaration values
- final availability-route choice
- portal-side field confirmation
- actual external upload execution
