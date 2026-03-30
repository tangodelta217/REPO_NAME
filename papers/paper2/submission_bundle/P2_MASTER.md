# P2 Master Manuscript

## Title

Release-Backed Empirical Evaluation of Treatment Provenance, Observed-Treatment Replay, and Model-Conditioned Ranking Stability in a Deterministic Pediatric Myopia Digital Twin

## Abstract

Pediatric myopia management generates longitudinal data under treatment switching, incomplete adherence evidence, heterogeneous measurement context, and limited direct support for causal interpretation. In that setting, empirical reporting is vulnerable to overclaim unless provenance, replay eligibility, and blocked conditions remain explicit. Paper 2 addresses that reporting problem by converting a frozen evaluation package into a manuscript-level empirical layer that is auditable, release-backed, and explicitly research-only.

The empirical package is anchored to frozen cohort artifacts, deterministic provenance reconstruction, observed-treatment replay windows, and release-backed reporting bundles. Axial length remains the primary structural endpoint and spherical equivalent remains a required secondary output. Treatment provenance is reconstructed per eye-series into explicit episodes with treatment class, start and stop metadata, adherence evidence, switching information, washout status, contamination status, and provenance-completeness flags. Replay windows are then defined deterministically by patient, eye, and horizon, and are carried forward only when the release supports replay-eligible interpretation. Ranking stability is evaluated as a model-conditioned evidence layer under those replay-eligible windows, with blocked reasons and confounding-sensitive caveats retained explicitly. Forecast summaries, low-confidence burden, provenance and lineage auditability, and pilot-informed synthetic recovery are all reported as distinct evidence layers rather than collapsed into a single claim surface.

The contribution of Paper 2 is therefore not a claim of clinical validation, causal treatment effect estimation, or definitive therapeutic ranking. Rather, it is a manuscript-ready empirical account of what can be stated conservatively from the closed release package, what remains blocked or unapproved, and which interpretations must remain outside scope. The paper is intended for research reporting, methodological scrutiny, and later validation planning, not for care-facing deployment or threshold approval.

## Introduction

Empirical work in pediatric myopia control is difficult to report cleanly when the underlying evidence depends on longitudinal structure, changing treatment exposure, incomplete adherence information, and heterogeneous measurement conditions. Sparse observational histories can appear more decisive on paper than they actually are, especially when replayed trajectories or model-conditioned ranking outputs are summarized without preserving the conditions under which they were deemed interpretable. In such settings, a manuscript that hides blocked windows, compresses provenance ambiguity, or translates model-conditioned outputs into treatment claims can quickly drift beyond its evidentiary base.

Paper 2 was designed to prevent that drift. Whereas Paper 1 defined the foundational scientific specification of the deterministic digital twin, Paper 2 asks a narrower empirical question: what can be reported from a frozen, auditable release package without overstating clinical support? The answer depends not only on the fitted model outputs, but also on the release machinery that preserves provenance, lineage, governance status, and block reasons across the evaluation stack. The resulting manuscript is empirical, but it is empirical under explicit governance constraints rather than under an unrestricted prediction-study framing.

This distinction matters for both interpretation and scope. The closed Paper 2 package contains release-backed forecast summaries, low-confidence reporting, treatment-provenance outputs, observed-treatment replay windows, ranking stability outputs, and pilot-informed synthetic recovery analyses. It also retains explicit blocked, empty, not-run, and insufficient-evidence states, as well as unapproved thresholds. These are not editorial inconveniences to be smoothed away; they are part of the empirical result surface. Accordingly, the present manuscript is written as a research-only paper. It does not claim validation for care, causal treatment effects, threshold approval, external transportability by default, or deployment readiness.

## Problem statement

The practical problem addressed in Paper 2 is not whether the digital twin can already be used clinically, but whether the empirical outputs of a frozen evaluation package can be translated into a manuscript without collapsing their interpretation boundary. More specifically, the paper asks how to report treatment-provenance quality, replay eligibility, forecast summaries, low-confidence burden, ranking stability, and related caveats in a way that remains faithful to the release package from which those outputs were derived. The manuscript therefore treats the release as the source of truth and the paper as a disciplined rendering of that release, rather than as a venue for re-analysis.

Within that empirical surface, axial length remains the primary structural endpoint and spherical equivalent remains a required secondary output. This hierarchy is preserved in the reporting layer for the same reason it is preserved in the scientific canon: structural interpretation should not be inferred from refractive change alone when optical, corneal, and protocol effects may obscure the relationship between the two. Paper 2 does not revisit that scientific decision. Instead, it reports how a frozen evaluation package represents axial and refractive outputs across regimes, horizons, analysis tracks, and device strata while keeping their support level explicit.

Frozen cohort analysis, as used here, means that manuscript claims are derived from versioned cohort freezes, lineage manifests, bundle-level provenance, and release-backed artifact contracts rather than from mutable local outputs. The goal is to make the empirical paper reproducible and auditable at the manuscript level. The goal is not to upgrade the release into a definitive study of comparative treatment benefit.

## Why treatment provenance matters

Treatment provenance matters because replay-based interpretation is only as credible as the exposure history on which it is conditioned. In observational pediatric myopia care, treatment labels alone are insufficient. A regimen may have started earlier or later than documented, adherence may be unknown or only partially supported, switching patterns may be ambiguous, and orthokeratology-related washout or contamination may make apparently clean episodes scientifically uninterpretable. If those uncertainties are hidden, replay outputs can be mistaken for stronger evidence than they actually are.

For that reason, Paper 2 reconstructs provenance per eye-series into explicit treatment episodes rather than relying on informal chart labels. Each reconstructed episode carries treatment class, exposure start and stop, adherence status, adherence evidence source, switching information, washout status, contamination status, provenance-completeness status, and auditable reason codes. This is a conservative contract by design. Missing adherence evidence, unknown active-treatment adherence, unresolved episode-start metadata, or unknown treatment class do not simply weaken confidence; they remove the eye-series from replay-eligible fit-dependent interpretation when the release rules say they must.

This conservative handling is especially important for orthokeratology. Washout and contamination are preserved as distinct blockers rather than folded into generic missingness because their scientific consequences differ from ordinary documentation gaps. More broadly, provenance in Paper 2 is not a mechanism for resolving confounding or recovering causal exposure effects. It is a gating layer that determines whether observed-treatment replay is sufficiently interpretable to remain visible as research evidence within the frozen release.

## Cohort freeze and episode construction

The empirical analyses reported in Paper 2 begin from cohort freezes rather than from ad hoc patient pulls. Each cohort freeze is a deterministic, versioned object with explicit links to longitudinal input data, quality-control outputs, blocked-case records, provenance manifests, and raw bundle manifests. This design provides a stable substrate for manuscript reporting because the same frozen cohort can be traced through collection, lineage, bundle production, and final release packaging. The paper therefore relies on the closed release package and its manifests rather than on intermediate working directories.

Within those frozen cohorts, the eye remains the reporting unit for fit-dependent analyses. Episode construction proceeds from the freeze-level records into explicit eye-series treatment episodes, preserving exclusions and block reasons rather than treating them as preprocessing debris. Same-device and harmonized-device contexts remain separated, and `mixed_unharmonized` remains outside fit-dependent evaluable claims. This separation is part of the methodological discipline of the paper. It prevents the narrative from converting heterogeneous measurement contexts into an apparently uniform empirical base.

The outcome of this stage is not a cleaned cohort in the promotional sense. It is a release-backed analysis population with visible exclusions, visible provenance limits, and explicit eligibility boundaries. Paper 2 treats that visibility as a scientific feature, because an empirical manuscript is more credible when unsupported windows remain visibly unsupported.

## Observed-treatment replay windows

Observed-treatment replay windows are the core device through which Paper 2 connects frozen longitudinal data to ranking evidence. Replay windows are defined deterministically by patient, eye, and horizon, with horizons fixed at 12, 24, and 36 months in the closed release. Each window stores an identifier, the observed treatment strategy, a training cut, an evaluation cut, switching and adherence patterns, the analysis track, device stratum, cycloplegia stratum, orthokeratology stratum, replay-eligibility status, and auditable reason codes. The selection rule is also fixed: for a given eye and horizon, the window uses the latest training cut that still admits the requested evaluation horizon. If no such evaluation cut exists, the release records that condition explicitly rather than silently dropping it.

The replay itself remains model-conditioned throughout. The model is fit at the training cut, the observed treatment path is replayed forward to the evaluation cut under the deterministic runtime, the model is fit again at the evaluation cut, and the resulting model-conditioned ranking orders are compared between replayed and evaluation-fitted states. This procedure supports a consistency audit under observational support. It does not identify treatment effects, correct indication bias, or convert observed care into a causal experiment.

Replay eligibility is therefore a substantive result, not a preprocessing footnote. Windows may be labeled replay-eligible, design-blocked, provenance-blocked, cycloplegia-blocked, orthokeratology-blocked, or fit-unsupported, among other statuses. Corresponding reason codes such as prior-dominated signal, adherence ambiguity, insufficient switching information, confounding sensitivity, and absence of an evaluable counterfactual window remain explicit in the release outputs. Paper 2 preserves these reasons in the manuscript because they delimit what ranking stability can and cannot mean.

## Ranking stability methodology

Ranking stability in Paper 2 is not a global declaration of treatment superiority. It is a bounded evidence layer that asks whether the ordering of model-conditioned options remains sufficiently consistent when evaluated through replay-eligible observational windows. The methodological value of this layer is not that it settles which treatment is best, but that it tests whether a ranking signal survives the transition from an earlier fitted state and observed treatment path to a later fitted state under the frozen analysis rules.

That evidence layer is intentionally narrow. It is restricted to replay-eligible windows, retains explicit block reasons, and preserves separation between `primary_D` and `sensitivity_only` tracks as well as between same-device and harmonized-device strata. Windows in `mixed_unharmonized` contexts do not enter fit-dependent evaluable claims. Similarly, windows dominated by prior structure, weak identification, or unresolved confounding are not promoted into clean ranking evidence merely because a numerical output exists. In Paper 2, ranking stability is informative only when the release package says it is interpretable enough to remain visible, and even then it remains model-conditioned and research-only.

This framing is central to the manuscript. Observed-treatment replay can anchor ranking evaluation to actual longitudinal care histories, but it does not remove the observational limitations of those histories. For that reason, the paper uses ranking stability language rather than treatment-ranking language and consistency language rather than efficacy language. The manuscript is stronger for being disciplined here, not weaker.

## Results under frozen cohorts

The frozen release package yielded a multi-layer empirical result surface rather than a single summary verdict. First, governance outputs preserved explicit acceptance states across the release-backed matrix. Evaluable, blocked, empty, not-run, and insufficient-evidence cells remained visible instead of being collapsed into a binary success narrative. Thresholds likewise remained explicitly unapproved or blocked pending governance. These governance states are part of the reported results because they define where empirical interpretation is currently supportable and where it is not.

Second, the release preserved forecast reporting for axial length and spherical equivalent, together with low-confidence summaries, across the frozen analysis strata. These outputs were organized by regime, horizon, analysis track, and device stratum. Their role in the manuscript is descriptive and bounded: they are frozen research summaries under the released package, not care-facing acceptance limits and not evidence that every stratum is equally informative. Low-confidence burden is therefore retained in the results section rather than relegated to optional metadata, because uncertainty visibility is part of the empirical contribution of Paper 2.

Third, ranking evidence was reported only as a model-conditioned layer in replay-eligible windows. The release kept explicit replay block reasons, confounding-sensitive caveats, and prior-dominance warnings, and it maintained the planned separations between analysis tracks and device contexts. Accordingly, the ranking results in this manuscript should be read as replay-qualified consistency outputs that remain contingent on provenance completeness, fit support, and the design envelope of the release. They should not be read as evidence of therapeutic superiority or as a clinically settled ranking of interventions.

Fourth, the closed package also retained pilot-informed synthetic recovery outputs and cross-bundle provenance checks. Synthetic recovery was reported under a design envelope generated from the frozen model and priors rather than from latent truth observed in real children. Cross-bundle lineage and producer provenance were likewise audited explicitly before release. Together, these layers strengthen the auditability of the empirical package, but they do so in different ways. Engineering evidence, observational support, and synthetic evidence remain distinct in the manuscript because they support different kinds of claims.

## Sensitivity / robustness / known boundaries

The strongest form of robustness established in Paper 2 is release robustness rather than clinical robustness. The package is deterministic, self-contained, schema-backed, and auditable across collection, lineage, bundle, and release levels. Governance states remain explicit after release, and cross-bundle coherence can be inspected rather than assumed. Those properties matter because they make the empirical manuscript reproducible at the package level and reduce the risk that later editorial condensation silently rewrites the result surface.

At the same time, the paper intentionally preserves important boundaries on interpretability. Ranking stability remains bounded to replay-eligible windows and carries explicit caveats when signals are confounding-sensitive, prior-dominated, or otherwise weakly supported. Same-device and harmonized-device evidence remain separated. `mixed_unharmonized` remains outside fit-dependent evaluable claims. Thresholds remain blocked or unapproved. Synthetic recovery remains synthetic. None of these boundaries should be mistaken for temporary editorial incompleteness; they are part of the closed empirical design.

Accordingly, sensitivity in Paper 2 should be understood as bounded robustness under the released design envelope, not as open-ended transportability across care settings, devices, or cohorts. The manuscript can describe what remained stable or visible within the frozen strata, but it cannot use those findings to infer external generalization, readiness for care, or immunity to confounding. That larger question remains outside the current release.

## Discussion

Paper 2 contributes an empirical reporting layer that is tighter than a conventional observational manuscript and more informative than a simple release note. Its main value lies in showing that a deterministic digital twin program can be evaluated under a closed, auditable package without disguising the difference between interpretable and uninterpretable windows. By placing provenance, replay eligibility, governance status, and block reasons inside the manuscript surface, the paper makes explicit what many empirical reports leave implicit.

Evidence established in the closed package is limited but real. The release is deterministic and auditable. Governance states remain explicit. Forecast and low-confidence outputs are reportable by frozen strata. Ranking stability exists as a model-conditioned evidence layer in replay-eligible windows with explicit caveats. Synthetic recovery exists as pilot-informed synthetic evidence rather than as access to real-patient latent truth. These claims are all supported within the closed package and do not require extrapolation beyond it.

The manuscript also depends on several working hypotheses. One is that observed-treatment replay provides enough observational anchoring for ranking evidence to remain scientifically interpretable in a subset of windows. Another is that pilot-informed synthetic replay provides enough support to discuss practical-identifiability behavior within a bounded design envelope. These hypotheses are useful because they allow empirical analysis to proceed conservatively, but they remain hypotheses. They do not justify causal language, therapeutic ranking claims, or external generalization.

Several features of the paper are explicit design decisions rather than discovered truths. Claims are release-backed by rule. Blocked and empty cells remain visible. Same-device and harmonized-device strata remain separated. `primary_D` remains separated from `sensitivity_only`. `mixed_unharmonized` remains outside fit-dependent evaluable claims. These decisions make the manuscript less rhetorically smooth, but more auditable and less vulnerable to overclaim.

What remains outside the claim surface is equally important. The paper does not show validation for care, threshold approval, therapeutic superiority, individualized causal treatment effects, or external transportability beyond the release-backed context. It does not convert replay into causal inference, and it does not convert ranking stability into efficacy. In that sense, Paper 2 is best read as a disciplined empirical paper about bounded evidence under frozen observational conditions rather than as a near-clinical deployment study.

## Applicability and non-use

The applicability of Paper 2 is methodological and research-facing. The manuscript may inform how deterministic digital-twin outputs are packaged, audited, and reported under frozen cohort conditions. It may also help define what kinds of provenance, replay eligibility, and block-state visibility are needed before model-conditioned ranking evidence can even be discussed responsibly. In that sense, the paper can support future validation planning, cohort-curation standards, and manuscript governance for similar research programs.

Its non-use should remain explicit. Paper 2 is not a basis for patient-level clinical decision making, not a source of approved thresholds, not a causal estimate of treatment benefit, and not a definitive comparator of myopia-control strategies. It should not be used to claim that one intervention is best, that the system is validated for care, or that the current release generalizes to routine clinical settings outside the frozen evidence base. Any stronger applicability statement would require additional evidence from separately frozen validation packages and would therefore fall outside this manuscript.

## Limitations

The limitations of Paper 2 are not peripheral; they define the boundary of the paper. The first limitation is observational. Even when replay eligibility is satisfied, observed-treatment replay remains conditioned on documented exposure history within non-randomized care. Confounding-sensitive windows therefore remain confounding-sensitive, and replay consistency does not identify causal treatment effects.

The second limitation is provenance incompleteness. Missing adherence evidence, unresolved switching information, unknown treatment class, incomplete orthokeratology washout, contamination, or incomplete episode-start metadata can remove windows from fit-dependent interpretation. This conservatism is scientifically appropriate, but it also means that the evaluable empirical surface is narrower than the raw cohort surface.

The third limitation is measurement and stratum dependence. Same-device and harmonized-device analyses cannot be assumed to mean the same thing, and `mixed_unharmonized` contexts remain excluded from fit-dependent evaluable claims. More generally, release-backed support is stratified by regime, horizon, track, and device context. The results should therefore not be summarized as if they arose from a single homogeneous population-analysis setting.

The fourth limitation is evidentiary. Forecast summaries and low-confidence outputs are frozen research summaries, not approved operating thresholds. Synthetic recovery is useful for the design envelope it represents, but it is not equivalent to recovery of real-patient latent truth. External transportability, fairness across protected attributes, prospective clinical evaluation, and care-facing utility remain outside the closed release package. The manuscript can point to those omissions as future work, but it cannot solve them rhetorically.

## References

Reference formatting should be adapted to journal style in the final submitted version. Metadata below is normalized only where it is already available locally in the repo; remaining citation-shape decisions are left intentionally open for the final human reference pass.

Public methodological framing sources currently verified locally:

1. Collins GS, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378.
2. Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. BMJ 2025;388:e082505.

Manuscript-specific empirical claims should remain anchored to the frozen Paper 2 release package and its closed supporting documents, including:

- `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`
- `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`
- `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md`
- `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`
- `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`
- lineage-manifest and bundle-provenance artifacts when reproducibility or provenance claims are carried into manuscript form
- ranking-bundle and synthetic-recovery-bundle artifact families only as release-backed internal evidence layers, not as substitutes for external clinical validation
