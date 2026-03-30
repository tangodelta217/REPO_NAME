# P2 Master Manuscript

## Title

Operational Safety and Observational Reporting of Provenance-Aware Replay Windows and Model-Conditioned Ranking Stability in Frozen Pediatric Myopia Digital Twin Cohorts

## Abstract

### Background

Observational pediatric myopia care generates longitudinal data under treatment switching, discontinuation, orthokeratology-related washout, incomplete adherence evidence, and heterogeneous measurement provenance. If these conditions are compressed or hidden, replay and ranking outputs can be overinterpreted.

### Methods

This original research paper reports a frozen empirical package using STROBE and RECORD as the primary reporting frames and TRIPOD/TRIPOD+AI only as partial lenses for outcome definition, applicability, and limitations. Eye-level episodes encoded treatment provenance, adherence evidence, switching, washout, contamination, device family, and cycloplegia status. Replay windows were constructed deterministically at 12-month, 24-month, and 36-month horizons. Operational states were reported as evaluable, gray zone/human review, blocked, not-run, or insufficient evidence. Axial length remained the primary structural endpoint and spherical equivalent remained the required secondary output. Ranking stability was evaluated only within replay-eligible windows as a model-conditioned robustness layer.

### Results

The frozen release yielded a bounded reporting surface rather than a single analytic cohort. Provenance determined replay eligibility, orthokeratology-related washout and measurement lineage remained explicit interpretation constraints, and blocked or insufficient strata remained visible in the main results. Caveat-heavy outputs were retained as gray-zone/human-review results rather than promoted into clean evaluable claims. Ranking outputs remained replay-qualified and stratum-specific.

### Conclusions

This paper provides a conservative observational-reporting account of a frozen pediatric myopia digital-twin release. It does not estimate causal treatment effects, establish therapeutic superiority, or support clinical readiness; rather, it shows how provenance, replay eligibility, operational states, and model-conditioned ranking can be reported without hiding unsupported windows or governance constraints.

## Key Messages

- `What is already known on this topic`: observational myopia-control data include switching, discontinuation, washout ambiguity, and measurement heterogeneity that can distort replay or ranking if provenance is hidden.
- `What this study adds`: the frozen Paper 2 package is reported as a conservatively bounded operational surface in which replay eligibility, blocked states, gray-zone/human-review outputs, and model-conditioned ranking remain explicit rather than being compressed into a single performance claim.
- `How this study might affect research, practice, or policy`: the paper offers a conservative reporting template for deterministic digital-twin programs before causal, comparative-effectiveness, or care-facing claims are considered.

## Introduction

Pediatric myopia management generates longitudinal data under treatment switching, discontinuation, incomplete adherence evidence, variable cycloplegia, and changing device lineage. Those features are not incidental. They determine whether measurements can be compared across visits, whether post-treatment observations remain structurally interpretable, and whether observed-treatment replay can be discussed without overstating what the underlying evidence supports.

The reporting challenge is therefore one of operationally safe reporting as much as one of analysis. If blocked windows, provenance ambiguity, or measurement caveats are hidden, a release-backed observational package can be misread as if it were a clean comparative study. That risk is especially acute when replayed trajectories or ranking outputs are shown without the conditions that made them eligible to remain visible. In that setting, cleaner prose can produce weaker science.

Paper 2 addresses a narrower question than clinical validation, comparative effectiveness, or causal inference: what can be reported conservatively from a frozen observational package while keeping supported and unsupported states equally visible? The answer is framed as original research, but its contribution is operational and reporting-facing. The manuscript describes a frozen empirical surface built from provenance-aware episode construction, replay-window eligibility, operational state handling, and model-conditioned ranking inside replay-supported windows. Axial length remains the primary structural endpoint and spherical equivalent remains the required secondary output.

The main-text visual structure is equally explicit. Figure 2 summarizes episode construction, Figure 3 replay-window logic and block reasons, Figure 4 governance states under the frozen cohorts, Figure 5 ranking stability with visible caveats, and Table 4 the exclusions and non-claims that remain part of the reported result surface.

## Methods

### Study Design and Reporting Frame

Paper 2 was written as observational, research-only original research. The empirical source of truth was the frozen release package rather than mutable working directories or ad hoc reruns. STROBE and RECORD provided the primary reporting frames because the manuscript depends on transparent cohort definition, lineage, exclusions, and visible reporting constraints. TRIPOD and TRIPOD+AI were used only as partial lenses for outcome definition, applicability, and limitations where forecast or ranking outputs could otherwise be misread as full prediction-model validation claims. They were not used as badges of compliance or readiness.

The manuscript was explicitly non-causal and non-comparative. Replay was treated as an observational, model-conditioned consistency layer anchored to recorded exposure histories. Ranking was treated as a bounded robustness layer inside replay-eligible windows. No sentence in the analysis was intended to estimate treatment effects, establish therapeutic superiority, approve thresholds, or support care-facing deployment.

### Data Source, Release Freeze, and Cohort Definition

The empirical basis of Paper 2 was the frozen release package, including cohort freezes, lineage manifests, bundle provenance, and release-backed reporting summaries. The freeze defined the scope of the manuscript. Statements were manuscript-safe only if they were recoverable from that closed package.

The eye-series remained the reporting unit for fit-dependent analyses. The reporting surface was organized at four nested levels: the frozen eye-series base, reconstructed treatment episodes, candidate replay windows, and replay-eligible versus blocked or insufficient subsets. Sample description, exclusions, and flow counts should be copied directly from frozen artifacts at those levels rather than reconstructed from narrative summaries, because the freeze rather than the prose defines the empirical population of the paper.

### Episode Construction and Provenance Ontology

Eye-level episode construction was used to convert recorded longitudinal histories into reporting units compatible with replay and ranking interpretation. Episode semantics preserved treatment class, dose or design when relevant, exposure start and stop metadata, adherence evidence, switching information, washout status, contamination status, device family, cycloplegia status, provenance-completeness flags, and auditable reason codes. This provenance ontology did not solve confounding. Its purpose was to preserve whether a later observation remained interpretable enough to enter replay-qualified analysis.

This ontology was especially important around discontinuation and washout. Atropine cessation, soft optical discontinuation, and orthokeratology stop windows were not treated as empirically equivalent because the surrounding provenance determined whether a later window remained interpretable. Orthokeratology-related residual optical effects, contamination risk, and washout ambiguity were retained explicitly rather than normalized away.

### Replay-Window Construction

Replay windows were constructed deterministically by patient, eye, and horizon, with released horizons fixed at 12 months, 24 months, and 36 months. For each requested horizon, the latest training cut that still admitted the corresponding evaluation cut was used. Each window carried the observed treatment strategy, training cut, evaluation cut, analysis track, device stratum, cycloplegia stratum, orthokeratology stratum, replay-eligibility status, and auditable reason codes.

Replay eligibility was treated as a result, not a preprocessing footnote. A window could remain replay-eligible or could be retained as blocked or otherwise unsupported when provenance, washout, measurement lineage, or design restrictions prevented fit-dependent interpretation. Ranking analyses were restricted to the replay-eligible subset only.

### Operational States

The frozen package preserved explicit governance states such as evaluable, blocked, empty, not-run, and insufficient-evidence. For manuscript-facing conservative reporting, we added a gray-zone/human-review overlay for outputs that remained numerically visible but carried caveats incompatible with clean promotion into evaluable interpretation, such as prior-dominated signal, confounding-sensitive windows, or materially incomplete provenance. This overlay did not replace the frozen release categories. It made the interpretation boundary more visible in the manuscript.

Operational states were therefore reported as follows. `Evaluable` referred to windows or strata that remained replay-eligible and fit-supported under the frozen rules. `Gray zone / human review` referred to outputs that remained visible but required explicit caveat-driven restraint. `Blocked` referred to rule-based exclusion or unsupported interpretation, including provenance, cycloplegia, washout, contamination, or design blockers. `Not-run` referred to strata not executed under the frozen package. `Insufficient evidence` referred to strata in which the package remained too weakly informed for stable fit-dependent interpretation. Where the package used `empty`, that status was kept visible as a release property and was not rewritten as success or failure.

### Primary and Secondary Endpoints

The primary endpoint for fit-dependent reporting remained axial length because it is the structural endpoint of the program and the least vulnerable to cycloplegia-related refractive distortion. The secondary endpoint remained spherical equivalent, interpreted under stricter provenance caveats and never treated as structurally interchangeable with axial length. Forecast summaries and low-confidence reporting were retained by released strata rather than pooled into a single performance claim.

Additional operational endpoints were replay eligibility, operational state assignment, low-confidence burden, and threshold visibility. These operational endpoints were not substitutes for structural outcomes. They described where the release package supported interpretation and where it required abstention or restraint.

### Robust Ranking Metrics

Ranking outputs were treated as robust ranking metrics only within replay-eligible windows. In this paper, robustness meant that the ranking remained model-conditioned, stratum-specific, and inseparable from its caveat structure. Rankings were therefore interpreted only within their released strata, keeping `primary_D` separate from `sensitivity_only` and keeping same-device contexts separate from harmonized-device contexts. `mixed_unharmonized` remained outside fit-dependent evaluable claims.

Ranking metrics were not interpreted as treatment effects, comparative effectiveness, or therapeutic superiority. If the release marked a window as blocked, unsupported, or caveat-heavy enough to remain in the gray zone, the manuscript preserved that state instead of forcing a clean ordering.

### Sensitivity Analyses

Sensitivity analyses were descriptive and release-backed. They preserved separation by device lineage, analysis track, orthokeratology provenance and washout status, cycloplegia context, and provenance completeness or adherence evidence. Same-device and harmonized-device strata were not pooled. Orthokeratology-related post-stop windows retained their washout caveats. Pilot-informed synthetic recovery remained a separate evidence layer and was not merged with real-patient observational support.

## Results

### Frozen Reporting Surface and Cohort Scope

The frozen release yielded a bounded reporting surface rather than a single analytic cohort. At manuscript level, that surface included the eye-series base, reconstructed episodes, candidate replay windows, replay-eligible subsets, and explicitly blocked, not-run, or insufficient strata. This nested structure mattered because the empirical population of the paper was defined by provenance-aware eligibility rather than by a simple treated-versus-untreated comparison.

As a result, sample description was naturally organized around the freeze, the episode layer, and the replay layer. This reporting strategy made exclusions and device lineage part of the empirical narrative instead of letting them disappear between data source and results.

### Provenance-Aware Episode Construction and Replay Eligibility

Episode reconstruction showed that exposure history was not reducible to nominal treatment labels. Start and stop metadata, adherence evidence, switching, washout, contamination, device family, and cycloplegia status all contributed to whether a window remained interpretable enough for replay. Provenance therefore functioned as a gate on interpretability rather than as an after-the-fact annotation.

This was especially important around discontinuation. Atropine cessation windows and orthokeratology-related post-stop windows could not be treated as equivalent simply because both crossed a stop date. Orthokeratology-related washout and contamination remained explicit interpretation constraints, and replay eligibility changed accordingly. The empirical contribution of this layer was not a treatment-effect estimate. It was a provenance-aware separation between windows that could remain visible and windows that had to stay blocked or heavily caveated.

### Operational States Under the Frozen Release

Operational states remained part of the result surface. `Evaluable` windows defined the subset in which fit-dependent interpretation could proceed under the frozen rules. `Blocked` windows preserved explicit reasons such as provenance conflict, washout ambiguity, cycloplegia incompatibility, design restriction, or the absence of an evaluable replay window. `Not-run` and `insufficient evidence` states preserved strata where the release did not support a stable reporting surface.

The gray-zone/human-review overlay captured a different problem: outputs that remained numerically visible but were too caveat-heavy to be promoted into clean evaluable interpretation. This prevented prior-dominated, confounding-sensitive, or materially provenance-limited outputs from being mistaken for cleanly interpretable evidence. Where the frozen package used `empty`, that status remained visible as a release property rather than being rewritten as either success or failure.

### Primary and Secondary Endpoint Reporting

Across frozen strata, axial length remained the primary structural endpoint because it remained the most defensible structural readout under heterogeneous treatment provenance and measurement context. Spherical equivalent remained a required secondary output because it preserved clinical relevance but also exposed the fragility of refractive interpretation under variable cycloplegia and post-orthokeratology conditions. This endpoint hierarchy remained visible throughout the results.

Forecast summaries and low-confidence reporting were therefore retained by released strata rather than pooled into a single summary statistic. That choice kept structural reporting, refractive reporting, and operational caveats aligned with the conditions under which they were generated.

### Robust Ranking Within Replay-Eligible Windows

Ranking stability was reported only where replay eligibility, provenance completeness, and fit support were sufficient for the output to remain visible. Even within that restricted surface, ranking remained a model-conditioned robustness layer rather than a claim about best treatment. Results therefore stayed stratified by analysis track and device context, with blocked, confounding-sensitive, prior-dominated, or otherwise weakly supported windows kept explicit.

Operationally, abstention was implemented by preserving blocked or gray-zone states rather than fabricating an ordering where the release did not support one. This made the ranking result narrower, but scientifically cleaner.

### Sensitivity Analyses

Sensitivity analyses showed that interpretability depended on provenance and measurement context, not simply on the presence of a numerical output. Same-device and harmonized-device strata remained separated. Orthokeratology-related washout and contamination continued to delimit interpretable post-stop windows. Cycloplegia context remained material for spherical-equivalent interpretation. Pilot-informed synthetic recovery remained useful as synthetic evidence for design-envelope checking, but it did not upgrade the observational claims of the frozen cohort analyses.

## Discussion

### Principal Findings

The main result of Paper 2 is a conservatively bounded reporting surface rather than a single performance verdict. Frozen cohorts, provenance-aware episodes, replay-window construction, explicit operational states, and within-window ranking stability together define what the package can and cannot support. The paper is stronger when those layers remain separate.

### Conservative Reporting Interpretation

Conservative reporting in this manuscript means refusing to overstate what the frozen release supports. Blocked windows are results. Gray-zone/human-review outputs are results. Not-run and insufficient-evidence strata are results. This is not editorial caution added after analysis. It is the empirical consequence of provenance dependence, orthokeratology washout risk, device comparability limits, cycloplegia sensitivity, and sparse observational structure. A cleaner paper would be easier to read, but less trustworthy.

### Relationship to Reporting Frameworks

STROBE and RECORD were useful because they kept cohort definition, lineage, exclusions, and data source transparency central rather than peripheral. TRIPOD and TRIPOD+AI were useful only in a narrower sense. They sharpened outcome definition, applicability, and limitation reporting for forecast and ranking outputs without converting the manuscript into a completed prediction-model validation study. These frameworks therefore functioned as reporting lenses, not as badges.

### Strengths and Limitations

Strengths of the paper include deterministic freeze discipline, explicit provenance ontology, visible replay eligibility, retained operational states, and preservation of axial length as the primary structural endpoint with spherical equivalent as the required secondary output. Those choices make the manuscript auditable and reduce the risk that numerical outputs will be overread.

The limitations remain equally explicit. The study is observational and confounding-sensitive. Replay is not causal inference. Ranking stability is not therapeutic superiority. `mixed_unharmonized` remains outside fit-dependent evaluable claims. Gray-zone overlays do not solve missing provenance; they only stop the manuscript from hiding it. Thresholds remain blocked or unapproved pending governance. Pilot-informed synthetic recovery remains synthetic evidence rather than latent truth observed in real children. External transportability, clinical readiness, and comparative effectiveness remain outside the support of the frozen package.

Paper 2 should therefore be read as original research on operationally safe reporting and observational interpretation under a deterministic pediatric myopia digital-twin program. Its contribution is a conservative IMRAD account of how provenance, replay eligibility, operational states, and model-conditioned ranking can be reported without converting them into claims of efficacy, superiority, or care readiness.

## References

Reference formatting in the final submitted manuscript should be adapted to journal style. The list below is a drafting spine for Paper 2 and remains subordinate to the final human reference pass.

1. Lee et al. 2024 meta-analysis of atropine cessation and rebound. PMID 38318144.
2. LAMP phase-3 washout and cessation follow-up. PMID 34627809.
3. MiSight cessation study 2025 and BLINK2 2025 direct cessation evidence. PMID 40132119 and related direct-study support.
4. Bullimore 2025 and Chiu et al. 2023 on optical discontinuation and rebound heterogeneity.
5. Wu et al. 2009 on residual orthokeratology effects. PMID 19816186.
6. Wan et al. 2019 on orthokeratology washout. PMID 31704093.
7. Lau et al. 2019 on transient axial shortening and rebound during orthokeratology cessation. PMID 31360614.
8. Batres et al. 2024 on post-orthokeratology recovery heterogeneity. PMID 38467534.
9. Mattern et al. 2023 on axial-length measurement comparability. PMID 37364606.
10. Chow et al. 2024 on pediatric biometer repeatability and agreement. PMID 38760986.
11. McConnell et al. 2025 on axial-length versus refractive inter-device agreement. PMID 40003223.
12. Peñaranda et al. 2024 on cycloplegia effects on refractive and axial repeatability. PMID 39090603.
13. Ramspek et al. 2021 on prediction versus etiologic or causal research. PMID 34392488.
14. Dahabreh et al. 2024 on minimum requirements for causal language in observational studies. PMID 38722735.
15. TRIPOD+AI statement 2024.
16. PROBAST+AI 2025 and PROBAST 2019 as partial reporting and applicability lenses only.
