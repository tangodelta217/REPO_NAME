# Paper2 Pilot Analysis Plan v1

## Scope

This document defines the pilot analysis plan that can support future candidate thresholds for the Paper 2 acceptance harness without fixing any numerical threshold today.

It does not change:

- the v1 mathematical core;
- frozen population priors;
- current fitter semantics;
- current reporting semantics;
- the rule that missing Paper 2 thresholds remain `blocked`.

## Summary

The pilot has two jobs for Paper 2 threshold governance:

1. establish whether the site can produce a canonical, auditable, horizon-specific dataset for structural and refractive forecasting; and
2. determine whether the observed performance and identifiability diagnostics are stable enough to justify proposing candidate thresholds for later governance review.

This plan therefore separates:

- operational capture and adjudication;
- metric estimation;
- identifiability-aware interpretation;
- candidate-threshold proposal;
- final threshold approval.

Only the first four are in scope here. Final numerical approval remains out of scope and blocked.

## Governing Repo Documents

- `docs/research/PAPER_2_IDENTIFIABILITY.md`
- `docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md`
- `docs/implementation/PAPER2_ACCEPTANCE_v1.md`
- `docs/implementation/PAPER2_THRESHOLD_GOVERNANCE_v1.md`
- `docs/clinical/CLINICAL_PROTOCOL_v1.md`
- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`

## Truth Labels

### Evidence Established

- axial length (AL) is the primary structural endpoint;
- cycloplegic refraction is the canonical refractive measurement for pediatric myopia research;
- orthokeratology can introduce direct optical/corneal effects, so recent use, washout, and contamination must be handled explicitly;
- practical identifiability is distinct from structural identifiability and requires data-aware methods rather than purely formal model arguments;
- bootstrap and profile likelihood are standard tools for uncertainty and identifiability-aware analysis of mechanistic models.

### Working Hypothesis

- a protocol-consistent pilot with canonical AL, cycloplegic SE, device provenance, and adjudicated ortho-k metadata can support proposal of candidate Paper 2 thresholds;
- threshold candidates may need to be stratified by regime, horizon, and protocol quality rather than imposed globally;
- low-confidence and non-identifiability outputs are signal, not noise, and should inform threshold governance directly.

### Design Decision

- no numerical threshold is fixed in this document;
- all threshold-unlock analyses are stratified by regime `A/B/C/D` and horizon `12/24/36m`;
- same-device versus harmonized-device is a mandatory analysis stratum;
- cycloplegic versus noncanonical is a mandatory analysis stratum, but noncanonical data remain excluded from canonical threshold unlock;
- profile likelihood is used as the primary practical-identifiability audit; bootstrap is used as the primary stability audit;
- `parameter_recovery_error` is not treated as directly observable in clinical pilot data and remains blocked until pilot-informed synthetic replay is defined and frozen.

### Speculation

- any universal threshold value proposed before pilot completion and adjudication;
- any claim that one stratum can automatically stand in for another;
- any claim that counterfactual ranking stability is clinically settled rather than model-conditioned.

## Analytical Questions

1. Which pilot cases are admissible for threshold-governance analysis at all?
2. Which metrics can be estimated directly from real pilot follow-up?
3. Which metrics require pilot-informed synthetic replay rather than direct clinical estimation?
4. Which strata are stable enough to support a candidate-threshold proposal?
5. Which outputs remain blocked after the first freeze and require longer follow-up?

## Analysis Populations

### Population 0: Captured Population

All deidentified cases ingested into the raw-to-canonical pipeline, regardless of canonicality.

Use:

- operational QC;
- site feasibility;
- AE and deviation reconciliation;
- descriptive low-confidence burden.

### Population 1: Canonical Longitudinal Population

Cases that:

- validate as `patient_longitudinal`;
- have auditable chronology;
- preserve visit-level provenance;
- remain deidentified and versioned in the freeze manifest.

Use:

- descriptive longitudinal summaries;
- regime assignment;
- device and protocol stratification.

### Population 2: Threshold-Eligible Canonical Population

Cases that satisfy all of:

- fit-relevant visits are canonical under current runtime semantics;
- no blocking cycloplegia failure for the visits used in the analysis cell;
- no critical instrument-provenance failure for the visits used in the analysis cell;
- no incomplete or unknown ortho-k washout, and no possible/present optical contamination for the visits used in the analysis cell when ortho-k is current or recent;
- horizon-specific follow-up exists for the metric being evaluated.

Use:

- AL and SE forecast metrics;
- ranking stability when counterfactual support exists;
- primary denominator for candidate-threshold governance.

### Population 3: Pilot-Informed Synthetic Replay Population

Synthetic benchmark cohort generated after the first real pilot freeze using:

- observed pilot visit schedules;
- observed regime mix;
- observed missingness and provenance patterns;
- observed same-device versus harmonized-device composition;
- observed ortho-k and cycloplegia protocol states.

Use:

- `parameter_recovery_error`;
- sensitivity analyses connecting empirical observability to synthetic recovery.

## Decision Table

| Metric | Directly estimable on real pilot? | Primary unlock population | Mandatory regimes | Mandatory horizons | Remains blocked today because |
|---|---|---|---|---|---|
| `parameter_recovery_error` | no | pilot-informed synthetic replay | C, D | 12m, 24m, 36m design replay | latent child parameters are not directly observed clinically |
| `AL_forecast_MAE_mm` | yes | threshold-eligible canonical population | C, D | 12m, 24m, 36m | no empirical horizon-specific distribution has been frozen |
| `SE_forecast_MAE_D` | yes | threshold-eligible canonical population | C, D | 12m, 24m, 36m | SE is protocol-sensitive and needs cycloplegic-only unlock data |
| `ranking_stability` | partly | threshold-eligible counterfactual population | primary D; secondary C sensitivity | 12m, 24m, 36m | ranking needs empirical consistency plus identifiability audit |
| `low_confidence_rate` | yes | all captured plus threshold-eligible canonical population | A, B, C, D | horizon-free plus 12m, 24m, 36m subsets where relevant | denominator and stratum-specific stability are not yet frozen |

## Mandatory Stratification

Every threshold-governance table and figure must be reported by:

1. regime `A/B/C/D`;
2. horizon `12m`, `24m`, `36m`;
3. device stratum:
   - `same_device`
   - `harmonized_device`
   - `mixed_unharmonized_excluded`
4. refraction stratum:
   - `cycloplegic_canonical`
   - `noncanonical_descriptive_only`
5. ortho-k stratum:
   - `no_current_or_recent_ortho_k`
   - `current_or_recent_ortho_k_with_complete_washout_and_no_contamination`
   - `ortho_k_blocked_from_unlock`

If a stratum is empty, it must be reported as empty. It must not be collapsed silently.

## Eligibility Rules For Threshold Analysis

### Included For Canonical Threshold Unlock

Cases may enter a threshold-unlock analysis cell only when:

- the raw visit bundle and built `patient_longitudinal` payload validate;
- horizon-specific follow-up is present for the endpoint under evaluation;
- the visit sequence used for the metric is canonical;
- same-device or harmonized-device status is auditable;
- no unresolved measurement deviation remains for the endpoint used;
- AE or protocol deviation status does not indicate endpoint invalidation;
- identifiability-aware outputs are retained, not stripped.

### Descriptive-Only, Not Unlock-Eligible

Cases remain descriptive-only when any of the following apply:

- noncanonical refraction;
- incomplete cycloplegia;
- recent ortho-k with incomplete or unknown washout;
- possible or present ortho-k optical contamination;
- mixed-device without closed harmonization;
- follow-up shorter than the target horizon;
- fit unsupported under current regime semantics.

### Excluded From Freeze-Level Threshold Analysis

Cases are excluded from threshold analysis entirely when:

- PHI contamination is detected in the research dataset;
- schema validation fails irreparably;
- chronology or eye laterality cannot be resolved;
- endpoint provenance is irrecoverably ambiguous;
- adjudication is incomplete at freeze lock.

## Metric-Specific Plan

### 1. `parameter_recovery_error`

#### Evidence Established

- Paper 2 uses parameter recovery to support practical-identifiability claims.
- Clinical pilot data do not reveal the true latent child parameters.
- Therefore, parameter recovery cannot be computed directly from real pilot cases.

#### Working Hypothesis

- Pilot data can still unlock a candidate threshold indirectly by defining a realistic observability envelope for synthetic replay.

#### Design Decision

- The unlock analysis for `parameter_recovery_error` is based on pilot-informed synthetic replay, not direct clinical estimation.
- Replay scenarios must preserve:
  - real visit timing patterns;
  - real missingness patterns;
  - real regime mix;
  - real device-stratum mix;
  - real protocol contamination patterns.

#### Speculation

- Treating fitted pilot parameters as ground truth.
- Setting a direct clinical tolerance on recovery error before pilot-informed replay exists.

#### Eligible Cases

- canonical C and D eye-series only;
- horizon-specific follow-up sufficient to define replay designs at `12/24/36m`;
- same-device and harmonized-device retained as separate replay strata.

#### Analysis

1. Freeze pilot cases and assign final strata.
2. Build replay templates from observed pilot schedules and provenance patterns.
3. Generate synthetic cases under the frozen model and frozen priors using those templates.
4. Refit the synthetic cases with the current harness.
5. Evaluate recovery error by regime, horizon, device stratum, and ortho-k stratum.

#### Bootstrap And Profile Likelihood

- bootstrap:
  - resample pilot eye-series within strata to assess whether the replay design envelope is stable;
  - rerun synthetic recovery under each resampled design envelope.
- profile likelihood:
  - on the corresponding real pilot fits, classify parameter profiles as bounded, one-sided flat, or broadly flat;
  - use that classification to interpret whether large replay recovery error is aligned with empirical practical non-identifiability.

#### Excluded From Unlock

- all A and B cases;
- all noncanonical cases;
- all C/D cases blocked by cycloplegia, device provenance, or ortho-k washout/contamination;
- any case without enough follow-up to define the horizon-specific replay cell.

#### Minimum Evidence To Propose Candidate Thresholds

- a frozen pilot-informed replay design exists and is reproducible;
- replay results are reported by regime and horizon;
- profile-likelihood classifications are concordant with the recovery signal rather than obviously contradictory;
- candidate-threshold behavior is not driven by a single device or protocol stratum.

#### What Pilot Data Would Unlock It

- canonical C/D series with adjudicated `12/24/36m` follow-up;
- device and ortho-k provenance closed well enough to define replay strata;
- enough retained cases per stratum to estimate whether replay conclusions are robust to bootstrap resampling.

### 2. `AL_forecast_MAE_mm`

#### Evidence Established

- AL is the primary structural endpoint.
- IMI guidance treats AL and refractive error change as primary outcomes in myopia-control trials.
- Optical biometry is more accurate and repeatable than ultrasound for this purpose.

#### Working Hypothesis

- A candidate AL forecast threshold can be proposed once horizon-specific forecast error distributions are empirically characterized in canonical pilot data and shown to be stable across resampling and device strata.

#### Design Decision

- Primary unlock analysis is restricted to threshold-eligible canonical C/D cases.
- Same-device and harmonized-device remain separate strata.
- Noncanonical cases may appear only in descriptive sensitivity summaries, not in the unlock denominator.

#### Speculation

- a global AL threshold that ignores horizon, device stratum, or protocol quality.

#### Eligible Cases

- C and D only;
- canonical visits only;
- `12m`, `24m`, and `36m` analyses run separately;
- AL device provenance complete;
- mixed unharmonized device histories excluded.

#### Analysis

- compute held-out forecast MAE in millimeters at each horizon;
- report by regime, horizon, device stratum, and ortho-k stratum;
- compare:
  - `same_device` primary estimate;
  - `harmonized_device` sensitivity estimate.

#### Bootstrap And Profile Likelihood

- bootstrap:
  - resample eye-series within stratum to derive interval estimates for AL forecast error and to detect leverage by individual cases.
- profile likelihood:
  - use the final fit at baseline-to-horizon series to classify whether flat profiles coincide with larger AL forecast error;
  - report AL forecast performance with and without broadly flat-profile cases.

#### Excluded From Unlock

- regimes A and B;
- any noncanonical refraction visit used in the fit window;
- any eye-series blocked by washout/contamination when ortho-k applies;
- any eye-series with unresolved instrument-provenance failure.

#### Minimum Evidence To Propose Candidate Thresholds

- horizon-specific AL forecast distributions for `12/24/36m`;
- separate reporting for same-device and harmonized-device strata;
- bootstrap intervals that are not wholly dominated by isolated case leverage;
- sensitivity analysis showing whether flat-profile cases materially shift the empirical error distribution.

#### What Pilot Data Would Unlock It

- canonical AL follow-up at each target horizon;
- retained device provenance and harmonization review;
- adjudicated orthokeratology metadata where applicable.

### 3. `SE_forecast_MAE_D`

#### Evidence Established

- SE is a required secondary output.
- Cycloplegic refraction is the canonical refractive measurement in pediatric research.
- Noncycloplegic refraction tends to overestimate myopia and is not interchangeable with cycloplegic refraction in children.
- Orthokeratology can alter refractive readouts directly through a corneal/optical channel.

#### Working Hypothesis

- SE threshold candidates will likely require stricter protocol gating and may prove more stratum-sensitive than AL thresholds.

#### Design Decision

- only cycloplegic canonical SE enters the unlock denominator;
- noncanonical SE remains descriptive-only;
- ortho-k cases are included only if washout is complete and optical contamination is adjudicated as absent.

#### Speculation

- pooling cycloplegic and noncanonical SE to justify one threshold.

#### Eligible Cases

- C and D only;
- cycloplegic canonical visits only;
- `12m`, `24m`, and `36m` analyses separate;
- complete washout and `optical_contamination_status = none` if ortho-k is current or recent.

#### Analysis

- compute held-out forecast MAE in diopters at each horizon;
- report by regime, horizon, device stratum, and ortho-k stratum;
- pair SE analyses with same-visit AL analyses to identify cases where refractive error diverges without corresponding structural signal.

#### Bootstrap And Profile Likelihood

- bootstrap:
  - resample eligible eye-series within stratum to assess stability of SE forecast error.
- profile likelihood:
  - audit whether practically non-identifiable fits coincide with larger refractive error even when AL remains acceptable.

#### Excluded From Unlock

- all A and B cases;
- all noncanonical refractions;
- all ortho-k cases without explicit complete washout and absent contamination;
- all mixed-unharmonized device histories.

#### Minimum Evidence To Propose Candidate Thresholds

- cycloplegic-only SE forecast distributions at `12/24/36m`;
- same-visit AL cross-checks;
- evidence that device or ortho-k strata do not silently dominate the empirical distribution;
- explicit sensitivity comparing all canonical cases versus canonical cases with bounded parameter profiles.

#### What Pilot Data Would Unlock It

- cycloplegic follow-up at each target horizon;
- same-visit AL;
- adjudicated ortho-k metadata and device provenance.

### 4. `ranking_stability`

#### Evidence Established

- Paper 2 treats ranking stability as a model-conditioned scenario-comparison output, not as settled clinical efficacy.
- Counterfactual rankings are only meaningful when fit support and treatment-response identifiability are adequate.

#### Working Hypothesis

- ranking stability will require the strictest unlock population and may remain blocked longer than AL forecast performance.

#### Design Decision

- primary unlock set: D cases with counterfactuals completed and treatment-response signal informative enough that ranking is not obviously prior-dominated;
- secondary sensitivity set: C and D fit-supported cases, reported separately and not used to approve a threshold unless explicitly justified later.

#### Speculation

- treating ranking concordance in poorly identified cases as evidence for a publishable threshold.

#### Eligible Cases

- primary: D only;
- horizon-specific reporting at `12/24/36m`;
- counterfactual report must complete under current runtime semantics;
- cases with explicit `xi` non-support remain sensitivity-only, not primary unlock evidence.

#### Analysis

- compute ranking stability per eye-series at each horizon;
- report:
  - primary D estimate;
  - sensitivity estimate including C or low-information D cases;
  - same-device versus harmonized-device comparisons.

#### Bootstrap And Profile Likelihood

- bootstrap:
  - resample eligible D eye-series to assess rank-order stability at the cohort level.
- profile likelihood:
  - inspect whether unstable rankings cluster in one-sided or flat profiles for treatment-response parameters;
  - if ranking instability is concentrated in practically non-identifiable fits, that is evidence against threshold approval, not evidence to ignore the problem.

#### Excluded From Unlock

- A and B;
- C unless explicitly reported as sensitivity only;
- D cases with unsupported or obviously prior-dominated treatment-response inference;
- all noncanonical protocol cases.

#### Minimum Evidence To Propose Candidate Thresholds

- horizon-specific ranking stability summaries in primary D cases;
- bootstrap evidence that ranking is not driven by a few switch cases;
- profile-likelihood audit showing whether instability reflects practical non-identifiability.

#### What Pilot Data Would Unlock It

- D cases with stable and switched exposures;
- adherence and treatment provenance sufficiently informative to support `xi`;
- follow-up through `12/24/36m`.

### 5. `low_confidence_rate`

#### Evidence Established

- low-confidence outputs are part of the scientific result;
- they arise from both observational closure failures and practical-identifiability limits.

#### Working Hypothesis

- low-confidence rate is the threshold most likely to be partially informed by the first cohort, but only if the denominator is defined explicitly and stratified transparently.

#### Design Decision

- report two denominators:
  - operational denominator: all captured cases by regime;
  - scientific denominator: threshold-eligible canonical cases by regime and horizon.
- only the scientific denominator may support a future candidate acceptance threshold;
- the operational denominator remains a site-QC metric.

#### Speculation

- collapsing operational failure and mechanistic non-identifiability into a single unstratified rate.

#### Eligible Cases

- all A/B/C/D for operational reporting;
- canonical threshold-eligible C/D for fit-dependent scientific reporting;
- horizon-specific subsets for analyses that condition on forecast availability.

#### Analysis

- decompose low-confidence into:
  - observational-blocker derived;
  - warning-level provenance derived;
  - fitter-level identifiability derived.
- report by regime and, when relevant, by horizon.

#### Bootstrap And Profile Likelihood

- bootstrap:
  - estimate stability of the low-confidence proportion within each denominator and stratum.
- profile likelihood:
  - used to classify whether fitter-level low confidence corresponds to bounded or flat likelihood structure.

#### Excluded From Unlock

- invalid or PHI-contaminated cases;
- unresolved adjudication cases;
- cases outside the frozen denominator definition for the specific analysis cell.

#### Minimum Evidence To Propose Candidate Thresholds

- explicit denominator definition frozen before analysis;
- rates reported separately for operational and scientific denominators;
- stable decomposition of observational versus fitter-derived reasons;
- bootstrap intervals not dominated by a single regime or site artifact.

#### What Pilot Data Would Unlock It

- first real freeze with adjudicated regime mix;
- explicit provenance flags and low-confidence reasons retained end-to-end;
- sufficient retained cases to estimate rates by regime.

## Same-Device Versus Harmonized-Device Policy

- `same_device`:
  all relevant visits for the analysis cell use the same documented measurement stack.
- `harmonized_device`:
  device changes occurred but were adjudicated as harmonized and auditable.
- `mixed_unharmonized_excluded`:
  any unharmonized device mixing excludes the case from threshold unlock.

The primary threshold-governance estimate is the `same_device` estimate. `harmonized_device` is mandatory sensitivity analysis. A future threshold cannot be approved as global if it depends materially on mixing those strata.

## Cycloplegic Versus Noncanonical Policy

- Cycloplegic canonical refraction is mandatory for SE threshold unlock and for any fit-dependent unlock cell.
- Noncanonical cases remain in descriptive feasibility summaries and operational QC only.
- No threshold candidate may be justified by pooling canonical and noncanonical refractive data.

## Ortho-K Washout / Contamination Policy

- `current_or_recent_use = false`:
  eligible if other protocol criteria pass.
- `current_or_recent_use = true` with `washout_status = complete` and `optical_contamination_status = none`:
  eligible with explicit ortho-k stratum.
- `washout_status in {incomplete, unknown}` or `optical_contamination_status in {possible, present, unknown}`:
  descriptive-only, not unlock-eligible.

## Identifiability-Aware Outputs

The following outputs are mandatory in analysis tables and appendices:

- `supported_for_individual_fit`
- `unsupported_reason`
- `fit_support_preview`
- `low_confidence_reasons`
- `non_identifiability_causes`
- profile-likelihood classification:
  - `bounded`
  - `one_sided_flat`
  - `broadly_flat`

These outputs are not nuisance metadata. They are part of the unlock evidence.

## Candidate-Threshold Proposal Rule

A candidate threshold may be proposed only when all of the following are true:

- the relevant horizon-specific analysis has been frozen;
- adjudication is complete;
- bootstrap and profile-likelihood analyses have been run;
- the threshold candidate can be interpreted separately from protocol contamination;
- the proposal explicitly states whether the candidate is:
  - global;
  - regime-specific;
  - horizon-specific;
  - protocol-specific.

Even then, the threshold remains unapproved until the governance artifacts are updated and reviewed.

## External References

1. Wolffsohn JS, et al. IMI Clinical Myopia Control Trials and Instrumentation Report. https://myopiainstitute.org/imi-whitepaper/clinical-myopia-control-trials-and-instrumentation-report/
2. Jones D, et al. IMI - Instrumentation for Myopia Management. https://pmc.ncbi.nlm.nih.gov/articles/PMC12227030/
3. IMI 2025 interventions update summary. https://myopiainstitute.org/imi-whitepaper/imi-interventions-for-controlling-myopia-onset-and-progression-2025/
4. Logan NS, et al. Interventions for myopia control in children: a living systematic review and network meta-analysis. https://pubmed.ncbi.nlm.nih.gov/39945354/
5. Cochrane summary page on myopia control interventions. https://www.cochrane.org/news/interventions-slow-progression-short-sightedness-children
6. Wilson S, et al. Systematic review and meta-analysis on the agreement of non-cycloplegic and cycloplegic refraction in children. https://pmc.ncbi.nlm.nih.gov/articles/PMC9804580/
7. Sankaridurg P, et al. Comparison of noncycloplegic and cycloplegic autorefraction in children. https://pmc.ncbi.nlm.nih.gov/articles/PMC5698763/
8. He X, et al. Axial growth driven by physical development and myopia among children. https://pmc.ncbi.nlm.nih.gov/articles/PMC9267224/
9. Tideman JWL, et al. Axial length growth and risk of developing myopia in European children. https://pmc.ncbi.nlm.nih.gov/articles/PMC6002955/
10. Chen X, et al. Increased corneal toricity after long-term orthokeratology lens wear. https://pmc.ncbi.nlm.nih.gov/articles/PMC6218724/
11. Wieland FG, et al. On structural and practical identifiability. https://www.sciencedirect.com/science/article/pii/S245231002100007X
12. Raue A, et al. Structural and practical identifiability analysis by exploiting the profile likelihood. https://academic.oup.com/bioinformatics/article/25/15/1923/213246
13. Kreutz C, et al. Likelihood based observability analysis and confidence intervals for predictions of dynamic models. https://pmc.ncbi.nlm.nih.gov/articles/PMC3490710/
14. Riley RD, et al. Evaluation of clinical prediction models, part 1: bootstrap for internal validation. https://pmc.ncbi.nlm.nih.gov/articles/PMC10772854/
