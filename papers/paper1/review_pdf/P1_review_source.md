# A Deterministic State-Space Digital Twin for Pediatric Axial Myopia Progression and Model-Conditioned Counterfactuals

Operational journal target: `Vision Research`

Document status: `INTERNAL DRAFT`

Distribution status: `NOT FOR EXTERNAL SUBMISSION`

Local preview build date: `2026-03-25 04:50:58 CET`

## Abstract

Pediatric myopia now affects a large and growing fraction of children and adolescents worldwide, with marked heterogeneity by region, urbanicity, sex, and school age, and earlier onset increases the cumulative risk of later high myopia and its associated structural burden. These conditions motivate a research-facing framework that can represent longitudinal axial growth, refractive readouts, treatment exposure, and measurement context without overstating validation or causality. This paper presents a foundational scientific specification of a deterministic digital twin for pediatric axial myopia progression. The manuscript justifies axial length as the primary structural endpoint, retains spherical equivalent as a required secondary clinical output, and formalizes a canonical eye-level monthly state-space model with `x_t = [L_t, C_t, N_t]^T`, where `mu_t` enters as a slow parametric drive rather than a free latent state. The framework separates internal state from clinical observation, treats treatment exposure as an effective control input, preserves a direct optical/corneal pathway for orthokeratology, and fixes the population layer as a frozen operating point rather than an external clinical norm. It also defines an inferential boundary across data regimes A through D and states explicitly that counterfactual outputs are model-conditioned rather than causal. The contribution of Paper 1 is therefore not a validation study or therapeutic ranking, but a conservative and auditable specification intended to support later synthetic, inferential, and observational work in pediatric myopia management.

## Introduction

Pediatric myopia management is motivated by a problem that is simultaneously epidemiologic, structural, and longitudinal. Recent pediatric meta-analytic evidence indicates that myopia prevalence in children and adolescents rose from 24.32% in 1990 to 35.81% in 2023 and is projected to reach 39.80% by 2050. That burden is not flat across populations: prevalence varies materially by region, urbanicity, sex, and school stage. For a foundational paper, this matters for two reasons. First, it justifies treating pediatric myopia as a major vision-science problem rather than a narrow refractive inconvenience. Second, it makes clear that any scientifically serious framework for management must preserve heterogeneity rather than compressing the field into a single average child.

The burden is prospective as well as current. Earlier onset enlarges the cumulative period over which axial elongation may accumulate, thereby increasing the probability of entering later high-myopia states and the associated lifetime burden of structural complications. Yet that burden must be framed carefully. High myopia is a high-risk refractive and axial state; it is not synonymous with pathologic myopia, which refers to characteristic structural complications of the posterior segment and may occur even outside a simple high-myopia threshold. A foundational paper should keep that distinction explicit because management of typical pediatric axial myopia is not equivalent to diagnosis or treatment of pathologic myopia.

These clinical realities converge most strongly during school-age years, roughly the 6- to 16-year interval in which onset, progression, and treatment decisions commonly become salient. The present operating domain remains frozen to 6.0 to 15.0 years in the repository canon, but the broader clinical relevance of this interval is that earlier childhood onset usually implies longer cumulative exposure to excessive axial growth. Established risk factors such as lower outdoor time, educational exposure, parental myopia, and urban context reinforce that progression is heterogeneous across children. At the same time, this heterogeneity does not close prediction in advance. It motivates a mechanistic and auditable representation of longitudinal variation rather than a claim that a few baseline covariates already determine an individual trajectory.

The observational problem is equally important. In routine care, clinicians interpret sparse serial visits under heterogeneous measurement conditions, while axial growth, refractive readouts, treatment exposure, and protocol quality do not map onto one another one-to-one. Axial length is structurally central, but refraction remains clinically important. The two are not linearly interchangeable across age and refractive state, and they are especially not interchangeable under orthokeratology, where a direct optical and corneal pathway can alter refractive readings without automatically implying structural slowing. A paper that ignores those distinctions would be easier to write, but scientifically weaker.

Paper 1 is therefore written as a foundational, theoretical, and scientific-specification manuscript. Its purpose is not to report clinical validation, therapeutic ranking, causal treatment effects, or deployment readiness. Its purpose is to define the clinical problem formally, integrate the relevant empirical framing from current pediatric myopia literature, specify a canonical deterministic eye-level state-space model, and delimit what may and may not be inferred from different observational regimes. Figure 1 is intended to make that bounded clinical framing explicit before the formal model is introduced.

## Clinical Problem and Intended Use

The problem formalized in this manuscript is the following. For a child with progressive axial myopia, the clinician would like to reason not only about the current refractive state, but about the likely structural trajectory over the next 12 to 36 months, the extent to which that trajectory might deviate under plausible control strategies, and whether later observations are consistent, within a transparent mechanistic framework, with maintaining, escalating, or changing treatment. This is a longitudinal interpretation problem under sparse and heterogeneous observation, not a single-visit classification problem.

The intended use of Paper 1 is correspondingly narrow. This manuscript defines a research-facing framework for mechanistic simulation, constrained inference design, and later model-conditioned counterfactual analysis. It does not support claims of clinical readiness, completed external validation, causal treatment effects, or definitive therapeutic ranking. It also does not attempt to resolve all forms of pediatric myopia. The scope is typical pediatric axial myopia within the frozen operating domain of the repository, not syndromic myopia, not pathologic-myopia management, and not adult refractive care.

## Epidemiology, Burden, and Windows of Intervention

The epidemiologic case for a foundational myopia-management paper is now stronger than a few years ago. Pediatric prevalence is high, rising, and heterogeneous, and the resulting burden is not exhausted by a change in spectacle prescription. IMI burden framing and recent pediatric prevalence synthesis both support the view that childhood myopia management should be understood against a background of increasing cumulative exposure to excessive axial growth, increasing future high-myopia burden, and nontrivial downstream effects on vision-related quality of life and healthcare costs.

This burden is especially relevant to a mechanistic specification because intervention opportunities are time-dependent. The clinically important issue is not that there exists a rigid treatment age threshold, but that the earlier phases of onset and early progression offer a larger opportunity to alter lifetime structural trajectory than later phases do. In that sense, the school-age window is relevant because it is where onset, rapid progression, and first-line management decisions most often intersect. The present manuscript therefore uses age as part of the biological and observational context of the model, while avoiding any suggestion that all children should be treated according to a single universal age rule.

Established risk factors reinforce the need for that caution. Outdoor time has the most consistent support as a modifiable factor for myopia onset; education-related exposure is also strongly implicated; parental history remains relevant; and urban context is associated with higher prevalence in pediatric epidemiology. Near work carries a more heterogeneous and less clean signal than broad educational exposure, and screen-time evidence remains weaker and less consistent. The manuscript uses these factors to justify heterogeneity in pediatric trajectories and to motivate individualized state and parameter representations, not to promise a closed predictive score from baseline covariates alone.

## High Myopia as a Risk State, Not Pathologic Myopia

Paper 1 must distinguish clearly between high myopia and pathologic myopia. High myopia is a refractive and structural risk state, commonly anchored at spherical equivalent less than or equal to -6.00 D in consensus terminology. Pathologic myopia, by contrast, refers to characteristic structural complications of the fundus and posterior segment. The two are related but not synonymous, and the relation is not one of automatic equivalence.

This distinction matters scientifically and rhetorically. It allows Paper 1 to discuss why early axial control matters without oversimplifying the disease surface. Earlier onset and faster progression increase the probability of reaching later high-myopia states, and those states are associated with greater future risk of vision-threatening structural complications. But the manuscript should not collapse that prospective risk into a claim that high myopia is already identical to pathologic disease, nor should it imply that pathologic myopia requires crossing a single refractive threshold. The model is designed for pediatric axial progression, not for direct diagnosis of pathologic-myopia lesions. That boundary should remain visible in the text and later in the planned terminology box associated with Table 3.

## Axial Length as the Primary Structural Endpoint

The central scientific specification of Paper 1 is that axial length is the primary structural endpoint and spherical equivalent is a required secondary clinical output. This is a design choice for the model, but it is not an arbitrary one. Contemporary myopia-trial and instrumentation literature supports treating axial length as a primary endpoint for structural monitoring, and recent instrumentation guidance emphasizes the increasing precision, repeatability, and clinical relevance of optical biometry for pediatric progression tracking. CLEERE-era framing similarly supports the view that axial length has become a primary structural readout for myopia control in both research and clinical settings.

That choice does not diminish the clinical importance of spherical equivalent. Refraction remains indispensable for clinical communication, case interpretation, and many treatment workflows. However, AL and SER are not structurally interchangeable. The relation between axial elongation and refractive change varies with age and refractive state, and even outside treatment-specific contexts, axial length alone does not exhaust ocular optics. Under orthokeratology the separation becomes even more important because direct corneal and optical changes can produce refractive shifts that do not map linearly onto structural slowing.

For that reason, Paper 1 deliberately separates structural state from refractive readout. Axial length anchors the structural trajectory, while spherical equivalent is preserved as a clinically meaningful but provenance-sensitive observation. Figure 3 and Table 1 are justified precisely by this distinction: they show that the manuscript is not simply privileging one measurement over another, but formalizing why state and observation must not be collapsed into a single refractive variable.

## Normative Axial-Length Framing

Axial-length percentiles and age-dependent normative curves are useful for framing, but they must be used carefully. Recent literature shows that AL percentiles vary by age, sex, and population, and that percentile shifts can be clinically informative in childhood. CLEERE-based percentile analyses and earlier European curves both support the view that normative framing can contextualize whether a child is tracking near an expected growth manifold or diverging from it. They do not support a universal percentile law that can be exported unchanged across populations.

This has a direct implication for the repository canon. The project uses a frozen operating manifold through `L_em(a)`, `g_em(a)`, `SE_em(a)`, and `n_ref(a,K)`, but that operating point is not a percentile atlas and should not be read as an external clinical norm. Instead, normative AL literature justifies two manuscript-level positions. First, a structurally anchored model should be age-aware and population-aware. Second, any operating manifold used for reproducible simulation or constrained inference must be described as a context-setting reference, not as a universal clinical cutoff system. Table 2 is meant to make that reading rule explicit.

## Intervention Landscape and Heterogeneity of Response

The intervention landscape that motivates the control space `u_t` is now broad enough to support a richer scientific framing than a generic treated-versus-untreated distinction. Contemporary reviews and pivotal trials support trial-level evidence for several pediatric modalities, including atropine, orthokeratology, soft multifocal or dual-focus contact lenses, and specific spectacle-lens designs such as DIMS and HAL. That evidence is sufficient to justify an explicit multi-modal control space in a foundational model. It is not sufficient to declare a universal individual-level hierarchy.

Atropine illustrates why the paper must stay disciplined. Higher-dose and lower-dose evidence should not be conflated. Low-dose atropine signals are concentration-dependent and population-dependent, with meaningful differences across LAMP, CHAMP, the negative United States 0.01% trial, and later European evidence such as MOSAIC. In Paper 1, that heterogeneity is useful because it argues against hard-coding absolute therapeutic truth into the population layer. It does not authorize a ranking claim.

Orthokeratology, soft multifocal lenses, and myopia-control spectacles similarly support an explicit control ontology without closing comparative efficacy. Orthokeratology has trial and reanalysis support for slowing axial elongation, especially in younger children, but it also requires direct optical and corneal semantics. MiSight and related soft multifocal designs support pediatric control claims, and DIMS and HAL provide strong spectacle-lens evidence, but the manuscript should present these modalities as part of the admissible control space rather than as a settled clinical ladder.

Combination therapy needs the same caution. Current randomized evidence is strongest for orthokeratology plus 0.01% atropine and is much thinner for other combinations. That is enough to justify preserving treatment provenance and avoiding collapse of multimodal exposure into a single treated category. It is not enough to imply that combination therapy is universally superior or already fixed as standard for all children.

Repeated low-level red-light therapy should appear only as an emergent and still bounded modality. The literature base remains geographically concentrated and raises unresolved questions about long-term safety, discontinuation, and generalizability. In Paper 1, RLRL is therefore relevant only as a signal that the control space in pediatric myopia is still evolving. It should not be used to inflate the maturity or certainty of the framework.

This intervention literature also supports a narrower claim about heterogeneity of response. Age, baseline structural state, and population context appear to matter for how treatment effects are expressed, and some modalities show stronger benefit in particular pediatric subgroups. Paper 1 uses that heterogeneity as rational support for child-level parameters such as `mu_0`, `q_eff`, and `xi`. It does not claim that the present model has already validated a clinically deployable stratifier for treatment selection.

## Measurement and Instrumentation

If the model separates state from observation, the manuscript must explain why. Optical biometry now allows high repeatability for pediatric axial-length tracking, but agreement across devices is good rather than perfect. Inter-device studies show that AL measurements are often comparable within clinically useful ranges, yet not identical, and some limits of agreement approach values that matter at the scale of myopia-control follow-up. The safe conclusion is not that all biometers are interchangeable without consequence, but that device family belongs to measurement provenance and should be preserved whenever possible.

The same is true, even more strongly, for refraction. Cycloplegia materially affects spherical equivalent and improves repeatability, whereas axial length changes much less under cycloplegia and is more robust session to session. Orthokeratology adds another layer because post-treatment measurements may retain residual corneal or refractive effects for study-specific washout intervals, and early axial shortening signals can be transient or partly nonstructural. For a foundational paper, these facts justify a clear observational semantics: `AL`, `SER under cycloplegia`, `SER without cycloplegia`, and `SER under or after orthokeratology` do not carry the same interpretive status.

This is why the manuscript formalizes observation as a protocol-sensitive surface rather than as a transparent readout of latent structure. The state is internal; the clinic sees a measurement shaped by instrument, protocol, and treatment context. Figure 3 is meant to display that separation, and Table 1 should make clear that the distinction is not optional bookkeeping but part of the scientific meaning of the framework.

## Positioning Against Calculators and Prior Models

Paper 1 also needs to position itself against existing pediatric myopia calculators and risk tools without constructing a strawman. Existing tools such as the BHVI calculators, PreMO, and CLEERE-based risk or onset models address clinically useful questions. They estimate average progression, onset risk, or expected trajectories from limited input sets and can support communication, triage, or contextual counseling. The manuscript should acknowledge that value.

The distinction claimed here is narrower and more architectural. A deterministic, provenance-aware digital twin differs from these tools in representational scope: it encodes a state trajectory, separates structural and refractive pathways, preserves treatment exposure as control input, and keeps observational semantics explicit. That does not mean it has already demonstrated superior predictive performance. In fact, the source pack supports the opposite editorial discipline: BHVI and PreMO both show context dependence, and their limitations are a warning against careless transportability claims, not a license to declare victory over prior models.

Accordingly, Paper 1 should present the proposed framework as different in scope and representation, not as a benchmark winner. It is a scientific specification for longitudinal structure and provenance, not a claim that existing calculators should be replaced. This positioning helps the paper fit *Vision Research* as a theoretical and computational analysis rather than as a routine methods or prediction-performance submission.

## Why a Deterministic Digital Twin

The deterministic digital-twin framing is a design decision chosen for interpretability, reproducibility, and auditability. In the present project, those properties matter more than flexible function approximation because the immediate scientific task is not to maximize empirical performance on a large observational dataset. It is to define a transparent object that can later support synthetic identifiability work, constrained fitting, and model-conditioned scenario analysis without hiding assumptions in a black box.

Determinism is also what makes the claim boundary intelligible. The forward rollout can be inspected, the role of each state and parameter can be stated explicitly, and uncertainty can be attached to parameter boxes, identifiability diagnostics, and scenario restrictions rather than absorbed into unrestricted process noise. That does not imply that pediatric ocular growth is truly noise-free. It means only that the scientific core adopted in Paper 1 is deterministic and discrete-time, and that later uncertainty layers, if added, must remain subordinate to that core rather than silently redefining it.

## Canonical State-Space Specification

The canonical model is eye-level, discrete in time, and defined on a monthly internal grid. Axial length is the primary structural endpoint and spherical equivalent is a required secondary clinical output. This asymmetry is fundamental. Axial elongation is the main structural quantity of interest, whereas refractive change is preserved as clinically necessary but not structurally equivalent in every context.

The canonical state is

\[
x_t =
\begin{bmatrix}
L_t \\
C_t \\
N_t
\end{bmatrix},
\]

where `L_t` is axial length in millimeters, `C_t` is an effective fast inhibitory signal acting on growth in millimeters per month, and `N_t` is a non-axial refractive component in diopters. The choice of three states is closed in v1 and should not be presented as an unresolved question. The legacy bootstrap formulation with four states remains outside the claim surface of Paper 1.

Excess structural drive is represented by a slow parametric term rather than by an additional free state:

\[
\mu_t = \mu_0 \exp\big(-\lambda_\mu(a_t-a_0)\big).
\]

This is a design choice for tractable low-dimensional closure under sparse follow-up, not a directly observed physiological variable. The monthly discrete dynamics then take the canonical form

\[
L_{t+1} = L_t + \Delta\big(g_{em}(a_t)+\mu_t-C_t\big),
\]

\[
C_{t+1} = \rho_C C_t + (1-\rho_C)\Big(q_{\mathrm{eff}}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t\Big),
\]

\[
N_{t+1} = \rho_N N_t + (1-\rho_N)n_{ref}(a_t,K_t) + \kappa_N\,\beta_N^\top u_t.
\]

These equations define the minimum publicable dynamics of the project. They also imply a hard structural monotonicity condition for interpretable fitting,

\[
g_{em}(a_t)+\mu_t-C_t \ge 0,
\]

which prevents the model from absorbing noise by forcing biologically implausible axial shortening into the structural rollout. Figure 2 and Table 1 exist to make this canonical backbone legible at manuscript scale.

## Observation and Control Semantics

Paper 1 distinguishes between internal state, ideal clinical output, and realized observation. The ideal output is

\[
h(x_t,w_t)=
\begin{bmatrix}
L_t \\
-\gamma_L L_t + N_t
\end{bmatrix},
\]

where `w_t` collects exogenous metadata such as age, keratometry, device family, and measurement context. Actual visit-level observations are defined by a selection operator acting on that ideal output, together with visit-specific error and protocol effects. This distinction is necessary because clinical visits do not always measure the same observables and because the information content of axial and refractive measurements is not interchangeable.

Controls are represented as effective exposures

\[
u_t =
\begin{bmatrix}
u_t^{AT} \\
u_t^{SP} \\
u_t^{SCL} \\
u_t^{OK} \\
u_t^{ENV}
\end{bmatrix}
\in [0,1]^5,
\]

already weighted by adherence. Treatment exposure is therefore not a causal guarantee but an operational input into structural and refractive pathways. That distinction is especially important for orthokeratology, where refractive change includes an explicit direct optical and corneal component and cannot be assumed to stand in for structural slowing.

Baseline closure follows the same philosophy. The state `C_0` is not estimated freely in v1 but is derived canonically from baseline structural deviation and treatment exposure. This preserves a low-dimensional specification that is compatible with the observational regimes the project actually declares.

## Population Layer as Frozen Operating Point

The population layer used in v1 is a frozen operating point. It fixes reference curves, discrete persistences, scaling terms, and treatment signatures needed for reproducible simulation and constrained inference. Its role is operational rather than normative. It provides a stable manifold against which child-level quantities can be interpreted, initialized, and constrained; it does not define an external clinical norm, a percentile atlas, or a final population truth about therapeutic response.

This reading rule is crucial. The reference families `L_em(a)`, `g_em(a)`, `SE_em(a)`, and `n_ref(a,K)` establish an emmetropic operating manifold over the intended pediatric domain. They are chosen to support consistency, monotonicity, and auditability. Likewise, frozen quantities such as `gamma_L`, `rho_C`, `rho_N`, `lambda_mu`, and `kappa_N` belong to the operating point and should not be described as externally validated universal constants.

The treatment signatures illustrate the same principle. `beta_C` remains a relative and adimensional structural signature. Its purpose is to encode the relative shape of treatment influence within the operating point, not to carry absolute clinical efficacy. The magnitude of structural response resides instead in the child-level parameter `xi`. Conversely, `beta_N` is reserved for the direct optical and corneal pathway and, in v1, is activated only for orthokeratology. Preserving that direct channel prevents the manuscript from equating refractive improvement under orthokeratology with structural slowing by default. Table 2 is designed to make these reading rules impossible to miss.

## Inference Boundary by Regimes A/B/C/D

Paper 1 defines an inferential boundary stratified by four observational regimes. This is not presented as a validation hierarchy. Its purpose is to prevent unsupported structural interpretation when the available data do not justify it.

Under Regime A, only cycloplegic spherical equivalent is available. In that setting, the model may support a degraded refractive offset and a downgraded forecast, but it does not support strong structural claims about individual axial length, `q_eff`, `mu_0`, or treatment-response magnitude. Regime B adds keratometry, which improves refractive disambiguation but does not confer the same structural support as direct axial measurement. Regime C combines spherical equivalent and axial length, allowing initialization of `L_0` and `N_0`, estimation of net growth drive, and estimation of `q_eff` when the visit schedule is informative enough. Regime D adds treatment history and informative exposure variation, making it possible in principle to estimate the child-level response magnitude `xi`.

The point of A through D is interpretive discipline. They define what the model may say under different data conditions and what it must not claim. Figure 4 is needed because this boundary is central to the manuscript: it is the mechanism by which a foundational paper avoids turning sparse data into inflated structural certainty.

## Counterfactual Semantics as Model-Conditioned

Counterfactuals in this framework are explicitly model-conditioned. They are obtained by altering the control trajectory `u_t` while holding the child-level parameterization fixed, unless an explicit scenario also changes adherence or another conditioning element. This semantics is narrower than causal inference and should remain narrower in the language of the manuscript.

Accordingly, a counterfactual trajectory here is an auditable simulation under the equations, constraints, and frozen operating point of the model. It is not an identified treatment effect, not a substitute for randomized or causal evidence, and not a clinical recommendation engine. This restriction should remain visible in the main text because later observational work will be misread if Paper 1 normalizes stronger language than the framework can defend.

## Claims Permitted / Claims Not Permitted

The manuscript keeps four truth statuses explicit and separates them for Table 3.

### Established evidence

- Pediatric myopia burden is large, increasing, and heterogeneous across demographic and geographic subgroups.
- Earlier onset increases cumulative risk of later high-myopia burden.
- High myopia is a high-risk state and is not synonymous with pathologic myopia.
- Axial length is the primary structural endpoint of the project, and spherical equivalent is a required secondary clinical output.
- Structural and refractive signals are not linearly interchangeable, especially under orthokeratology and under heterogeneous cycloplegia or device conditions.
- Multiple pediatric treatment classes have established trial-level support, but the literature does not justify a universal individual-level hierarchy.
- Measurement protocol, cycloplegia, device family, and orthokeratology provenance materially affect how clinical observations should be read.

### Working hypothesis

- A low-dimensional mechanistic formulation may support interpretable individualized simulation under sparse longitudinal data.
- Child-level parameters can summarize a meaningful part of pediatric heterogeneity without collapsing the framework into black-box prediction.
- Richer longitudinal state and provenance semantics may be more informative than average-risk calculators for the scientific tasks targeted by this project.

### Design decision

- The core model is deterministic, discrete, monthly, and eye-level.
- The canonical state is `x_t = [L_t, C_t, N_t]^T`.
- `mu_t` enters as a slow parametric drive rather than as an additional free latent state.
- The population layer is frozen as an operating point rather than an external clinical norm.
- `beta_C` is a relative structural signature, `beta_N` preserves the direct optical and corneal pathway required for orthokeratology, and counterfactuals remain model-conditioned.
- A/B/C/D defines an inference boundary rather than a validation hierarchy.

### Speculation and claims not permitted

- The manuscript does not establish clinical validation.
- The manuscript does not establish clinical readiness or decision-support status.
- The manuscript does not establish causal treatment effects.
- The manuscript does not establish therapeutic superiority or absolute efficacy by modality.
- The manuscript does not establish the frozen operating point as a universal clinical norm.
- The manuscript does not establish RLRL as a mature or long-term-safe core modality for this framework.

## Discussion

Paper 1 contributes a stronger scientific specification than a purely formal model note because it integrates current pediatric burden, endpoint, intervention, and measurement literature into the logic of the model boundary. The resulting manuscript is still foundational, but it is no longer a context-free specification. It explains why pediatric myopia should be modeled as a longitudinal structural problem, why axial length occupies the central structural role, why observation must remain protocol-sensitive, and why the state must preserve separation between structural growth, fast inhibitory feedback, and non-axial refractive contribution.

The main contribution is therefore architectural and scientific rather than empirical. The paper freezes a canonical three-state formulation, a deterministic monthly rollout, a provenance-aware observation layer, a non-normative operating point, and a regime-based inferential ceiling. These choices do not prove the framework clinically correct. They make it auditable, falsifiable, and compatible with later synthetic, inferential, and observational work.

The source-pack integration also sharpens what Paper 1 does not claim. Updated intervention evidence is used to justify the breadth of the control space, not to settle comparative efficacy. Normative axial-length literature is used to justify age-aware structural framing, not to convert the operating point into a universal clinical percentile system. Existing calculators are treated as legitimate prior tools with narrower representational aims, not as foils to be dismissed. TRIPOD+AI and PROBAST+AI remain partial reporting and appraisal lenses only, not badges of compliance. This is the posture that keeps the paper within its intended fit for *Vision Research*.

What the manuscript offers, then, is a disciplined starting point. It offers a way to speak about pediatric axial myopia progression with explicit state semantics, explicit observation semantics, explicit treatment semantics, and explicit inferential limits. What it does not offer is a shortcut past validation, causal inference, or careful empirical adjudication. Those tasks remain essential, but they belong to later layers of the research program rather than to the present paper.

## Limitations and Falsifiers

The limitations of this paper are structural and should remain visible. First, the usefulness of a parsimonious mechanistic digital twin under sparse longitudinal data remains a working hypothesis rather than a completed clinical finding. Second, the manuscript does not resolve transportability across sites, devices, or populations. Third, the frozen population layer, while useful for auditability and identifiability work, will require future recalibration against appropriately curated real cohorts before stronger external claims could be contemplated. Fourth, the interpretability of refractive signals remains contingent on protocol quality, including cycloplegia, orthokeratology washout, and device provenance.

The manuscript also retains explicit falsifiers. Recurrent estimates of nonpositive effective feedback, systematic need for axial shortening to fit real cohorts, absence of structural signal in axial length despite informative treatment changes, or excessive reliance on the non-axial refractive component outside expected optical contexts would all count against the adequacy of the present formulation. These are not implementation bugs to be hidden; they are part of the scientific boundary of the framework and justify Table 4.

## References

Reference formatting in the final submitted manuscript should be adapted to journal style. The list below is a drafting spine for Paper 1 and should be treated as journal-style incomplete until the final human reference pass.

1. Liang et al. 2025. Global prevalence, trend and projection of myopia in children and adolescents from 1990 to 2050. PMID 39317432.
2. IMI Defining and Classifying Myopia. PMID 30817826.
3. IMI Pathologic Myopia. PMID 33909033.
4. IMI Impact of Myopia. PMID 33909036.
5. IMI Clinical Myopia Control Trials and Instrumentation Report. PMID 30817830.
6. IMI Instrumentation for Myopia Management. PMID 40600762.
7. Mutti et al. 2025 CLEERE axial-length percentile work. PMID 41129327.
8. Tideman et al. 2018 axial-length curves. PMID 29265742.
9. Liu et al. 2022 on axial length and spherical equivalent association. PMID 35766199.
10. Guo et al. 2017 on axial length and ocular optics. PMID 28711218.
11. Peñaranda et al. 2024 on cycloplegia and axial versus refractive repeatability. PMID 39090603.
12. Cochrane 2025 living systematic review and network meta-analysis for myopia control. PMID 39945354.
13. IMI Interventions for Controlling Myopia Onset and Progression 2025. PMID 40960225.
14. IMI Risk Factors for Myopia. PMID 33909035.
15. IMI Prevention of Myopia and Its Progression. PMID 33909032.
16. Mutti et al. 2024 CLEERE onset model. PMID 38684060.
17. Jones-Jordan et al. 2021 on childhood progression heterogeneity. PMID 34463720.
18. BHVI Myopia Calculator resource page.
19. Hong Kong validation of BHVI estimates. PMID 34596263.
20. PreMO cross-population validation. PMID 39555749.
21. TRIPOD statement.
22. TRIPOD+AI statement. BMJ 2024;385:e078378.
23. PROBAST, and PROBAST+AI as partial framing tools only.

## Current preview limitations

### Metadata still pending

- Author list, affiliations, and corresponding-author details remain pending human confirmation and are intentionally omitted from this preview.
- Funding, conflict-of-interest, acknowledgements, prior-posting status, and final AI-use yes/no confirmation remain pending human confirmation.
- Repository URL, release tag, and final data/code access posture remain unresolved and are intentionally not invented in this preview.

### Visual assets not staged in this preview

- `Fig 1` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Conceptual framing of the clinical problem addressed by Paper 1. The manuscript is concerned with longitudinal structural and refractive interpretation in pediatric axial myopia under sparse follow-up, not with clinical validation or treatment recommendation.
- `Fig 2` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Canonical deterministic state-space backbone of the model. The eye-level monthly state is defined as x_t = [L_t, C_t, N_t]^T, with axial length as the primary structural endpoint, spherical equivalent as a required secondary output, and mu_t as a slow parametric excess-growth drive.
- `Fig 3` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Observation and control semantics of the model. Clinical observations are separated from internal state, treatment exposure enters through effective controls, and orthokeratology retains a direct optical/corneal pathway so that refractive change is not automatically interpreted as structural slowing.
- `Fig 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Inference boundary and counterfactual boundary. Regimes A through D define what may be inferred under different observational conditions, while counterfactual outputs remain explicitly model-conditioned rather than causal.
- `Table 1` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Canonical state, observations, controls, and key parameter roles used in Paper 1.
- `Table 2` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Frozen population layer and reading rules. The v1 population layer is used as a versioned operating point for reproducible simulation and constrained inference and should not be interpreted as an external clinical norm.
- `Table 3` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Claims boundary for Paper 1, organized by established evidence, working hypothesis, design decision, and speculation.
- `Table 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Limitations and falsifiers of the Paper 1 framework. These items delimit the scope of the manuscript and state which future empirical findings would count against the adequacy of the present formulation.

### Preview caveats

- This preview omits the full cover letter and full submission declarations to preserve reading flow.
- No authoritative staging path or final staged visual assets are visible in the current repo state; visuals therefore appear only as pending-asset notes in the final section.
- The PDF is for internal reading only. It is not a submission-ready package and does not change the foundational, theoretical, non-validation boundary of Paper 1.
