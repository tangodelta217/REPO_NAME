# Pilot Study Protocol v1.1

## Status

- research-only operational protocol for site activation;
- not a care pathway;
- not an automated clinical recommendation protocol;
- aligned with repo canon v1 and pre-pilot data governance.

## Purpose

This document operationalizes a site-level pilot for longitudinal capture of pediatric myopia visits that can later be evaluated with the deterministic digital twin v1, without changing:

- the accepted three-state mathematical core;
- frozen population priors;
- the current Paper 2 threshold block;
- the repo boundary that forbids automated treatment recommendations.

## Truth Labels

### Evidence Established

- axial length (AL) is the primary structural endpoint for myopia progression assessment in the repo canon and is widely recognized as a key outcome in myopia control research;
- cycloplegic refraction is the canonical refractive measurement for pediatric myopia research because accommodation can materially bias non-cycloplegic measurements;
- orthokeratology can leave residual optical/corneal effects after discontinuation, so recent use and washout status must be captured explicitly;
- protocol execution, consent, training, record integrity, and safety reporting must be documented and operationally feasible.

### Working Hypothesis

- a site that captures AL, cycloplegic SE, treatment history, device provenance, washout status, and deviations in a harmonized way will generate a pilot dataset auditable enough for model-conditioned analysis;
- same-device or documented harmonization reduces avoidable measurement ambiguity across visits;
- passive capture of environmental context improves interpretability and auditability even though `u_ENV` is not operationalized in v1.

### Design Decision

- this pilot is framed as research data collection and analysis support, not as therapeutic assignment;
- AL is the primary endpoint and cycloplegic spherical equivalent (SE) is the canonical refractive secondary endpoint;
- actual site-specific visit windows, recruitment targets, and local regulatory categorization must be completed by the site PI, sponsor, and IRB/IEC before first enrollment;
- all study records must use deidentified study IDs only and must not contain PHI in repo-facing artifacts.

### Speculation

- any site-specific recruitment target, retention goal, or visit interval not yet approved locally;
- any claim that pilot observations establish comparative clinical efficacy;
- any use of environmental metadata as a causal treatment-response channel in v1.

## Research Question

Can a site collect longitudinal pediatric myopia data with sufficient clinical, device, and observational provenance to support auditable model-conditioned analysis under repo v1 boundaries?

## Objectives

### Primary Objective

- establish whether longitudinal AL capture is feasible, harmonized, and auditable enough for v1-compatible analysis.

### Secondary Objectives

- establish whether cycloplegic SE can be captured canonically alongside AL at the same visit;
- document treatment exposure, especially orthokeratology status and washout/optical contamination;
- quantify how often visits remain canonical versus noncanonical for model-conditioned use;
- document adverse events (AEs), protocol deviations, operator training, and device QC under a site-usable operational binder.

## Study Design

- observational pilot;
- site may implement retrospective abstraction, prospective collection, or a hybrid approach, but the mode must be declared before first enrolled or abstracted record;
- no randomization or intervention assignment is defined by this repo document;
- all treatment decisions remain under ordinary clinical care outside the software.

## Study Population

### Intended Population

- children with typical pediatric axial myopia seen in routine or pilot-associated clinical workflows;
- approximate operational age range: 6 to 15 years, consistent with current repo pilot framing.

### Inclusion Framework

The repo-ready inclusion framework is intentionally minimal:

- deidentified study subject ID available;
- at least one eye with myopia-relevant longitudinal follow-up under site records;
- AL and cycloplegic SE available or planned according to the local pilot workflow;
- treatment history and orthokeratology status capturable from source records or prospective visit workflow.

### Exclusion Framework

The repo-ready exclusion framework is also intentionally minimal:

- records that cannot be deidentified adequately;
- visits whose source data are too incomplete to interpret even descriptively;
- syndromic, pathological, or very-early-onset cases when the site PI determines they fall outside the ordinary pediatric axial myopia workflow defined for this pilot.

Local IRB/IEC, sponsor, and PI may add locally required eligibility detail, but this document does not invent additional clinical thresholds.

## Endpoints

### Primary Endpoint

- longitudinal AL captured per eye, with device provenance sufficient for same-stack interpretation or explicit harmonization review.

### Secondary Endpoints

- cycloplegic SE per eye at visits considered canonical;
- proportion of visits classified as canonical versus noncanonical for model-conditioned use;
- completeness of orthokeratology washout and optical contamination metadata;
- completeness of device metadata, operator traceability, and QC documentation;
- AE incidence and severity distribution as recorded in the research safety log;
- protocol deviation frequency and categories.

### Exploratory Endpoints

- deterministic model fit support status by eye and regime when analysis is later performed under repo v1;
- descriptive feasibility of passive `environment_context` capture:
  - `outdoor_time_band`
  - `near_work_band`
  - `light_exposure_context`
  - `school_intensity_proxy`

## Visit-Level Operational Requirements

Every pilot visit intended for repo-compatible serialization should close, explicitly or as auditable missingness:

- visit header and deidentified subject/site/visit IDs;
- patient age in years at visit;
- treatment context and adherence source when relevant;
- orthokeratology current/recent use, washout status, washout hours if observed, and optical contamination status;
- cycloplegia status and refractive canonicality;
- eye-level AL and SE, and keratometry if available;
- device metadata by modality, including manufacturer, model, software version, site device ID, operator code, measurement order, time of day, and harmonization status;
- AE review;
- protocol deviation review;
- passive `environment_context`.

## Canonical Measurement Policy

### Axial Length

- AL is the primary structural endpoint;
- the same device stack should be used longitudinally whenever feasible;
- if device stack changes, harmonization status must be explicitly recorded rather than assumed.

### Refraction

- cycloplegic SE is the canonical refractive endpoint for v1 research use;
- non-cycloplegic refraction may still be stored for audit or descriptive use, but it is noncanonical for the main v1 clinical contract.

### Orthokeratology

- any current or recent orthokeratology use must be declared explicitly;
- washout completion must be stated categorically;
- suspected optical contamination must remain visible and must not be collapsed into generic noise.

## Device Harmonization And QC

Before a site starts enrollment or abstraction, it must have:

- a device inventory for AL, refraction, and keratometry modalities used in the pilot;
- a device QC log and calibration/QC routine appropriate to each instrument;
- a harmonization rule for any mixed-device workflow;
- named operator codes and training records;
- a documented process for software-version change capture.

## Safety

AE capture is research-operational and must not contain PHI.

Minimum safety obligations:

- record AEs using deidentified IDs only;
- classify event type, severity, seriousness, suspected relation, action taken, and outcome status;
- route referrals according to site clinical governance and the AE/referral SOP;
- separate ordinary research documentation from urgent clinical escalation responsibilities.

## Consent, Assent, And Privacy

- parental permission and child assent must follow local law and IRB/IEC approval;
- assent must reflect age, maturity, and psychological state;
- participation is voluntary and refusal or withdrawal must not be treated as clinical noncompliance;
- repo-facing datasets must be deidentified and must not include direct PHI.

## Data Handling

- source capture may occur in site systems or pilot CRFs approved by the site;
- the research dataset exported toward repo-compatible processing must use only study IDs;
- all protocol deviations, noncanonical visits, and data corrections must remain auditable.

## Quality Oversight

The site should maintain:

- site initiation checklist;
- examiner training checklist;
- device QC log;
- measurement deviation log;
- AE log;
- trial registration checklist if registration applies;
- version-controlled protocol amendments and local approvals.

## Analysis Boundary

This protocol does not authorize:

- automated treatment recommendation;
- automated clinical ranking claims;
- promotion of repo counterfactual outputs into standard-of-care advice;
- use of pilot data to lift blocked Paper 2 thresholds without a separate scientific governance step.

## Local Fields To Complete Before Site Opening

- `[SITE_NAME]`
- `[PI_NAME]`
- `[SPONSOR_OR_INTERNAL_OWNER]`
- `[RETROSPECTIVE_PROSPECTIVE_HYBRID_MODE]`
- `[LOCAL_REGULATORY_CATEGORY]`
- `[IRB_OR_IEC_REFERENCE]`
- `[TARGET_SAMPLE_SIZE_IF_REQUIRED_LOCALLY]`
- `[VISIT_WINDOWS_IF_FIXED_LOCALLY]`
- `[DATA_RETENTION_PERIOD_PER_JURISDICTION]`
- `[SAFETY_CONTACT_AND_ESCALATION_ROUTE]`

## Related Repo Documents

- `docs/clinical/CLINICAL_PROTOCOL_v1.md`
- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`
- `docs/clinical/ADVERSE_EVENT_AND_REFERRAL_SOP_v1.md`
- `docs/implementation/CLINICAL_INPUT_BRIDGE.md`
- `docs/research/PAPER_3_PILOT.md`

## External References

1. Jones D, et al. IMI - Instrumentation for Myopia Management. Invest Ophthalmol Vis Sci. 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12227030/
2. IMI Clinical Myopia Management Guidelines Report summary PDF. https://myopiainstitute.org/wp-content/uploads/2020/09/IMI-Clinical-Myopia-Management-Guidelines_FINALv2.pdf
3. ICH E6(R3) Step 4 Final Guideline, 06 January 2025. https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106.pdf
4. WHO ICTRP overview and WHO Trial Registration Data Set. https://www.who.int/clinical-trials-registry-platform/data/ and https://www.who.int/clinical-trials-registry-platform/network/who-data-set
5. OHRP Research with Children FAQs and Informed Consent FAQs. https://www.hhs.gov/ohrp/regulations-and-policy/guidance/faq/children-research/index.html and https://www.hhs.gov/ohrp/regulations-and-policy/guidance/faq/informed-consent/index.html
6. SPIRIT guidance and checklist. https://www.spirit-statement.org/
7. Long-term ortho-k discontinuation literature illustrating variable recovery and residual corneal effects. https://pmc.ncbi.nlm.nih.gov/articles/PMC6218724/
