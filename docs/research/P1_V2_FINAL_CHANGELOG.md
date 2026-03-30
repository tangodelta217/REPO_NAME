# P1 v2 Final Changelog

## Purpose

This document freezes the final editorial and consistency work applied to `P1_v2`
through point4 repo-facing language cleanup.

It is not a scientific changelog for the model.
It records manuscript-surface closure only.

## Scope of This Pass

- tone and clarity cleanup only;
- no reopening of equations, priors, inference policy, or claim surface;
- no new validation, archive, DOI, license, or clinical-readiness facts;
- no new sections beyond manuscript-supporting checklist/changelog material;
- no new external references unless they are explicitly cited in the live manuscript source and independently verified.

## Final Editorial Adjustments

### Front Matter

- The title page manuscript-status line was tightened from a generic `working source`
  label to:
  - `final human review completed; bibliography hardened; submission-freeze candidate maintained; not yet for external submission pending final editorial submission assembly`
- This keeps the manuscript honest while reflecting that point1 and point2 are now closed without promoting external submission readiness.

### Bibliography Hardening

- Added inline citations only where the live manuscript makes external literature claims that require support.
- Replaced the placeholder references note with a formal `thebibliography` block in `papers/paper1/p1_v2/sections/13_references.tex`.
- Created the canonical bibliographic source files:
  - `papers/paper1/sources/P1_REFERENCES_MASTER.bib`
  - `papers/paper1/sources/P1_REFERENCES_RESOLVED_v1.json`
  - `papers/paper1/sources/P1_CITATION_CROSSWALK_v1.csv`
  - `papers/paper1/sources/P1_BIB_HARDENING_AUDIT_v1.md`
- Updated the source spine and style notes so they reflect the live manuscript rather than a hypothetical future bibliography pass.

### Proof Appendix

- The Proposition 4 feasible-set display was reformatted to avoid overflow in the
  compiled PDF and to keep the set-valued inference statement legible.
- Proposition 6 heading wording was simplified typographically while preserving the
  same truth label:
  - `operational conjecture`

### Proof Status Editorial Freeze

- Added an explicit editorial-freeze sentence to Appendix A so the live manuscript now states that:
  - Proposition 1, Proposition 2, and Proposition 4 remain `proved`;
  - Proposition 3 and Proposition 5 remain `proof sketch`;
  - Proposition 6 remains `operational conjecture`.
- Added `papers/paper1/submission/P1_PROOF_STATUS_EDITORIAL_DECISION_v1.md` as the governed closeout record for the proposition-by-proposition decision.
- Preserved the asymmetry intentionally: point3 closes by freezing unequal proof levels honestly, not by promoting every proposition to theorem status.

### Repo-Facing Language Editorial Cleanup

- Rewrote the priority main-text sections so the scientific narrative no longer depends on repository paths, JSON filenames, status-contract names, or test inventories.
- Recast companion, availability, and release wording into paper-facing prose:
  - `archive-readiness posture remains incomplete`
  - `public software release remains blocked`
  - `clinical decision support remains blocked`
- Preserved auditability by keeping Appendix B as a short availability annex with bounded audit labels while moving raw repository specificity out of the manuscript prose and into governed companion materials.
- Rewrote Appendix C from a path-and-test inventory into a compact claim-to-audit summary.
- Added explicit submission-support artifacts for this decision:
  - `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_AUDIT_v1.md`
  - `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_DECISION_v1.md`

### Crosswalk Appendix

- The compact crosswalk table was reduced to a tighter presentation so the appendix
  now compiles without the prior float-size warning.
- No crosswalk semantics were changed.

### Manuscript Consistency

- Appendix references remain aligned:
  - `Appendix~\ref{app:proofs}`
  - `Appendix~\ref{app:artifacts}`
  - `Appendix~\ref{app:crosswalk}`
- Availability wording still matches:
  - `public_release_candidate_status_v1.json`
  - `archive_readiness_status_v1.json`
- Multimodal wording still matches:
  - `authorized_research_only`
  - `research_only`
  - `non_causal`
  - no image parsing
  - no sidecar-to-parameter inference

## What Did Not Change

- deterministic three-state backbone;
- provenance-aware observation semantics;
- set-valued inference and abstention semantics;
- orthokeratology direct optical/corneal channel reading;
- multimodal as restriction, not dynamics;
- blocked claims for clinical decision support, validated multimodal translation,
  therapeutic superiority, causal ranking, and archive/public-release closure.
- the honesty of the availability boundary, which still does not claim DOI, archive completion, canonical public repository URL freeze, or software-license closure.

## Compile Result

- local stack: `pdflatex`
- compile route: two-pass local build from `papers/paper1/p1_v2/`
- output PDF:
  - `papers/paper1/p1_v2/P1_v2_main.pdf`
- current status:
  - compile succeeds
  - references resolve
  - no `LaTeX Warning` entries remain in the final log
- residual note:
  - minor `Underfull/Overfull \hbox` diagnostics remain typographic only and do not
    indicate scientific, contractual, or cross-reference drift

## Human Review Boundary

Point1, point2, point3, and point4 are now closed.
This pass still leaves later editorial/submission items such as:

- final editorial submission assembly;
- platform-side upload actions;
- archive/public-release facts that remain outside the manuscript closeout.
