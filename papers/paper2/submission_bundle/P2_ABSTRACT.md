# P2 Abstract

## Journal target

- Primary target: `BMJ Open Ophthalmology`
- Journal format: `structured`
- Word limit: `<=300 words`

## Submission-ready abstract

### Background

Pediatric myopia care generates longitudinal data under treatment switching, incomplete adherence evidence, heterogeneous measurement context, and limited support for causal interpretation. Unless provenance, replay eligibility, and blocked states remain explicit, empirical reporting can overstate what frozen observational evidence supports.

### Methods

Paper 2 reports a release-backed empirical package built from frozen cohorts, deterministic treatment-provenance reconstruction, observed-treatment replay windows, and auditable reporting bundles. Axial length remains the primary structural endpoint and spherical equivalent remains a required secondary output. Replay windows are defined deterministically by patient, eye, and horizon and are retained only when the release supports replay-eligible interpretation. Ranking stability is evaluated within those windows as a model-conditioned evidence layer with explicit block reasons and confounding-sensitive caveats.

### Results

The closed package yields a bounded empirical surface that includes provenance-aware replay eligibility, governance-state visibility, forecast summaries, low-confidence reporting, ranking stability in supported windows, and pilot-informed synthetic recovery as separate evidence layers. Blocked and unapproved states remain explicit rather than being collapsed into a single performance claim.

### Conclusions

Paper 2 does not claim clinical validation, causal treatment-effect estimation, threshold approval, or definitive therapeutic ranking. Its contribution is a conservative empirical account of what can be reported from the frozen release package for research reporting and methodological scrutiny, not for care-facing deployment or unsupported external generalizability.

- Word count: `212`

## Adaptation notes

- This version is prepared for the BMJ Open Ophthalmology primary target.
- Do not add numerics unless they are copied directly from frozen release artifacts.
- Keep AL primary and SE secondary if outcomes are named explicitly.

## Boundary reminders

- Keep `research-only`, `release-backed`, and `model-conditioned` wording visible.
- Do not describe replay as causal inference.
- Do not describe ranking stability as therapeutic efficacy or best-treatment evidence.
- Do not promise readiness, approval, or generalizability to routine care.
