# Observational Methodological Evaluation of Provenance-Aware Replay Windows and Model-Conditioned Ranking Stability in Frozen Pediatric Myopia Digital Twin Cohorts

## Article Type

`Research manuscript / observational methodological evaluation`

## Author Block

Carolina Picotti
Hospital Santa Bárbara, Puertollano, Spain

Mariano Millañanco
Universidad de Sevilla, Seville, Spain

Corresponding author: Mariano Millañanco
Corresponding email: marmilfer@alum.us.es

## Author Identifiers

Mariano Millañanco: https://orcid.org/0009-0009-3204-7317 (Universidad de Sevilla, Seville, Spain)
Carolina Picotti: ORCID registration pending (Hospital Santa Bárbara, Puertollano, Spain)

## Companion Draft Status

- Draft status: `COMPANION_DRAFT`
- Operational status: `NOT_FOR_POSTING`
- Publication status: `PUBLICATION_FIELDS_PENDING`
- Manuscript role: `companion manuscript to P1`
- Posting state: `not for posting yet`
- This companion manuscript is not being posted publicly at this stage.
- Publication fields pending:
  - `Carolina Picotti: ORCID registration pending (Hospital Santa Bárbara, Puertollano, Spain)`
  - `future external posting steps only if needed`

## Scientific Freeze Note

The scientific text of this companion manuscript is frozen pending future publication fields. Open items are limited to `Carolina Picotti: ORCID registration pending (Hospital Santa Bárbara, Puertollano, Spain)` and future external posting steps only if needed; they do not reopen the mathematical model, results, claims boundary, or validated figures and tables.

## Non-Clinical Use Notice

This manuscript is research-only. It should not be used for clinical decision-making, threshold approval, therapeutic ranking, or care deployment.

## Abstract

### Background

Observational pediatric myopia care generates longitudinal data under treatment switching, discontinuation, incomplete adherence evidence, orthokeratology-related washout, and heterogeneous measurement provenance. If those conditions are compressed or hidden, replay and ranking outputs can be overinterpreted.

### Methods

This observational methodological evaluation reports a frozen empirical study package using STROBE and RECORD as the primary reporting frames and TRIPOD/TRIPOD+AI only as partial lenses for outcome definition, applicability, and limitations. Eye-level episodes encoded treatment provenance, adherence evidence, switching, washout, contamination, device family, and cycloplegia status. Replay windows were constructed deterministically at 12-month, 24-month, and 36-month horizons. Operational states were reported as evaluable, gray zone/human review, blocked, not-run, or insufficient evidence. Axial length remained the primary structural endpoint and spherical equivalent remained the required secondary output. Ranking stability was evaluated only within replay-eligible windows as a model-conditioned robustness layer.

### Results

The frozen study package yielded a bounded reporting surface rather than a single analytic cohort. Provenance determined replay eligibility, orthokeratology-related washout and measurement lineage remained explicit interpretation constraints, and blocked or insufficient strata remained visible in the main results. Caveat-heavy outputs were retained as gray-zone/human-review results rather than promoted into clean evaluable claims. Ranking outputs remained replay-qualified and stratum-specific.

### Conclusions

This manuscript provides a conservative observational methodological account of a frozen pediatric myopia digital-twin study package. It does not estimate causal treatment effects, establish therapeutic superiority, or support clinical readiness; rather, it shows how provenance, replay eligibility, operational states, and model-conditioned ranking can be reported without hiding unsupported windows or governance constraints.

## Keywords

- `pediatric myopia`
- `axial length`
- `observational reporting`
- `treatment provenance`
- `observed-treatment replay`
- `model-conditioned ranking`

## Introduction

Pediatric myopia management generates longitudinal data under treatment switching, discontinuation, incomplete adherence evidence, variable cycloplegia, and changing device lineage. Those features are not incidental. They determine whether measurements can be compared across visits, whether post-treatment observations remain structurally interpretable, and whether observed-treatment replay can be discussed without overstating what the underlying evidence supports.

This manuscript addresses a narrower question than clinical validation, comparative effectiveness, or causal inference: what can be reported conservatively from a frozen observational package while keeping supported and unsupported states equally visible? The contribution is methodological and reporting-facing. Axial length remains the primary structural endpoint and spherical equivalent remains the required secondary output.

The manuscript is therefore positioned as an observational methodological evaluation. Replay is treated as observational and model-conditioned. Ranking is treated as a bounded robustness layer inside replay-eligible windows. No part of this paper should be read as evidence of patient-safety benefit, treatment superiority, threshold approval, or clinical deployment readiness.

## Methods

### Study Design and Reporting Frame

This manuscript is presented as observational, research-only original research. The empirical source of truth is the frozen study package rather than mutable working directories or ad hoc reruns. STROBE and RECORD are the primary reporting frames because the manuscript depends on transparent cohort definition, lineage, exclusions, and visible reporting constraints. TRIPOD and TRIPOD+AI are used only as partial lenses for outcome definition, applicability, and limitations where forecast or ranking outputs could otherwise be misread as full prediction-model validation claims.

### Data Source, Release Freeze, and Analytic Scope

The empirical basis of this manuscript is the frozen study package, including cohort freezes, lineage manifests, bundle provenance, and frozen reporting summaries. The freeze defines the scope of the manuscript. Statements are manuscript-safe only if they are recoverable from that closed package.

The eye-series remains the reporting unit for fit-dependent analyses. The reporting surface is organized at four nested levels: the frozen eye-series base, reconstructed treatment episodes, candidate replay windows, and replay-eligible versus blocked or insufficient subsets. Sample description, exclusions, and flow counts should therefore be carried from frozen artifacts rather than reconstructed loosely in narrative form.

### Episode Construction and Provenance Ontology

Eye-level episode construction converts recorded longitudinal histories into reporting units compatible with replay and ranking interpretation. Episode semantics preserve treatment class, dose or design when relevant, exposure start and stop metadata, adherence evidence, switching information, washout status, contamination status, device family, cycloplegia status, provenance-completeness flags, and auditable reason codes.

This ontology does not solve confounding. Its purpose is to preserve whether a later observation remains interpretable enough to enter replay-qualified analysis. Atropine cessation, soft optical discontinuation, and orthokeratology stop windows are not treated as empirically equivalent because the surrounding provenance determines whether a later window remains interpretable.

### Replay-Window Construction and Operational States

Replay windows are constructed deterministically by patient, eye, and horizon, with frozen horizons fixed at 12 months, 24 months, and 36 months. Each window carries the observed treatment strategy, training cut, evaluation cut, analysis track, device stratum, cycloplegia stratum, orthokeratology stratum, replay-eligibility status, and auditable reason codes.

Replay eligibility is treated as a result, not a preprocessing footnote. A window may remain replay-eligible or may be retained as blocked or otherwise unsupported when provenance, washout, measurement lineage, or design restrictions prevent fit-dependent interpretation. Operational states are reported as evaluable, gray zone/human review, blocked, not-run, or insufficient evidence. Where the frozen package uses `empty`, that status remains a frozen-package property and is not rewritten as success language.

### Endpoints and Bounded Ranking Outputs

The primary endpoint for fit-dependent reporting remains axial length because it is the structural endpoint of the program and the least vulnerable to cycloplegia-related refractive distortion. The secondary endpoint remains spherical equivalent, interpreted under stricter provenance caveats and never treated as structurally interchangeable with axial length.

Ranking outputs are treated as robust ranking metrics only within replay-eligible windows. In this manuscript, robustness means that the ranking remains model-conditioned, stratum-specific, and inseparable from its caveat structure. Ranking metrics are not interpreted as treatment effects, comparative effectiveness, or therapeutic superiority.

### Sensitivity Analyses

Sensitivity analyses are descriptive and freeze-constrained. They preserve separation by device lineage, analysis track, orthokeratology provenance and washout status, cycloplegia context, and provenance completeness or adherence evidence. Same-device and harmonized-device strata are not pooled. `mixed_unharmonized` remains outside fit-dependent evaluable claims.

### Ethics and Exemption

This manuscript is a theoretical and computational work. It does not involve human participants, patient data, biological samples, or any clinical intervention. No ethics committee approval or exemption determination was sought or required for this work.

### Consent Statement

Not applicable. No human participants, patient records, or identifiable data of any kind were involved in this study.

### Data Governance

This paper contains no patient-level data. All parameters, operating-point values, and illustrative quantities referenced in the manuscript are either derived from previously published literature (cited in the references) or defined as synthetic design values for the purposes of theoretical model specification. No proprietary or confidential data were used.

### Patient and Public Involvement (PPI)

Not applicable. This is a theoretical modeling paper. No patients or members of the public were involved in the design, conduct, or reporting of this work.

## Results

### Frozen Reporting Surface and Cohort Scope

The frozen study package yields a bounded reporting surface rather than a single analytic cohort. At manuscript level, that surface includes the eye-series base, reconstructed episodes, candidate replay windows, replay-eligible subsets, and explicitly blocked, not-run, or insufficient strata. This nested structure matters because the empirical population of the paper is defined by provenance-aware eligibility rather than by a simple treated-versus-untreated comparison.

### Provenance-Aware Replay Eligibility

Exposure history is not reducible to nominal treatment labels. Start and stop metadata, adherence evidence, switching, washout, contamination, device family, and cycloplegia status all contribute to whether a window remains interpretable enough for replay. Provenance therefore functions as a gate on interpretability rather than as an after-the-fact annotation.

Orthokeratology-related washout and contamination remain explicit interpretation constraints, and replay eligibility changes accordingly. The empirical contribution of this layer is not a treatment-effect estimate. It is a provenance-aware separation between windows that can remain visible and windows that must stay blocked or heavily caveated.

### Operational States and Endpoints

Operational states remain part of the result surface. `Evaluable` windows define the subset in which fit-dependent interpretation can proceed under the frozen rules. `Blocked` windows preserve explicit reasons such as provenance conflict, washout ambiguity, cycloplegia incompatibility, design restriction, or the absence of an evaluable replay window. `Not-run` and `insufficient evidence` states preserve strata where the frozen package does not support a stable reporting surface.

Across frozen strata, axial length remains the primary structural endpoint because it remains the most defensible structural readout under heterogeneous treatment provenance and measurement context. Spherical equivalent remains a required secondary output because it preserves clinical relevance but also exposes the fragility of refractive interpretation under variable cycloplegia and post-orthokeratology conditions.

### Model-Conditioned Ranking Within Replay-Eligible Windows

Ranking stability is reported only where replay eligibility, provenance completeness, and fit support are sufficient for the output to remain visible. Even within that restricted surface, ranking remains a model-conditioned robustness layer rather than a claim about best treatment. Abstention is implemented by preserving blocked or gray-zone states rather than fabricating an ordering where the release does not support one.

## Discussion

The main result of this manuscript is a conservatively bounded reporting surface rather than a single performance verdict. Frozen cohorts, provenance-aware episodes, replay-window construction, explicit operational states, and within-window ranking stability together define what the package can and cannot support.

Strengths include deterministic freeze discipline, explicit provenance ontology, visible replay eligibility, retained operational states, and preservation of axial length as the primary structural endpoint with spherical equivalent as the required secondary output. Limitations are equally explicit: the study is observational and confounding-sensitive; replay is not causal inference; ranking stability is not therapeutic superiority; `mixed_unharmonized` remains outside fit-dependent evaluable claims; and external transportability, clinical readiness, and comparative effectiveness remain outside the support of the frozen package.

This paper should therefore be read as an observational methodological evaluation of how provenance, replay eligibility, operational states, and model-conditioned ranking can be reported conservatively from a frozen pediatric myopia digital-twin study package. It is not a clinical deployment paper and should not be interpreted as direct patient-safety evidence.

## Statements

### Data Availability

No empirical dataset underlies this manuscript. The theoretical model specification, parameter definitions, and formal propositions are fully described in the text. Code implementations and synthetic simulation scripts, when developed as part of the subsequent empirical program (P3–P4), will be made available via a public repository at that stage. Requests regarding the current formulation may be directed to the corresponding author.

### Funding

This work received no external funding. No grants, institutional funding, or commercial sponsorship supported the preparation of this manuscript.

### Conflicts of Interest

The authors declare no conflicts of interest. No financial relationships, consultancy roles, equity interests, or other potential conflicts exist with respect to the subject matter of this manuscript.

### AI Disclosure

No AI tools were used in the preparation of this manuscript.

### Asset and Metadata Screening

This preprint contains no patient images, clinical photographs, or identifiable visual material. Figures 1–4 are schematic diagrams and tables generated for this manuscript. No embedded metadata, file properties, or ancillary files contain identifying information. The manuscript is submitted as a self-contained theoretical document with no supplementary files in v1.

## References

1. von Elm E, Altman DG, Egger M, Pocock SJ, Gotzsche PC, Vandenbroucke JP; STROBE Initiative. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457.
2. Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, Sorensen HT, von Elm E, Langan SM; RECORD Working Committee. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) statement. PLoS Med. 2015;12(10):e1001885.
3. Collins GS, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ. 2024;385:e078378.
4. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. BMJ. 2025;388:e082505.
