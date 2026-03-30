# Operational Safety and Observational Reporting of Provenance-Aware Replay Windows and Model-Conditioned Ranking Stability in Frozen Pediatric Myopia Digital Twin Cohorts

*Research-only observational methodological preprint assembled from a frozen, auditable Paper 2 release package.*

## Abstract

**Background:** Observational pediatric myopia care generates longitudinal data under treatment switching, discontinuation, orthokeratology-related washout, incomplete adherence evidence, and heterogeneous measurement provenance. If those conditions are compressed into cleaner analytic labels, replay and ranking outputs can be overinterpreted.

**Methods:** Paper 2 reports a frozen empirical package as observational, research-only original research. STROBE and RECORD were used as the primary reporting frames. TRIPOD, TRIPOD+AI, and PROBAST+AI were used only as limited internal lenses for outcome definition, applicability, and overclaim control. Eye-level episodes encoded treatment provenance, switching, washout, contamination, device family, cycloplegia status, adherence evidence, and auditable reason codes. Replay windows were constructed deterministically at 12-month, 24-month, and 36-month horizons. Operational states were preserved as evaluable, gray zone or human review, blocked, not-run, empty, or insufficient evidence. Axial length remained the primary structural endpoint and spherical equivalent remained the required secondary output. Ranking stability was evaluated only within replay-eligible windows as a model-conditioned evidence layer.

**Results:** The frozen release yielded a bounded reporting surface rather than a single analytic cohort. Provenance determined whether windows remained interpretable enough for replay, orthokeratology-related washout and measurement lineage remained explicit constraints, and blocked or insufficient strata remained visible in the main narrative. Caveat-heavy outputs were retained as gray-zone or human-review results rather than promoted into clean evaluable claims. Ranking outputs remained replay-qualified, stratum-specific, and inseparable from their caveat structure.

**Conclusions:** This manuscript provides a conservative preprint-style account of a frozen pediatric myopia digital-twin release. It does not estimate causal treatment effects, establish therapeutic superiority, approve thresholds, or support clinical readiness. Its contribution is a release-backed reporting architecture in which provenance, replay eligibility, operational states, and model-conditioned ranking remain visible without hiding unsupported windows or governance constraints.

## 1. Introduction

Pediatric myopia management produces longitudinal records under treatment switching, discontinuation, incomplete adherence evidence, variable cycloplegia, changing device lineage, and modality-specific washout concerns. Those features are not nuisance details. They affect whether later observations can be interpreted in relation to earlier exposure history and whether replayed trajectories or ranking outputs can be discussed without overstating what the underlying data support.

That makes Paper 2 a reporting problem as much as an analytic one. A frozen release can look cleaner than it is if blocked windows, provenance ambiguity, or measurement caveats are hidden between data assembly and manuscript prose. The risk is not only statistical overreach. It is editorial overreach: a numerically tidy paper can imply support that the release itself does not provide.

Paper 2 therefore addresses a narrower question than clinical validation, comparative effectiveness, or causal inference. The goal is to show what can be reported conservatively from a frozen observational package while keeping supported and unsupported states equally visible. The manuscript centers provenance-aware episode construction, deterministic replay-window eligibility, explicit operational states, and model-conditioned ranking within replay-supported windows. Axial length remains the primary structural endpoint and spherical equivalent remains the required secondary output.

This framing is intentionally methodological and research-only. The paper does not argue that observed-treatment replay proves treatment benefit, that ranking outputs identify the best treatment, or that the current release supports care-facing use. Instead, it presents a structured account of how a deterministic digital-twin program can report frozen observational evidence without erasing block reasons, caveat-heavy outputs, or non-use boundaries.

## 2. Methods

### Study Design and Reporting Frame

Paper 2 was rebuilt as observational, research-only original research anchored to the frozen Paper 2 release package rather than to mutable working files or internal review surfaces. STROBE and RECORD were used as the primary reporting frames because the manuscript depends on transparent cohort definition, lineage, exclusions, and reporting constraints. TRIPOD, TRIPOD+AI, and PROBAST+AI were used only as limited internal lenses for outcome definition, applicability, and overclaim control where replay or ranking outputs might otherwise be mistaken for full prediction-model validation claims. They were not used as badges of compliance, quality certification, or clinical readiness.

The manuscript was explicitly non-causal and non-comparative. Replay was treated as an observational, model-conditioned consistency layer anchored to recorded exposure histories. Ranking was treated as a bounded robustness layer inside replay-eligible windows. No result was intended to estimate therapeutic efficacy, establish superiority, unlock thresholds, or justify deployment.

### Frozen Release Package and Reporting Population

The empirical source of truth was the closed Paper 2 release package, including release manifests, lineage manifests, acceptance-state summaries, bundle-level provenance, and frozen analysis outputs. Release-backed statements were retained; statements that depended on non-visible or non-frozen artifacts were avoided. This keeps the manuscript aligned with the release note, sign-off decision, evidence ledger, and claims boundary rather than with a more polished but less auditable narrative.

The eye series remained the reporting unit for fit-dependent analyses. The reporting population was organized across nested layers: the frozen eye-series base, reconstructed treatment episodes, candidate replay windows, and replay-eligible versus blocked or otherwise unsupported subsets. Where cohort, flow, or stratum counts are needed in a later typeset pass, they should be copied directly from the frozen release artifacts rather than reconstructed from narrative summaries.

### Treatment Provenance and Episode Construction

Eye-level episode construction translated recorded longitudinal histories into units suitable for conservative replay and ranking interpretation. Each episode preserved treatment class, exposure start and stop metadata, switching information, adherence evidence, washout status, contamination status, device family, cycloplegia status, provenance-completeness flags, and auditable reason codes. Provenance served as a gate on interpretability. It did not solve confounding and was not presented as a causal-adjustment mechanism.

This provenance layer was especially important around discontinuation and washout. Atropine cessation, soft optical discontinuation, and orthokeratology stop windows were not treated as interchangeable simply because each crossed a stop date. Orthokeratology-related residual optical effects, contamination risk, and washout ambiguity remained explicit rather than normalized away. The point of episode construction was to preserve the conditions under which a later window could still be discussed safely.

### Replay-Window Construction and Operational States

Replay windows were constructed deterministically by patient, eye, and horizon, with released horizons fixed at 12 months, 24 months, and 36 months. For each requested horizon, the latest training cut that still admitted the corresponding evaluation cut was used. Each window carried the observed treatment strategy, training cut, evaluation cut, analysis track, device stratum, cycloplegia stratum, orthokeratology stratum, replay-eligibility status, and auditable reason codes.

Replay eligibility was treated as a result rather than as a preprocessing footnote. A window could remain replay-eligible or could be retained as blocked, empty, not-run, or otherwise unsupported when provenance, washout, measurement lineage, or design restrictions prevented fit-dependent interpretation. For manuscript-facing restraint, a gray-zone or human-review overlay was added for outputs that remained numerically visible but were too caveat-heavy to be promoted into clean evaluable interpretation, such as prior-dominated signal, materially incomplete provenance, or confounding-sensitive windows. This overlay did not replace the frozen governance categories. It made the interpretation boundary more visible.

### Endpoints and Bounded Ranking Outputs

The primary endpoint for fit-dependent reporting remained axial length because it is the structural endpoint of the program and the least vulnerable to cycloplegia-related refractive distortion. The secondary endpoint remained spherical equivalent, interpreted under stricter provenance caveats and never treated as structurally interchangeable with axial length. Forecast summaries and low-confidence reporting were retained by released strata rather than pooled into a single performance claim.

Operational endpoints included replay eligibility, governance-state assignment, low-confidence burden, and threshold visibility. Those operational outputs did not replace structural outcomes. They described where the release package supported interpretation and where it required abstention. Ranking outputs were interpreted only within replay-eligible windows and remained stratified by analysis track and device context, keeping `primary_D` separate from `sensitivity_only`, keeping same-device contexts separate from harmonized-device contexts, and keeping `mixed_unharmonized` outside fit-dependent evaluable claims. Thresholds remained blocked or unapproved pending governance and were not rewritten as absent-by-accident values.

### Sensitivity Analyses and Evidence-Layer Separation

Sensitivity analyses were descriptive and release-backed. Same-device and harmonized-device strata were not pooled. Orthokeratology-related post-stop windows retained their washout caveats. Cycloplegia context remained material for spherical-equivalent interpretation. Provenance completeness and adherence evidence remained part of interpretive gating rather than silent exclusion metadata.

Pilot-informed synthetic recovery remained a separate evidence layer. It informed the design envelope for practical-identifiability discussion, but it was not merged with real-patient observational support and was not presented as recovery of latent truth in children. That distinction was preserved in both methods and discussion so synthetic evidence could not be mistaken for clinical validation.

## 3. Results

### Frozen Reporting Surface

The frozen release produced a bounded reporting surface rather than a single analytic cohort. At manuscript level, that surface included the eye-series base, reconstructed episodes, candidate replay windows, replay-eligible subsets, and explicitly blocked, empty, not-run, or insufficient-evidence strata. This nested structure mattered because the empirical population of the paper was defined by provenance-aware eligibility rather than by a simple treated-versus-untreated comparison.

As a result, exclusions, device lineage, and governance states remained part of the empirical narrative instead of disappearing between data source and result summary. The paper therefore reports a surface of supported and unsupported states, not a single consolidated performance verdict.

### Provenance-Aware Eligibility and Blocked States

Episode reconstruction showed that exposure history was not reducible to nominal treatment labels. Start and stop metadata, adherence evidence, switching, washout, contamination, device family, and cycloplegia status all contributed to whether a later window remained interpretable enough for replay. Provenance therefore functioned as a gate on interpretability rather than as an after-the-fact annotation.

That distinction was most visible around discontinuation. Atropine cessation windows and orthokeratology-related post-stop windows could not be treated as equivalent simply because both crossed a stop date. Orthokeratology-related washout and contamination remained explicit interpretation constraints, and replay eligibility changed accordingly. The empirical contribution of this layer was not a treatment-effect estimate. It was a provenance-aware separation between windows that could remain visible and windows that had to stay blocked or heavily caveated.

### Endpoint Reporting Across Released Strata

Across frozen strata, axial length remained the primary structural endpoint because it remained the most defensible structural readout under heterogeneous treatment provenance and measurement context. Spherical equivalent remained a required secondary output because it preserved clinical relevance while also exposing the fragility of refractive interpretation under variable cycloplegia and post-orthokeratology conditions. This endpoint hierarchy remained visible throughout the rebuilt manuscript.

Forecast summaries and low-confidence reporting were therefore kept within their released strata rather than pooled into a single summary statistic. That choice kept structural reporting, refractive reporting, and operational caveats aligned with the conditions under which they were generated. It also prevented low-confidence burden from disappearing into supplement-like metadata.

### Ranking Stability Within Replay-Eligible Windows

Ranking stability was reported only where replay eligibility, provenance completeness, and fit support were sufficient for the output to remain visible. Even within that restricted surface, ranking remained a model-conditioned evidence layer rather than a claim about best treatment. Results therefore stayed stratified by analysis track and device context, with `primary_D` kept separate from `sensitivity_only`, same-device contexts kept separate from harmonized-device contexts, and `mixed_unharmonized` left outside fit-dependent evaluable claims.

Operationally, abstention was implemented by preserving blocked or gray-zone states rather than fabricating an ordering where the release did not support one. That made the ranking result narrower, but scientifically cleaner. The manuscript therefore reports ranking stability only in the same breath as its eligibility conditions and caveat channels.

### Sensitivity and Robustness Observations

Sensitivity analyses reinforced that interpretability depended on provenance and measurement context, not simply on the presence of a numerical output. Same-device and harmonized-device strata remained separated. Orthokeratology-related washout and contamination continued to delimit interpretable post-stop windows. Cycloplegia context remained material for spherical-equivalent interpretation. Where the release surfaced low-confidence or insufficient-evidence states, those states remained visible rather than being rewritten as noise around an otherwise clean signal.

Pilot-informed synthetic recovery remained useful as synthetic evidence for design-envelope checking, but it did not upgrade the observational claims of the frozen cohort analyses. Likewise, threshold states remained governance outcomes rather than manuscript-cleanup targets: blocked or unapproved thresholds stayed visible as part of the result surface.

## 4. Discussion

### Main Interpretation

The main result of Paper 2 is a conservatively bounded reporting architecture rather than a single performance verdict. Frozen cohorts, provenance-aware episodes, deterministic replay-window construction, explicit governance states, and replay-qualified ranking stability together define what the release can and cannot support. The manuscript becomes more scientifically defensible when those layers remain separate.

In that sense, Paper 2 is methodological before it is promotional. It shows how to report deterministic digital-twin outputs without converting every numerical surface into a claim of efficacy, transportability, or care readiness. The paper is narrower than a validation study, but also more honest about the conditions under which its outputs remain interpretable.

### Why Visible Blocked States Matter

Blocked windows are results. Empty cells are results. Not-run and insufficient-evidence strata are results. Gray-zone or human-review outputs are results. Treating those states as part of the empirical surface is not editorial caution added after the fact; it is the consequence of provenance dependence, orthokeratology washout risk, device comparability limits, cycloplegia sensitivity, and sparse observational structure.

That visibility matters because hidden abstention is easy to misread as silent success. By keeping unsupported windows explicit, the manuscript makes it harder to mistake a release-backed research package for a clean comparative study. The result is less compact than a performance-summary paper, but more aligned with the evidence boundary fixed by the release package.

### Relationship to Reporting Frameworks

STROBE and RECORD were useful because they kept cohort definition, lineage, exclusions, and data-source transparency central rather than peripheral. TRIPOD, TRIPOD+AI, and PROBAST+AI were useful only in a narrower sense. They sharpened outcome definition, applicability, and overclaim control for replay and ranking outputs without converting the manuscript into a completed prediction-model validation study. These frameworks therefore functioned as reporting lenses, not as badges.

### Strengths

The rebuilt preprint has several strengths that are preserved from the source corpus. The release anchor is deterministic and auditable. The provenance ontology is explicit. Replay eligibility and governance states remain visible rather than absorbed into preprocessing. Axial length remains the primary structural endpoint while spherical equivalent remains the required secondary output. Ranking stays model-conditioned and stratum-specific rather than being flattened into a global ordering.

A second strength is editorial discipline. The manuscript surface now follows a preprint-style IMRAD flow instead of an internal review bundle. That makes the paper easier to read without changing the scientific boundary fixed by the sign-off, evidence ledger, claims boundary, and reporting checklist.

### Limitations and Explicit Non-Use

The limitations are as important as the strengths. The study is observational and confounding-sensitive. Replay is not causal inference. Ranking stability is not therapeutic superiority. Thresholds remain blocked or unapproved pending governance. `mixed_unharmonized` remains outside fit-dependent evaluable claims. Gray-zone overlays do not solve missing provenance; they only stop the manuscript from hiding it. Synthetic recovery remains synthetic evidence rather than real-patient latent truth. External transportability, clinical readiness, and comparative-effectiveness claims remain outside the support of the frozen package.

The rebuilt manuscript also remains intentionally conservative where frozen numeric artifacts are not visible in the local manuscript layer. Cohort-flow counts, stratum counts, and final figure or table exports should be inserted only from the closed release artifacts named in the source stack. They should not be recreated from memory, inferred from draft PDFs, or back-filled from mutable work products.

### Future Validation Boundary

Any future threshold approval, prospective clinical evaluation, external transportability claim, or care-facing utility analysis requires evidence outside the current Paper 2 release boundary. Those claims would need a separately frozen package and a different manuscript objective. Paper 2 should therefore be read as original research on conservative observational reporting under a deterministic pediatric myopia digital-twin program, not as a clinical efficacy paper and not as a deployment paper.

## References

This reference list remains a conservative drafting spine for the present preprint build.

### External methodological and topical references

1. Collins GS, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378.
2. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. BMJ 2025;388:e082505.
3. Ramspek et al. 2021 on prediction versus etiologic or causal research. PMID 34392488.
4. Dahabreh et al. 2024 on minimum requirements for causal language in observational studies. PMID 38722735.
5. Lee et al. 2024 meta-analysis of atropine cessation and rebound. PMID 38318144.
6. LAMP phase-3 washout and cessation follow-up. PMID 34627809.
7. MiSight cessation study 2025 and BLINK2 2025 direct cessation evidence. PMID 40132119 and related direct-study support.
8. Bullimore 2025 and Chiu et al. 2023 on optical discontinuation and rebound heterogeneity.
9. Wu et al. 2009 on residual orthokeratology effects. PMID 19816186.
10. Wan et al. 2019 on orthokeratology washout. PMID 31704093.
11. Lau et al. 2019 on transient axial shortening and rebound during orthokeratology cessation. PMID 31360614.
12. Batres et al. 2024 on post-orthokeratology recovery heterogeneity. PMID 38467534.
13. Mattern et al. 2023 on axial-length measurement comparability. PMID 37364606.
14. Chow et al. 2024 on pediatric biometer repeatability and agreement. PMID 38760986.
15. McConnell et al. 2025 on axial-length versus refractive inter-device agreement. PMID 40003223.
16. Penaranda et al. 2024 on cycloplegia effects on refractive and axial repeatability. PMID 39090603.

### Release-backed internal documents governing manuscript scope

17. Paper 2 Scientific Sign-Off v1.
18. Paper 2 Claims Boundary v1.
19. Paper 2 Evidence Ledger v1.
20. Paper 2 Reporting Checklist v1.
21. Paper 2 Release Note v1.
22. P2 Source Map.
23. P2 Claim-to-Source Map.
