# Pilot Visit Schedule v1

## Scope

This schedule freezes the sequence and assessment bundle for pilot visit types without inventing site-specific calendar thresholds. Local protocol/IRB documents must define actual visit windows if the site needs fixed timing.

## Truth Labels

### Evidence Established

- longitudinal interpretation requires repeat measurements over time;
- AL is the primary structural endpoint;
- cycloplegic SE is the canonical refractive endpoint when collected;
- device provenance, orthokeratology status, deviations, and AEs must be auditable at each relevant visit.

### Working Hypothesis

- at least two interpretable visits are needed for longitudinal use, while three or more visits improve interpretability and auditability.

### Design Decision

- this schedule defines visit types and required assessments, not universal month cutoffs;
- actual windows remain a local protocol and feasibility decision.

### Speculation

- any assumption that one fixed universal visit interval is scientifically required by the current repo canon.

## Visit Types

1. Pre-screen or chart feasibility review.
2. Screening / consent-assent visit.
3. Baseline canonical capture visit.
4. Longitudinal follow-up visit(s).
5. Unscheduled safety or deviation visit.
6. End-of-pilot closeout or final data reconciliation.

## Minimum Analyzable Sequence

- minimum: 2 longitudinally interpretable visits;
- preferred: 3 or more visits when feasible;
- if only one canonical visit exists, retain it for descriptive or feasibility use but not as a longitudinal series.

## Assessment Matrix

| Visit type | Consent / assent | Treatment history | Ortho-k status | Cycloplegic SE | AL | K / topography if available | Device metadata | Environment context | AE review | Deviation review |
|---|---|---|---|---|---|---|---|---|---|---|
| Pre-screen / feasibility | no new research procedure unless locally approved | yes if available | yes if available | no | no | no | no | optional | no | no |
| Screening / consent-assent | yes | yes | yes | site-specific | site-specific | site-specific | if measurements occur | optional | yes | yes |
| Baseline | confirm | yes | yes, explicit | yes if canonical workflow achieved | yes | yes if available | yes | yes | yes | yes |
| Follow-up | confirm ongoing participation if required | update | yes, explicit | yes if canonical workflow achieved | yes | yes if available | yes | yes | yes | yes |
| Unscheduled safety / deviation | as applicable | update if relevant | update if relevant | only if clinically/research appropriate | only if clinically/research appropriate | optional | yes if measurements occur | optional | yes | yes |
| Closeout / final reconciliation | if applicable | finalize | finalize | not required unless visit occurs clinically | not required unless visit occurs clinically | optional | reconciliation only | optional | yes | yes |

## Required Capture At Baseline And Follow-Up

- deidentified subject/site/visit IDs;
- visit date and visit order;
- patient age in years;
- current treatment class and adherence source when relevant;
- orthokeratology current/recent use, washout status, optical contamination status;
- cycloplegia status and refraction class;
- eye-level AL and SE;
- keratometry if available;
- device metadata and harmonization status;
- QC flags;
- AE review;
- deviation review;
- passive `environment_context`.

## Same-Device And Harmonization Rule

- use the same AL and refraction device stack across visits whenever feasible;
- if a device change occurs, document it explicitly and flag harmonization status;
- do not silently merge mixed stacks as if they were identical.

## Noncanonical Visit Handling

If a visit cannot support canonical use, the visit may still be stored when it is clearly labeled, for example:

- cycloplegia incomplete;
- recent orthokeratology without closed washout;
- optical contamination suspected;
- device provenance incomplete;
- protocol deviation affecting measurement quality.

## Local Fields To Complete

- `[BASELINE_WINDOW_IF_USED]`
- `[FOLLOW_UP_WINDOW_1_IF_USED]`
- `[FOLLOW_UP_WINDOW_2_IF_USED]`
- `[ADDITIONAL_SITE_VISITS_IF_USED]`
- `[CLOSEOUT_RULE]`

## Related Repo Documents

- `docs/clinical/PILOT_STUDY_PROTOCOL_v1.1.md`
- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
