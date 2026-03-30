# P1 Manuscript Changelog vfinal

## Purpose

Record the final manuscript-surface, package-surface, visual-surface, and availability-surface change posture for `P1` points 1 through 7.

This changelog is editorial only.
It does not reopen science, bibliography content, equations, or proof claims.

## Evidence Established

- Points 1 through 6 remain closed.
- Point6 now closes the publication-ready visual surface:
  - `4` vector figure uploads
  - `3` manuscript-facing tables
  - tightened captions
  - frozen naming and inventory surfaces
- Point7 now closes the final availability/companion wording surface and isolates the remaining human decisions in one explicit packet.
- The live manuscript content remains scientifically unchanged.

## Working Hypothesis

- The remaining blockers to external submission are no longer visual-design or availability-wording blockers.
- The current package should now move only through human declaration, availability-route selection, and portal-entry closure.

## Design Decision

- Keep figure improvements modest and consistency-first.
- Preserve vector export.
- Reframe the availability/governance visual surface into publication-facing language rather than repo-facing labels.
- Keep tables explicitly separated by editorial role: truth hierarchy, falsifiers, availability posture.
- Freeze one pre-submission holding statement for availability rather than inventing a final public-access route.

## Speculation

- A later human-input prompt may still decide exact public URL/tag disclosure and final route selection, but it should not need to reopen the scientific manuscript or its availability wording family.

## Changes Applied In This Pass

- Added `papers/paper1/submission/P1_PUBLICATION_READY_VISUAL_AUDIT_v1.md`.
- Added `papers/paper1/submission/P1_VISUAL_EDITORIAL_DECISION_v1.md`.
- Added `papers/paper1/submission/P1_FINAL_AVAILABILITY_AUDIT_v1.md`.
- Added `papers/paper1/submission/P1_FINAL_AVAILABILITY_DECISION_v1.md`.
- Added `papers/paper1/submission/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md`.
- Rewrote `scripts/generate_p1_figures.py` and regenerated `figures/p1_v2/`.
- Tightened `docs/research/P1_CAPTIONS_v2.md` and `papers/paper1/figures/P1_CAPTIONS.md`.
- Rebased `papers/paper1/figures/` inventories, production specs, and assembly plan onto the active `4`-figure, `3`-table surface.
- Updated upload/naming docs so the figure assets are now frozen journal-upload files rather than hypothetical future exports.
- Tightened manuscript-facing captions in:
  - `papers/paper1/p1_v2/sections/08_discussion.tex`
  - `papers/paper1/p1_v2/sections/09_software_companion.tex`
  - `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex`
- Froze the pre-submission holding wording in:
  - `papers/paper1/submission/P1_DISCLOSURES.md`
  - `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`
  - `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md`
  - `docs/research/P1_AVAILABILITY_STATEMENT_VARIANTS.md`

## Explicit Non-Changes

- No equations changed.
- No proofs changed.
- No bibliography changed.
- No scientific claims changed.
- No availability honesty or blocked-claim language was weakened.
- No DOI, license, canonical public repository URL, archive, or public-release fact was invented.

## Result

Point7 is closed honestly: the availability/companion wording family is synchronized across manuscript, appendix, disclosures, draft availability text, portal docs, and status surfaces, while the remaining work is explicit human submission closure rather than unresolved editorial drift.
