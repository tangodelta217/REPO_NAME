# P1 v2 Final Changelog

## Purpose

This document freezes the final editorial, packaging, and visual work applied to `P1_v2`
through point6 publication-ready visual freeze.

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

## Human Review Boundary

Points 1 through 6 are now closed inside the repo.
Human/external actions still remain for:

- final corresponding-author signoff
- final declaration values
- final availability-route choice
- portal-side field confirmation
- actual external upload execution
