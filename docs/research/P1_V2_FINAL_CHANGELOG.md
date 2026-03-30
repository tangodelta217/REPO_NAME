# P1 v2 Final Changelog

## Purpose

This document freezes the final editorial, packaging, visual, and availability-wording work applied to `P1_v2`
through point7 availability and companion freeze.

It is not a scientific changelog for the model.
It records manuscript-surface, package-surface, and figure/table-surface closure only.

## Scope of This Pass

- no reopening of equations, priors, inference policy, or claim surface
- no new validation, archive, DOI, license, or clinical-readiness facts
- no new scientific claims
- no conversion of visual polishing into scientific reinterpretation

## Point6 Visual Freeze

- Added `papers/paper1/submission/P1_PUBLICATION_READY_VISUAL_AUDIT_v1.md`.
- Added `papers/paper1/submission/P1_VISUAL_EDITORIAL_DECISION_v1.md`.
- Regenerated `figures/p1_v2/` as a frozen `4`-figure, `3`-table asset set.
- Preserved vector export for all active figures.
- Renamed the availability/governance surface from the more repo-facing artifact-enforcement wording to:
  - `P1_v2_Fig04_Companion_And_Availability_Boundary`
  - `P1_v2_Table03_Availability_And_Companion_Boundary`
- Tightened captions so the three table roles are now explicit:
  - truth hierarchy / claim boundary
  - scientific falsifiers / limitations
  - availability / companion posture
- Updated figure/table inventories, production specs, naming plan, and upload map so they describe the active asset set rather than the older planning-only surface.
- Synced `papers/common/tools/build_submission_bundle.py` so the curated submission bundle now carries the frozen vector figure uploads.

## Point7 Availability / Companion Freeze

- Added `papers/paper1/submission/P1_FINAL_AVAILABILITY_AUDIT_v1.md`.
- Added `papers/paper1/submission/P1_FINAL_AVAILABILITY_DECISION_v1.md`.
- Added `papers/paper1/submission/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md`.
- Froze one pre-submission holding statement for code/materials availability instead of inventing a final public route.
- Synchronized manuscript prose, appendix wording, title-page notes, disclosures, availability draft, and portal docs around that same holding statement.
- Kept DOI, software license, canonical public repository URL, archive route, and completed public software release explicitly unresolved.
- Narrowed the remaining work to human signoff, disclosure values, access-route selection, and portal entry.

## What Did Not Change

- deterministic three-state backbone
- provenance-aware observation semantics
- set-valued inference and abstention semantics
- orthokeratology direct optical/corneal channel reading
- blocked claims for clinical decision support, validated multimodal translation, therapeutic superiority, causal ranking, and archive/public-release closure

## Validation Result

- `pytest -q tests/test_p1_figure_inventory.py tests/test_p1_v2_appendices.py tests/test_p1_v2_discussion_sections.py tests/test_p1_submission_status.py`
- local two-pass `pdflatex` rebuild of `P1_v2`
- no broken figure references in the live manuscript
- figure naming and inventories synchronized to the regenerated assets
- availability wording synchronized across manuscript, submission docs, and status contract

## Human Review Boundary

Points 1 through 7 are now closed inside the repo.
Human/external actions still remain for:

- final corresponding-author signoff
- final disclosure values
- final availability-route choice
- final public repository URL disclosure choice
- final release-tag disclosure choice
- portal-side field confirmation
- actual external upload execution
