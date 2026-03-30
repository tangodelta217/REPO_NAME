# P1 v2 Final Changelog

## Purpose

This document freezes the final editorial and consistency pass applied to `P1_v2`
through point1 human-review closeout.

It is not a scientific changelog for the model.
It records manuscript-surface closure only.

## Scope of This Pass

- tone and clarity cleanup only;
- no reopening of equations, priors, inference policy, or claim surface;
- no new validation, archive, DOI, license, or clinical-readiness facts;
- no new sections beyond manuscript-supporting checklist/changelog material.

## Final Editorial Adjustments

### Front Matter

- The title page manuscript-status line was tightened from a generic `working source`
  label to:
  - `final human review completed; submission-freeze candidate created; not yet for external submission pending bibliography hardening and final editorial submission assembly`
- This keeps the manuscript honest while reflecting that point1 is now closed without promoting external submission readiness.

### Proof Appendix

- The Proposition 4 feasible-set display was reformatted to avoid overflow in the
  compiled PDF and to keep the set-valued inference statement legible.
- Proposition 6 heading wording was simplified typographically while preserving the
  same truth label:
  - `operational conjecture`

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

Point1 is now closed.
This pass still leaves later editorial/submission items such as:

- bibliography hardening;
- final editorial submission assembly;
- platform-side upload actions;
- archive/public-release facts that remain outside the manuscript closeout.
