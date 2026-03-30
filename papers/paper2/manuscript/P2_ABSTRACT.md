# P2 Abstract

## Journal target

- Primary target: `BMJ Open Ophthalmology`
- Journal format: `structured`
- Word limit: `<=300 words`

## Submission-ready abstract

### Background

Observational pediatric myopia care generates longitudinal data under treatment switching, discontinuation, orthokeratology-related washout, incomplete adherence evidence, and heterogeneous measurement provenance. If these conditions are compressed or hidden, replay and ranking outputs can be overinterpreted.

### Methods

This original research paper reports a frozen empirical package using STROBE and RECORD as the primary reporting frames and TRIPOD/TRIPOD+AI only as partial lenses for outcome definition, applicability, and limitations. Eye-level episodes encoded treatment provenance, adherence evidence, switching, washout, contamination, device family, and cycloplegia status. Replay windows were constructed deterministically at 12-month, 24-month, and 36-month horizons. Operational states were reported as evaluable, gray zone/human review, blocked, not-run, or insufficient evidence. Axial length remained the primary structural endpoint and spherical equivalent remained the required secondary output. Ranking stability was evaluated only within replay-eligible windows as a model-conditioned robustness layer.

### Results

The frozen release yielded a bounded reporting surface rather than a single analytic cohort. Provenance determined replay eligibility, orthokeratology-related washout and measurement lineage remained explicit interpretation constraints, and blocked or insufficient strata remained visible in the main results. Caveat-heavy outputs were retained as gray-zone/human-review results rather than promoted into clean evaluable claims. Ranking outputs remained replay-qualified and stratum-specific.

### Conclusions

This paper provides a conservative observational-reporting account of a frozen pediatric myopia digital-twin release. It does not estimate causal treatment effects, establish therapeutic superiority, or support clinical readiness; rather, it shows how provenance, replay eligibility, operational states, and model-conditioned ranking can be reported without hiding unsupported windows or governance constraints.

- Word count: `244`

## Adaptation notes

- This version is prepared for the `BMJ Open Ophthalmology` primary target.
- Keep the paper in `Original Research` IMRAD format.
- Do not add numerics unless they are copied directly from frozen release artifacts.
- Keep `AL` primary and `SE` secondary if outcomes are named explicitly.

## Boundary reminders

- Keep `research-only`, `observational`, `model-conditioned`, and `operationally safe reporting` wording visible.
- Do not describe replay as causal inference.
- Do not describe ranking stability as therapeutic efficacy, best-treatment evidence, or comparative effectiveness.
- Do not hide blocked, not-run, or insufficient-evidence states.
- Do not promise readiness, approval, or generalizability to routine care.
