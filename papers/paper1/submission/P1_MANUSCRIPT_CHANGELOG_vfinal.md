# P1 Manuscript Changelog vfinal

## Purpose

Record the final manuscript-surface, package-surface, and visual-surface change posture for `P1` points 1 through 6.

This changelog is editorial only.
It does not reopen science, bibliography content, equations, or proof claims.

## Evidence Established

- Points 1 through 5 remain closed.
- Point6 now closes the publication-ready visual surface:
  - `4` vector figure uploads
  - `3` manuscript-facing tables
  - tightened captions
  - frozen naming and inventory surfaces
- The live manuscript content remains scientifically unchanged.

## Working Hypothesis

- The remaining blockers to external submission are no longer visual-design blockers.
- The current package should now move only through human declaration and portal-entry closure, not through further figure/table redesign.

## Design Decision

- Keep figure improvements modest and consistency-first.
- Preserve vector export.
- Reframe the availability/governance visual surface into publication-facing language rather than repo-facing labels.
- Keep tables explicitly separated by editorial role: truth hierarchy, falsifiers, availability posture.

## Speculation

- A later venue-specific prompt may still decide exact upload ordering or portal-side renaming, but it should not need to reopen the visual system itself.

## Changes Applied In This Pass

- Added `papers/paper1/submission/P1_PUBLICATION_READY_VISUAL_AUDIT_v1.md`.
- Added `papers/paper1/submission/P1_VISUAL_EDITORIAL_DECISION_v1.md`.
- Rewrote `scripts/generate_p1_figures.py` and regenerated `figures/p1_v2/`.
- Tightened `docs/research/P1_CAPTIONS_v2.md` and `papers/paper1/figures/P1_CAPTIONS.md`.
- Rebased `papers/paper1/figures/` inventories, production specs, and assembly plan onto the active `4`-figure, `3`-table surface.
- Updated upload/naming docs so the figure assets are now frozen journal-upload files rather than hypothetical future exports.
- Tightened manuscript-facing captions in:
  - `papers/paper1/p1_v2/sections/08_discussion.tex`
  - `papers/paper1/p1_v2/sections/09_software_companion.tex`
  - `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex`

## Explicit Non-Changes

- No equations changed.
- No proofs changed.
- No bibliography changed.
- No scientific claims changed.
- No availability honesty or blocked-claim language was weakened.

## Result

Point6 is closed honestly: the active figure/table set is publication-ready and synchronized across source assets, captions, inventories, upload naming, and status surfaces.
