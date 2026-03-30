# Release-Backed Empirical Evaluation of Treatment Provenance, Observed-Treatment Replay, and Model-Conditioned Ranking Stability in a Deterministic Pediatric Myopia Digital Twin

Operational journal target: `BMJ Open Ophthalmology`

Document status: `INTERNAL DRAFT`

Distribution status: `NOT FOR EXTERNAL SUBMISSION`

Local preview build date: `2026-03-25 04:50:58 CET`

## Abstract

### Background

Observational pediatric myopia data often include treatment switching, discontinuation, incomplete adherence evidence, orthokeratology-related washout ambiguity, and heterogeneous measurement provenance. Unless these conditions remain explicit, replay and ranking outputs can be overread.

### Methods

Paper 2 reports a release-backed empirical package built from frozen cohorts, deterministic treatment-provenance reconstruction, observed-treatment replay windows, and auditable reporting bundles. Axial length remained the primary structural endpoint and spherical equivalent remained a required secondary output. Eye-level episodes encoded treatment class, start and stop metadata, adherence evidence, switching, washout, contamination, device family, and cycloplegia status. Replay windows were retained only when the closed package supported replay-eligible interpretation, and ranking stability was evaluated only within those windows as a model-conditioned evidence layer with explicit block reasons and confounding-sensitive caveats.

### Results

The frozen package yielded a bounded empirical surface that included provenance-aware replay eligibility, visible governance states, forecast summaries, low-confidence reporting, blocked and insufficient strata, ranking stability in supported windows, and pilot-informed synthetic recovery as separate evidence layers. Orthokeratology-related washout and measurement provenance remained explicit interpretation constraints rather than hidden exclusions.

### Conclusions

Paper 2 does not claim clinical validation, causal treatment-effect estimation, comparative effectiveness, threshold approval, or definitive therapeutic ranking. Its contribution is a conservative empirical account of what can be reported from a frozen release package for research reporting, auditability, and methodological scrutiny under observational and model-conditioned limits.

## Introduction

Empirical reporting in pediatric myopia control becomes unstable when the observational structure of care is flatter than the structure of the data. Real longitudinal series can include treatment switching, partial cessation, uncertain adherence, changing instrumentation, variable cycloplegia, and orthokeratology-related contamination or washout effects. If those conditions are compressed into a single treated-versus-untreated label, later replay and ranking outputs can appear more decisive than the underlying evidence actually supports. Paper 2 addresses that reporting problem.

Whereas Paper 1 defined the scientific specification of the deterministic digital twin, Paper 2 addresses a narrower empirical question: what can be stated conservatively from a frozen, auditable observational release package without rewriting blocked states, provenance ambiguity, or governance caveats into cleaner but weaker science? The manuscript is therefore empirical, but it is empirical under release discipline. Its purpose is not to reopen the mathematics, not to recalculate results, and not to transform release-backed outputs into causal or care-facing claims.

This framing is especially important for the two empirical layers most vulnerable to overinterpretation: observed-treatment replay and ranking stability. In a less disciplined paper, replay can be misread as causal treatment evaluation and ranking can be misread as therapeutic superiority. Paper 2 is written specifically to prevent that drift. The closed package contains release-backed forecast summaries, low-confidence reporting, treatment-provenance outputs, observed-treatment replay windows, ranking stability outputs, and synthetic recovery analyses, but it also contains explicit blocked, empty, not-run, and insufficient-evidence states. Those states are not editorial clutter. They are part of the result surface and must remain visible in the manuscript.

Accordingly, Paper 2 is empirical, research-only, observational, and model-conditioned. It does not claim clinical validation for care, causal treatment effects, threshold approval, or default generalization beyond the frozen release context. Its value lies in showing how a deterministic pediatric myopia digital-twin program can be reported under explicit provenance, replay-eligibility, and governance constraints without flattening those constraints out of the paper.

## Problem Statement

The problem addressed in Paper 2 is not whether the digital twin can already be used clinically. The problem is whether the empirical outputs of a closed evaluation package can be translated into a manuscript while preserving the exact conditions under which they remain interpretable. More specifically, the paper asks how to report treatment provenance, replay eligibility, forecast summaries, low-confidence burden, ranking stability, and governance caveats without collapsing them into a single performance claim.

This question matters because the package is observational by construction. The closed release reflects recorded exposure histories, recorded measurements, and recorded exclusions under real-world limitations rather than randomized intervention assignment. For that reason, the empirical task is not simply to summarize outputs, but to keep visible which outputs are supported, which are blocked, which remain confounding-sensitive, and which remain outside manuscript claims entirely.

Axial length remains the primary structural endpoint and spherical equivalent remains a required secondary output in this empirical layer for the same reason they remain so in the scientific canon: refractive change alone is not a structurally sufficient proxy when optical, corneal, and protocol effects remain active. Paper 2 does not revisit that scientific decision. It shows how the frozen package carries that endpoint hierarchy through observational reporting, replay eligibility, and governance-state handling.

## Why Provenance and Exposure History Matter

Treatment provenance matters because longitudinal interpretation depends on exposure history, not merely on treatment labels. In observational pediatric myopia care, the same nominal treatment class can correspond to very different empirical conditions: treatment may have started earlier or later than documented, adherence may be missing or only partially evidenced, switching may be unresolved, and orthokeratology-related residual effects may make apparently clean measurements scientifically uninterpretable. These are not cosmetic differences. They change what replay can mean.

The recent discontinuation and rebound literature makes that requirement empirical rather than stylistic. Cessation effects differ by modality, duration, age, and concentration, which means that stop, switch, and restart cannot be treated as ignorable bookkeeping. In orthokeratology, the argument is even stronger because corneal and refractive effects can persist after discontinuation and early axial signals can include transient components. For soft multifocal lenses, direct cessation studies support a different interpretation again: growth may return to faster age-expected rates without erasing accumulated benefit. A simple treated-versus-untreated flag cannot carry these differences.

For that reason, Paper 2 reconstructs eye-level episodes rather than relying on informal chart labels. Episode semantics include treatment class, dose or design where relevant, start and stop metadata, switching information, adherence evidence, washout status, contamination status, device family, cycloplegia status, provenance-completeness flags, and auditable reason codes. This reconstruction is not a claim that provenance solves confounding. It is a prerequisite for deciding whether replay remains interpretable enough to stay visible. Figure 2 is therefore a methodological figure, not a workflow ornament: it shows how exposure history becomes replay eligibility.

## Rebound and Discontinuation

The rebound and discontinuation literature clarifies why provenance cannot be optional in Paper 2. Atropine provides the clearest example. Recent synthesis indicates a real post-cessation rebound signal in both spherical equivalent and axial length, with stronger early post-stop effects and greater rebound in younger children, shorter treatment durations, and more myopic baseline states. LAMP phase-3 follow-up similarly shows faster progression in washout groups than in continuous-treatment groups. For the present paper, those observations do not justify a new dynamic state. They justify explicit stop and washout semantics in empirical reporting.

Optical modalities require a different reading. Direct cessation studies in soft multifocal contact lenses suggest return toward faster age-expected growth without wholesale loss of accrued benefit, while review-level synthesis across spectacles and soft-contact modalities is less uniform. Orthokeratology is more heterogeneous still, with rebound-like behavior and residual optical effects described in some studies but without a universal cessation rule that can be exported into all cohorts. The conservative conclusion is therefore modality-specific and time-dependent: rebound is clearly established for atropine, weaker or absent in some direct optical studies, and heterogeneous for orthokeratology and other discontinuation contexts.

That distinction matters for replay and ranking because replay windows are anchored to recorded exposure histories. If cessation has different meanings by modality, then replay windows cannot be treated as empirically equivalent merely because they all cross a stop date. Paper 2 uses the literature to justify granular episode semantics and to explain why some windows remain blocked, confounding-sensitive, or interpretation-limited even when a numerical output exists. Figure 3 is meant to preserve that distinction by showing replay windows together with explicit block reasons rather than as a clean sequence of analyzable episodes.

## Washout and Residual Treatment Effects

Washout requires separate treatment from rebound because its reporting problem is narrower and more operational. The orthokeratology literature shows that residual corneal and refractive effects can persist after lens cessation, while early axial changes may include transient or partly nonstructural components. Different studies report different durations and different residual patterns. That is precisely why Paper 2 does not treat washout as a universal constant.

Instead, the manuscript treats washout as study-specific and provenance-specific. Residual corneal flattening after prolonged orthokeratology, persistent refractive and keratometric differences after short-course use, and heterogeneous recovery patterns after cessation all support the same reporting rule: post-ortho-k measurements are provenance-sensitive. They may be excluded, blocked, or stratified depending on the released rules, but they should not be silently normalized into untreated measurements merely because the lens was stopped.

This is also where contamination risk becomes more than a data-cleaning note. In the release-backed empirical package, washout status and contamination status are part of replay eligibility because they determine whether a later measurement can reasonably enter fit-dependent interpretation. Paper 2 keeps those gates visible because otherwise the manuscript would overstate empirical comparability. Table 4 is particularly important here: it keeps orthokeratology washout, contamination, and related exclusions in the main claim boundary rather than burying them in a supplement or methods footnote.

## Measurement Comparability and Instrumentation

Measurement provenance is the second major empirical constraint on interpretability after treatment provenance. Optical biometers show high agreement for axial-length monitoring, but not perfect interchangeability. Recent device-comparison work supports cautious comparability rather than casual interchangeability, and some limits of agreement approach magnitudes that matter at the scale of pediatric myopia-control follow-up. For Paper 2, the implication is straightforward: device family belongs to the analysis design and to the reporting surface.

The same conclusion is even stronger for refractive data. Cycloplegia materially affects spherical equivalent and improves repeatability, while axial length is less sensitive to cycloplegia status and more stable session to session. Cross-device comparability is also less favorable for refractive outputs than for axial length in several recent comparisons. These empirical differences justify the release distinction between same-device, harmonized-device, and `mixed_unharmonized` contexts. They do not require new mathematics in Paper 2; they require more honest reporting of what constitutes a comparable observational stratum.

This is why same-device and harmonized-device evidence remain separated in the paper narrative, and why `mixed_unharmonized` remains outside fit-dependent evaluable claims. The manuscript is stronger when it says explicitly that measurement comparability is high but not identical, and that cycloplegia and device family are part of measurement provenance. Figure 4 and Table 4 both benefit from that clarity because governance states and exclusions are easier to understand when readers can see that measurement heterogeneity is a scientific reason for blocking, not a clerical accident.

## Frozen Cohorts, Episode Construction, and Replay Eligibility

The empirical source of truth for Paper 2 is the frozen release package, not mutable intermediate outputs. The manuscript therefore begins from cohort freezes, lineage manifests, bundle provenance, and release-backed contracts rather than from ad hoc reruns. This matters because the freeze defines the empirical scope of the paper. A statement is manuscript-safe only if it is recoverable from the closed package.

Within those frozen cohorts, eye-level episode construction is the bridge between raw longitudinal records and fit-dependent reporting. The analysis surface is nested. At minimum, the paper should make visible four levels of description: the frozen eye-series base, the reconstructed treatment episodes, the candidate replay windows, and the replay-eligible versus blocked or insufficient subsets. Same-device and harmonized-device contexts remain separated, and `mixed_unharmonized` remains outside fit-dependent evaluable claims. Exact counts at those levels belong in release-backed tables or flow diagrams curated from frozen artifacts; they should not be hand-reconstructed in prose. Paper 2 should therefore state clearly where counts of eyes, episodes, replay-eligible subsets, and blocked or empty strata belong, even when those counts are not retyped into the main text.

Replay windows are then defined deterministically by patient, eye, and horizon, with released horizons fixed at 12, 24, and 36 months. Each window carries the observed treatment strategy, a training cut, an evaluation cut, switching and adherence patterns, the analysis track, device stratum, cycloplegia stratum, orthokeratology stratum, replay-eligibility status, and auditable reason codes. For a given eye and horizon, the released rule uses the latest training cut that still admits the requested evaluation horizon. If no such cut exists, the package records that condition explicitly rather than silently dropping the window.

Replay eligibility is itself a result, not a preprocessing detail. Windows may remain replay-eligible, provenance-blocked, cycloplegia-blocked, orthokeratology-blocked, design-blocked, or otherwise fit-unsupported, depending on the released rules. Those statuses delimit the empirical paper. Figure 3 is necessary because it keeps replay windows and block reasons visible. Figure 4 is necessary because it shows that evaluable, blocked, empty, not-run, and insufficient-evidence states are part of the frozen empirical surface rather than missing editorial polish.

## Ranking Stability as a Model-Conditioned Evidence Layer

Ranking stability is one of the most important and most easily misread outputs in Paper 2. The manuscript therefore has to define it more tightly than before. Ranking stability here is a model-conditioned evidence layer evaluated only in replay-eligible observational windows. It asks whether the ordering of model-conditioned options remains sufficiently consistent across replayed and later-fitted states under the released rules. It does not identify the best treatment, prove therapeutic superiority, or estimate comparative effectiveness.

That restriction is not rhetorical caution alone. It follows directly from the design of replay. Replay windows are conditioned on recorded exposures, recorded measurements, and recorded exclusions under non-randomized care. The model is fit at the training cut, the observed treatment path is replayed forward under the deterministic runtime to the evaluation cut, and the resulting ordering is compared with the ordering from the later fitted state. Even when replay remains interpretable enough to stay visible, the result is still confounding-sensitive and bounded by provenance completeness, fit support, and device-context restrictions. Ranking stability therefore describes consistency of a model-conditioned evidence layer under replay support. It does not describe settled efficacy.

That evidence layer is intentionally narrow. It remains separated across `primary_D` and `sensitivity_only` tracks and across same-device and harmonized-device strata, while `mixed_unharmonized` stays outside fit-dependent evaluable claims. Prior-dominated, weakly identified, or otherwise caveat-heavy windows are not promoted into clean ranking evidence merely because a numerical output exists.

This distinction should remain visible wherever ranking is mentioned. Figure 5 is only justified if it carries caveat channels explicitly, including blocked windows, confounding-sensitive strata, and prior-dominated or otherwise weakly supported signals. If those caveats disappear, the figure becomes misleading. The same is true for the text: ranking stability must be discussed as a bounded layer inside the released evidence stack, not as the paper's central clinical message.

## TRIPOD+AI and PROBAST+AI as Partial Lenses Only

Paper 2 benefits from TRIPOD+AI and PROBAST+AI, but only as partial reporting and appraisal lenses. The point is not to claim full compliance. The point is to use their structure to organize outcome definition, participant and data-source clarity, predictor and observable semantics, missingness and exclusion reporting, analysis transparency, and applicability limits.

In practice, this means Paper 2 uses these lenses to sharpen four manuscript-facing tasks. First, it makes the outcome hierarchy explicit: axial length primary, spherical equivalent secondary, and ranking stability clearly separated from causal efficacy. Second, it strengthens applicability reporting by keeping frozen-cohort scope, device strata, provenance constraints, and blocked states visible. Third, it sharpens limitations by identifying where observational support ends and where engineering evidence or synthetic evidence begin. Fourth, it helps maintain transparent reporting of release provenance, eligibility rules, and non-use.

What these lenses do not do is validate the paper. They do not certify quality, remove confounding, or convert a release-backed package into a clinical prediction study with completed external performance claims. The manuscript should say that directly, because Paper 2 is exactly the sort of paper that can benefit from structured reporting guidance while still being misread if that guidance is turned into a badge.

## Results Under Frozen Cohorts

The closed release package yielded a multi-layer empirical result surface rather than a single verdict. The first layer is governance visibility. Evaluable, blocked, empty, not-run, and insufficient-evidence states remained explicit across the frozen matrix, and thresholds remained blocked or unapproved pending governance. These states are results because they define where interpretation is currently supported and where it is not. Figure 4 and Table 4 are manuscript-facing devices for keeping that surface visible.

The second layer is sample and analysis-surface reporting. Paper 2 should report, from frozen artifacts and without recalculation, the cohort description at the level of eyes, reconstructed episodes, replay-window candidates, replay-eligible subsets, and blocked or insufficient strata. The manuscript does not need to fabricate narrative smoothness where the release intentionally preserved irregular empirical support. Instead, it should make clear that sample description and reporting completeness are themselves structured by provenance, measurement context, and governance state.

The third layer is release-backed forecast and low-confidence reporting. These outputs exist by frozen strata and should be described as such: regime-specific, fixed-horizon, track-specific, and device-specific research summaries under the released package. Their visibility matters because low-confidence burden is part of the empirical result surface, not an optional technical appendix.

The fourth layer is ranking stability. Ranking outputs remain interpretable only where replay eligibility, provenance completeness, and fit support permit them to remain visible. Outside those conditions, the manuscript should keep block reasons and caveats explicit rather than translating missing interpretability into weaker numerical certainty. Figure 5 is justified because it can show ranking stability only together with its caveat structure.

The fifth layer is pilot-informed synthetic recovery. Synthetic recovery remains valuable in the manuscript, but as synthetic evidence under a design envelope, not as latent truth observed in real children. Engineering evidence, observational support, and synthetic evidence therefore remain distinct evidence types in the paper. That separation strengthens the reporting rather than fragmenting it, because each evidence layer supports a different kind of sentence.

## Discussion

Paper 2 now reads less like a cleaned release note and more like a bounded empirical report because the manuscript makes explicit why provenance, discontinuation, washout, and measurement comparability are not peripheral details. They define whether an observational window remains interpretable enough to be replayed and whether a replayed ranking output can remain visible as research evidence. The paper's main contribution is therefore not a new metric or a new claim surface. It is a stronger empirical account of how a deterministic digital-twin evaluation package should be reported when evidence layers, governance states, and exclusions are all real parts of the result.

This stronger framing also clarifies what the release does and does not demonstrate. It demonstrates that the package is deterministic, auditable, and versioned; that governance states remain explicit; that forecast and low-confidence outputs can be reported by frozen strata; that ranking stability exists as a model-conditioned evidence layer in replay-eligible windows; and that synthetic recovery is reportable as synthetic evidence under a pilot-informed design envelope. It does not demonstrate clinical validation for care, causal treatment effects, comparative effectiveness, therapeutic superiority, threshold approval, or default transportability beyond the released context.

The source-pack integration sharpens the interpretation of several method-facing pieces already present in the release. Provenance is not just a schema convenience; it is empirically justified by discontinuation and washout literature. Replay eligibility is not just a pipeline gate; it is a methodological consequence of modality-specific rebound, orthokeratology contamination risk, and measurement provenance. Same-device and harmonized-device splits are not just engineering discipline; they are the reporting expression of device comparability limits. These clarifications make the paper more legible to reviewers without changing the meaning of any closed artifact.

The bridge to future work should therefore stay narrow. Paper 2 can inform validation planning, empirical reporting standards, and release-governance practice for similar programs. It cannot be used to leap to care deployment, causal analysis, or definitive ranking of pediatric myopia interventions. Keeping that non-use explicit is a strength of the paper, not a weakness.

## Applicability and Non-Use

The applicability of Paper 2 is methodological and research-facing. The manuscript may help define how deterministic digital-twin outputs should be packaged and reported under frozen observational conditions, how provenance and measurement context should constrain replay interpretation, and how governance states should remain visible when evidence is incomplete. It may also help future cohort-curation and validation programs by making explicit which observational windows are interpretable enough to remain visible and which should remain blocked.

Its non-use should remain equally explicit. Paper 2 is not a patient-level decision aid, not a source of approved thresholds, not an estimate of causal treatment benefit, and not a definitive comparator of myopia-control strategies. It should not be used to claim that one treatment is best, that replay proves efficacy, that ranking stability is therapeutic superiority, or that the current release is ready for routine care. Those claims require evidence outside the frozen package and therefore remain outside this manuscript.

## Limitations

The first limitation of Paper 2 is observational. Even when replay eligibility is satisfied, observed-treatment replay remains conditioned on documented exposure history within non-randomized care. Confounding-sensitive windows remain confounding-sensitive, and replay consistency does not identify causal treatment effects.

The second limitation is provenance incompleteness. Missing adherence evidence, unresolved switching information, unknown treatment class, incomplete orthokeratology washout, contamination, or incomplete episode-start metadata can remove windows from fit-dependent interpretation. This conservatism is scientifically appropriate, but it narrows the evaluable surface relative to the raw cohort surface.

The third limitation is measurement and stratum dependence. Same-device and harmonized-device analyses do not mean the same thing, `mixed_unharmonized` remains outside fit-dependent evaluable claims, and cycloplegia status matters materially for refractive interpretation. Results should therefore not be summarized as though they arose from a single homogeneous analysis context.

The fourth limitation is evidentiary. Forecast summaries and low-confidence outputs are frozen research summaries, not approved operating thresholds. Ranking stability is a model-conditioned observational layer, not therapeutic superiority. Synthetic recovery is valuable for a pilot-informed design envelope, but it is not recovery of real-patient latent truth. External transportability, fairness across protected attributes, and prospective clinical utility remain outside the support of the current release.

Finally, Paper 2 should not depend on supplementary material to carry its boundaries. Under the current journal constraints, non-causal scope, governance caveats, blocked states, and exclusions must remain visible in the main manuscript surface. Table 4 is essential for that reason: it keeps exclusions and interpretation limits in the center of the paper rather than at the edge of it.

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

## Current preview limitations

### Metadata still pending

- Final BMJ article-type label, author list, affiliations, corresponding-author details, funding, and conflict-of-interest statements remain pending human confirmation.
- Institutionally accurate ethics, waiver, consent, and governance wording remain pending human confirmation and are intentionally not invented in this preview.
- Repository or archive details, release identifier, final data/code access pathway, AI-use confirmation, prior-posting status, and acknowledgements remain unresolved and are intentionally not invented in this preview.

### Visual assets not staged in this preview

- `Figure 2` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Treatment-provenance episode construction from frozen cohort inputs, including treatment class, adherence evidence, switching metadata, washout status, contamination status, and provenance-completeness flags. The figure should show that provenance determines replay eligibility and interpretability.
- `Figure 3` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Deterministic replay-window construction by patient, eye, and horizon, together with replay-eligibility states and representative block reasons. Blocked and unevaluable windows should remain visible as part of the reported result surface.
- `Figure 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Summary of evaluable, blocked, empty, not-run, and insufficient-evidence states across the frozen Paper 2 matrix. Any visualization should preserve the original governance-state categories rather than compress them into binary success language.
- `Figure 5` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Ranking stability outputs across supported strata, shown together with explicit block reasons and caveat channels such as confounding sensitivity and prior-dominated signal. The figure should communicate bounded interpretability under replay-eligible windows.
- `Table 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Explicit summary of the main exclusions and interpretation limits of the release-backed paper, including blocked thresholds, non-causal replay, `mixed_unharmonized` exclusions, and the absence of clinical-readiness or external-transportability claims.

### Preview caveats

- This preview omits the full cover letter and full submission declarations to preserve reading flow.
- No authoritative staging path or final staged visual assets are visible in the current repo state; visuals therefore appear only as pending-asset notes in the final section.
- The current BMJ main-text `5-item` lock still requires human confirmation. This preview follows the recommended set in the current assembly plan and preserves the empirical, research-only, non-causal boundary of Paper 2.
