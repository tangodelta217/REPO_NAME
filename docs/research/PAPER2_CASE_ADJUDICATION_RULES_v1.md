# Paper2 Case Adjudication Rules v1

## Purpose

This document fixes how pilot cases are adjudicated before they can be used for Paper 2 threshold-governance analyses.

It is not:

- a clinical care protocol;
- a replacement for site safety governance;
- a numerical threshold document.

## Summary

Every case, eye-series, and horizon cell must be assigned one of four statuses:

1. `included_for_unlock`
2. `included_descriptive_only`
3. `blocked_pending_adjudication`
4. `excluded_from_unlock_dataset`

No case may move into a threshold-unlock denominator without an explicit adjudication trail.

## Truth Labels

### Evidence Established

- clinical research datasets contain protocol deviations, instrument changes, and incomplete observations that must be adjudicated explicitly;
- practical identifiability depends on what was observed, not only on the mathematical model;
- orthokeratology, cycloplegia, and device provenance can materially alter interpretability.

### Working Hypothesis

- formal adjudication reduces the risk that threshold candidates are driven by contaminated or weakly interpretable cases.

### Design Decision

- adjudication occurs at four levels:
  - visit;
  - eye-series;
  - horizon cell;
  - metric-specific analysis set.
- runtime-supported canonicality is necessary but not sufficient; the case must also pass freeze-level adjudication.

### Speculation

- treating site convenience overrides as equivalent to scientific adjudication;
- assuming that a case acceptable for one metric is automatically acceptable for all others.

## Adjudication Roles

- Principal investigator:
  resolves scientific inclusion versus exclusion.
- Clinical operations lead:
  resolves protocol deviation, device provenance, and site-process questions.
- Mathematical audit lead:
  resolves identifiability-aware classification and metric-specific analysis status.

If the three roles disagree, the default is conservative: the case remains `blocked_pending_adjudication`.

## Adjudication Hierarchy

The following precedence order applies.

### Level 1: Data Integrity

If any of the following is true, the case is `excluded_from_unlock_dataset`:

- PHI contamination in research artifacts;
- irreparable schema failure;
- irreconcilable chronology;
- unresolved eye laterality conflict;
- duplicate patient identity not resolvable under deidentified linkage.

### Level 2: Canonical Measurement Integrity

If any visit required for the analysis cell has:

- incomplete or unknown cycloplegia where canonical refraction is required;
- noncanonical refraction;
- mixed unharmonized device provenance;
- missing critical device metadata;
- current or recent ortho-k with incomplete or unknown washout;
- possible, present, or unknown ortho-k optical contamination;

then the case is at least `included_descriptive_only`, and for fit-dependent metrics it is not unlock-eligible.

### Level 3: Horizon Integrity

If the target `12m`, `24m`, or `36m` endpoint is not available or not adjudicated, the case is:

- `included_descriptive_only` for shorter-horizon or operational summaries;
- not eligible for that horizon-specific unlock cell.

### Level 4: Identifiability Integrity

If the case is fit-supported but practically weakly identified:

- it is not automatically excluded;
- it remains included with explicit identifiability status;
- it must appear in both primary and sensitivity analyses as specified by the analysis plan.

If the case is not fit-supported at all, it cannot enter fit-dependent unlock metrics.

## Case Status Definitions

### `included_for_unlock`

The case:

- passes schema and chronology checks;
- is canonical for the required analysis window;
- has required endpoint follow-up;
- has resolved device and ortho-k adjudication;
- has completed metric-specific adjudication.

### `included_descriptive_only`

The case:

- is scientifically useful for feasibility, QC, or operational burden summaries;
- but cannot support canonical threshold unlocking.

Typical reasons:

- noncanonical refraction;
- incomplete cycloplegia;
- insufficient horizon follow-up;
- unresolved but nonfatal protocol ambiguity;
- fit unsupported for the metric of interest.

### `blocked_pending_adjudication`

The case has unresolved conflict between:

- source records and derived metadata;
- device provenance and harmonization status;
- AE/deviation impact and endpoint usability;
- mathematical audit and clinical operations interpretation.

### `excluded_from_unlock_dataset`

The case is not scientifically or legally safe to include in the threshold dataset.

## Visit-Level Rules

| Condition | Adjudication result | Consequence |
|---|---|---|
| `pilot_visit` schema valid and QC pass/warning only | visit may remain canonical candidate | continue review |
| blocking QC issue from cycloplegia / ortho-k / critical provenance | visit not canonical | descriptive-only unless separate metric does not require that visit |
| unresolved deviation affecting endpoint validity | blocked pending adjudication | cannot enter unlock denominator |
| PHI contamination | excluded | remove from threshold dataset |

## Eye-Series Rules

An eye-series is `included_for_unlock` only if the entire analysis window for that metric and horizon is canonical and auditable.

An eye-series is `included_descriptive_only` if:

- at least one relevant visit is noncanonical;
- horizon follow-up is incomplete;
- fit is unsupported;
- device provenance is mixed and not harmonized.

## Device Adjudication Rules

### `same_device`

All relevant visits in the analysis cell use the same documented stack for the endpoint.

Status:

- eligible for primary unlock analysis.

### `harmonized_device`

Device stack changes, but:

- the change is documented;
- `harmonization_status = harmonized_cross_stack`;
- software and operator traceability are closed well enough for review.

Status:

- eligible for mandatory sensitivity analysis;
- not silently pooled with `same_device`.

### `mixed_unharmonized`

Any relevant visit shows unharmonized mixing or unresolved provenance.

Status:

- descriptive-only;
- excluded from unlock denominator.

## Cycloplegia Adjudication Rules

### Canonical

Use only if:

- `refraction_class = canonical`
- `cycloplegia_status = complete`
- eye-level cycloplegia is consistent with the visit-level context.

### Noncanonical

Includes:

- `partial`
- `none`
- `unknown`
- explicit noncanonical visit.

Status:

- excluded from SE threshold unlock;
- excluded from all fit-dependent unlock metrics under the current runtime contract;
- retained for descriptive and operational summaries only.

## Ortho-K Adjudication Rules

### Unlock-Eligible Ortho-K Case

Only when all are true:

- `current_or_recent_use = true`
- `washout_status = complete`
- `optical_contamination_status = none`
- no unresolved deviation contradicts those declarations.

### Blocked Ortho-K Case

If any are true:

- `washout_status = incomplete`
- `washout_status = unknown`
- `optical_contamination_status = possible`
- `optical_contamination_status = present`
- `optical_contamination_status = unknown`

Status:

- descriptive-only;
- excluded from canonical threshold unlock.

## Identifiability-Aware Adjudication

### Runtime Unsupported

If `supported_for_individual_fit = false`:

- case cannot enter forecast or ranking unlock analyses;
- case may still enter low-confidence operational summaries.

### Runtime Supported But Weakly Identified

If the fit is supported but:

- low-confidence reasons are present; or
- profile likelihood is one-sided flat or broadly flat;

then:

- case remains included in the primary empirical distribution unless the metric-specific plan says otherwise;
- case must also appear in a sensitivity analysis that isolates practical non-identifiability.

This prevents cherry-picking only easy cases.

## Metric-Specific Adjudication Table

| Metric | Included for unlock | Descriptive-only | Excluded from unlock |
|---|---|---|---|
| `parameter_recovery_error` | pilot-informed synthetic replay derived from canonical C/D cases | all direct clinical-only summaries | A/B, noncanonical, unresolved horizon cells |
| `AL_forecast_MAE_mm` | canonical C/D with horizon follow-up and device adjudication complete | shorter-horizon or noncanonical AL summaries | mixed unharmonized, fit unsupported, unresolved deviations |
| `SE_forecast_MAE_D` | cycloplegic canonical C/D with horizon follow-up | noncanonical or cycloplegia-failed SE summaries | all noncanonical unlock attempts |
| `ranking_stability` | primary D with counterfactual completed and adjudicated treatment-response support | C and weak D sensitivity summaries | unsupported fits, unresolved ortho-k/device issues |
| `low_confidence_rate` | canonical scientific denominator plus all-case operational denominator, both explicit | none if denominator is explicit | invalid or unresolved cases |

## Required Adjudication Outputs Per Freeze

- case manifest with one row per eye-series and horizon cell;
- adjudication status;
- adjudication reason codes;
- regime;
- horizon;
- device stratum;
- cycloplegia stratum;
- ortho-k stratum;
- fit support status;
- profile-likelihood class if available;
- reviewer role and date.

## Non-Negotiable Exclusions From Threshold Unlock

- PHI contamination;
- irreparable schema failure;
- unresolved chronology;
- mixed-unharmonized device provenance;
- incomplete or unknown cycloplegia for canonical SE;
- incomplete or unknown washout when ortho-k is current or recent;
- possible, present, or unknown ortho-k optical contamination;
- unresolved measurement deviation that directly affects the endpoint.

## External References

1. IMI Clinical Myopia Control Trials and Instrumentation Report. https://myopiainstitute.org/imi-whitepaper/clinical-myopia-control-trials-and-instrumentation-report/
2. IMI - Instrumentation for Myopia Management. https://pmc.ncbi.nlm.nih.gov/articles/PMC12227030/
3. Wilson S, et al. Agreement of non-cycloplegic and cycloplegic refraction in children. https://pmc.ncbi.nlm.nih.gov/articles/PMC9804580/
4. Chen X, et al. Increased corneal toricity after long-term orthokeratology lens wear. https://pmc.ncbi.nlm.nih.gov/articles/PMC6218724/
