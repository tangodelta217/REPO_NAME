# P1 Master Manuscript

## Title

A Deterministic State-Space Digital Twin for Pediatric Axial Myopia: Provenance-Aware Observation, Set-Valued Inference, and Falsifiable Scenario Analysis

## Abstract

Pediatric myopia progression is a longitudinal structural problem in which axial growth, refractive readouts, treatment exposure, and measurement provenance are not interchangeable. We formulate pediatric axial myopia as a deterministic monthly state-space system with canonical eye-level state `x_t = [L_t, C_t, N_t]^T`, axial length `L_t` in millimeters as the primary structural endpoint, spherical equivalent as a required secondary output, and orthokeratology represented with a direct optical/corneal channel separate from structural slowing. Effective controls `u_t` encode adherence-weighted treatment and environmental exposure, while a provenance-aware observation layer keeps device context, cycloplegia, and post-orthokeratology refractive contamination explicit. The framework defines admissible states, invariants, regime-dependent observability and identifiability assumptions, and set-valued inference when sparse longitudinal data do not support a unique child-level parameterization. Scenario analysis is model-conditioned rather than causal and may abstain when provenance, observability, or identifiability are insufficient. Multimodal inputs are restricted to initialization or observational restriction and do not replace the three-state dynamics. The contribution is a mathematically explicit and empirically challengeable formulation for longitudinal pediatric myopia analysis, rather than a validation report, a therapeutic ranking engine, or a clinically ready decision system.

## 1. Introduction

Pediatric myopia is now common enough, early enough, and heterogeneous enough that a mathematically explicit treatment of progression is warranted. Global pediatric prevalence has risen substantially over recent decades, and earlier onset increases cumulative exposure to axial elongation and later entry into high-myopia risk states. That clinical burden is structural, not merely refractive. It also remains longitudinal: clinicians do not face a single measurement problem, but repeated decisions under changing treatment exposure, sparse visits, variable cycloplegia, device changes, and orthokeratology-specific optical contamination.

These features make pediatric myopia a good candidate for mathematical modeling, but only under disciplined claims. The objective of the present paper is not to offer a clinical validation report, a causal model of treatment effect, or a therapeutic ranking. It is to state a falsifiable deterministic state-space theory for pediatric axial myopia progression in which the main quantities, units, admissible states, observational assumptions, identifiability ceilings, and non-claims are all explicit. That change in emphasis matters. A model can be scientifically useful before it is clinically validated if it exposes what must be true for its interpretations to hold and what future data would count against it.

The paper therefore advances a stronger thesis than a general programmatic description. It argues that pediatric axial myopia can be represented as a low-dimensional deterministic dynamical system with provenance-aware observation, hybrid treatment memory, regime-dependent observability, set-valued inference under sparse data, and abstaining scenario analysis when support is inadequate. The result is intended for theoretical and computational vision science: a mathematically explicit object that can be analyzed, falsified, and later confronted with synthetic and pilot data.

The manuscript-facing map is kept explicit. Fig. 1 summarizes the clinical framing, Fig. 2 the canonical three-state backbone, Fig. 3 observation and control semantics, and Fig. 4 the regime-dependent inference boundary. Tables 1-4 keep the state/reading rules, claims boundary, and falsifiers in main text. Formal notation, operator definitions, proof sketches, and failure modes are collected in the Technical Supplement.

## 2. State-Space Formulation, Outputs, Parameters, and Units

The canonical eye-level state is

\[
x_t =
\begin{bmatrix}
L_t \\
C_t \\
N_t
\end{bmatrix},
\]

where `L_t` is axial length in millimeters, `C_t` is an effective fast inhibitory signal acting on structural growth in millimeters per month, and `N_t` is a non-axial refractive component in diopters. Time is discrete on a fixed monthly grid with step `\Delta = 1` month. This closure is a design decision of v1 and is preserved throughout the paper.

Effective controls are written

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

with entries for atropine, spectacle intervention, soft contact lens intervention, orthokeratology, and environmental exposure. Each control is interpreted as adherence-weighted effective exposure rather than as nominal prescription. This matters because the dynamics are driven by realized control input, not by therapeutic intention alone.

The ideal clinical output is

\[
\tilde y_t = h(x_t,w_t)=
\begin{bmatrix}
L_t \\
-\gamma_L L_t + N_t
\end{bmatrix},
\]

where `w_t` collects exogenous metadata such as age `a_t` in years and keratometry `K_t` in diopters. The first output channel is axial length, which remains the primary structural endpoint. The second channel is spherical equivalent, which remains a required secondary clinical output. This asymmetry is not cosmetic: `AL` and `SER` are clinically related but not structurally equivalent, and they are especially not interchangeable under orthokeratology.

Parameters are partitioned as

\[
\theta=(\theta_{pop},\theta_{child},\theta_{eye}),
\]

with frozen population terms

\[
\theta_{pop}=
\{\gamma_L,\rho_C,\rho_N,\lambda_\mu,\kappa_N,L_{em}(\cdot),g_{em}(\cdot),SE_{em}(\cdot),n_{ref}(\cdot,\cdot),\beta_C,\beta_N\},
\]

child-level parameters

\[
\theta_{child}=\{\mu_0,q_{\mathrm{eff}},\xi\},
\]

and eye-level initial conditions

\[
\theta_{eye}=\{L_0,N_0\}.
\]

Units remain fixed: `L_t` in `mm`; `C_t`, `\mu_t`, and `\xi` in `mm/month`; `N_t`, `SE`, and `n_ref` in `D`; `q_eff` in `1/month`; `\gamma_L` in `D/mm`; `\kappa_N` in `D`; `\rho_C` and `\rho_N` dimensionless monthly persistences. The slow excess-growth drive is

\[
\mu_t=\mu_0\exp\big(-\lambda_\mu(a_t-a_0)\big),
\]

with `\lambda_\mu` expressed in `1/year` and evaluated on the monthly grid through age.

The state transition is

\[
L_{t+1} = L_t + \Delta\big(g_{em}(a_t)+\mu_t-C_t\big),
\]

\[
C_{t+1} = \rho_C C_t + (1-\rho_C)\Big(q_{\mathrm{eff}}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t\Big),
\]

\[
N_{t+1} = \rho_N N_t + (1-\rho_N)n_{ref}(a_t,K_t) + \kappa_N\,\beta_N^\top u_t.
\]

No new latent states are introduced. In particular, `\mu_t` remains a slow parametric drive, not a fourth dynamic state.

## 3. Provenance-Aware Observation Operator

Clinical observation is not identified with the ideal output channel. Instead, the visit-level observation is written

\[
y_t = \mathcal{O}_{m_t}\big(\tilde y_t,w_t\big) + \varepsilon_t,
\]

where `m_t` denotes provenance metadata and `\varepsilon_t` is visit-level residual error. A useful explicit form is

\[
\mathcal{O}_{m_t}\big(\tilde y_t,w_t\big)=M_t\tilde y_t+d(m_t,w_t),
\]

with `M_t` a selection operator specifying which channels were measured and `d(m_t,w_t)` a deterministic provenance term capturing known protocol shifts. In v1, provenance includes at least cycloplegia status, device family, software lineage, operator or session order when tracked, and orthokeratology washout or contamination context when relevant.

This operator is scientifically important because it prevents an observational shortcut. A refractive reading with incomplete cycloplegia is not the same object as canonical cycloplegic `SER`. A biometry value obtained under a different device lineage is not silently identical to a same-device continuation. A post-orthokeratology refractive observation can carry direct optical history that is not reducible to structural change. The observation operator is therefore provenance-aware by design, not as an afterthought.

The noise assumptions follow the same logic. The base dynamics carry no free process noise. Residual error enters only at the observation layer and may be heteroscedastic, protocol-sensitive, and non-Gaussian in practice. For that reason, the inferential layer should be built around robust residual terms and admissibility constraints rather than around unrestricted stochastic process terms that would absorb unresolved provenance into hidden dynamics. This is a design decision, but it is also part of what makes the theory falsifiable.

## 4. Hybrid Treatment-Memory Dynamics

The model carries treatment memory in a hybrid way. One component of memory is endogenous and dynamical: `C_t` persists through `\rho_C` and therefore retains a low-order memory of prior structural deviation and prior control input. The second component is exogenous and provenance-bearing: treatment history is encoded through the time path of `u_t`, which may reflect initiation, continuation, switching, discontinuation, adherence change, or temporary interruption. The model does not require those histories to be represented as additional latent states. It requires only that the effective control path be explicit enough to drive the deterministic rollout honestly.

This hybrid treatment-memory interpretation is especially important for orthokeratology. Structural influence enters the `C_t` channel through the relative signature `\beta_C`, scaled by the child-level structural magnitude `\xi`. At the same time, direct optical or corneal influence enters the refractive channel through `\beta_N`, which in v1 is reserved for orthokeratology. Because `\beta_C` remains relative and adimensional while `\xi` carries the magnitude of structural response, refractive improvement under orthokeratology cannot be read as structural slowing by default. That separation is not an embellishment; it is one of the main mathematical reasons for maintaining the three-state closure.

The dynamics are therefore hybrid in a second sense as well. Structural memory is gradual and state-mediated through `C_t`; optical memory can appear directly in the observation-relevant refractive channel through `N_t`. This is sufficient to represent a large class of clinically important non-equivalences without inflating the model into an unconstrained, high-state system. The price is that treatment interpretation must remain model-conditioned and provenance-dependent. That price is scientifically appropriate.

## 5. Admissible State Space and Invariants

The theory is not defined on all of `\mathbb{R}^3`, but on an admissible state-parameter set. At minimum, the model requires

\[
L_t>0,\qquad q_{\mathrm{eff}}>0,\qquad \mu_0\ge 0,\qquad \xi\ge 0,\qquad 0<\rho_C,\rho_N<1.
\]

These conditions are not merely numerical conveniences. They encode the intended biological interpretation of the variables and prevent the fit from relocating physiologic meaning into sign changes that the framework does not support.

The principal rollout invariant is structural monotonicity:

\[
g_{em}(a_t)+\mu_t-C_t \ge 0.
\]

Under this condition, monthly axial change cannot become structurally negative. The model therefore refuses to explain away noisy or provenance-degraded observations by imposing biologically implausible axial shortening on the latent state. This is one of the most important invariants in the paper because it converts a qualitative scientific stance into a precise admissibility condition.

The second invariant is interpretive rather than numeric. The frozen operating point defined by `L_em(a)`, `g_em(a)`, `SE_em(a)`, and `n_ref(a,K)` is an age-indexed reference manifold, not a universal normative standard. It anchors the geometry of admissible trajectories and initializations, but it does not authorize universal clinical cutoffs. In the same way, `\beta_C` is a relative structural signature and `\beta_N` is a direct optical/corneal channel marker; neither is an absolute therapeutic truth.

## 6. Observability and Identifiability by Regimes A/B/C/D

The inferential ceiling of the model is regime-dependent. This is not a software convenience. It is a mathematical consequence of what the observation operator reveals under different measurement configurations.

In regime `A`, only cycloplegic `SER` is available. Under that observation map, the structural state is only weakly constrained because `SER` conflates axial and non-axial contributions. A degraded refractive offset and downgraded forecast may still be produced, but axial length, `q_eff`, `\mu_0`, and child-level treatment response are not individually identifiable in a defensible structural sense.

In regime `B`, keratometry provides additional information about the non-axial refractive component, improving refractive interpretation but not restoring structural observability to the level of direct `AL`. The regime is scientifically useful, yet still structurally inferior to `AL`-enabled configurations.

In regime `C`, the pair `(AL,SER)` makes the state materially more observable. Baseline `L_0` becomes anchored directly, `N_0` becomes inferable through the output relation, and net structural drive can be constrained. Under informative spacing and at least three useful visits, local identification of `q_eff` becomes plausible. Even here, however, treatment-response magnitude `\xi` should not be claimed if effective exposure does not vary in an informative way.

In regime `D`, the addition of treatment history and informative exposure variation makes `\xi` estimable in principle, but only in principle. Identifiability still depends on adherence closure, provenance quality, and sufficient separation between state-driven and treatment-driven effects. The manuscript therefore treats observability and identifiability as regime-specific assumptions, not as universal properties of the model.

## 7. Set-Valued Inference

Once the regime ceiling is accepted, the correct inferential object under sparse data is often a set rather than a point. Let `Y_{0:T}` denote the observed visit sequence together with provenance. The feasible set is

\[
\mathcal{F}(Y_{0:T})=
\Big\{(x_0,\theta_{child}) \;:\; \text{the deterministic rollout satisfies the observation operator, admissibility constraints, and residual tolerance under the active regime}\Big\}.
\]

This formulation is consistent with the project’s deterministic core. Because no free process noise is introduced, uncertainty is represented by feasible envelopes, profile classes, and parameter boxes rather than by an unrestricted latent stochastic term. Point estimates remain useful when `\mathcal{F}(Y_{0:T})` contracts sufficiently. When it does not, the scientifically honest answer is a set-valued one.

Set-valued inference also clarifies what “identifiability” should mean here. A parameter is not scientifically identified merely because an optimizer returns a number. It is identified only when the feasible set becomes sufficiently isolated inside the admissible box under the actual regime and provenance conditions. This is why profile likelihood, visit-withdrawal sensitivity, and regime labeling are not optional implementation details. They are part of the theory of interpretation.

## 8. Robust Scenario Analysis with Abstention

Scenario analysis in this framework is defined by altering the future control path while holding the child-level parameterization fixed, unless a scenario explicitly changes adherence or another exogenous conditioning element. This is narrower than causal inference and must remain narrower. A scenario output is therefore a model-conditioned rollout, not an identified treatment effect.

The same logic implies abstention. If provenance is unresolved, if the feasible set remains too wide, if a regime does not support a claimed parameter, or if orthokeratology-related optical contamination makes the observation operator scientifically noncanonical, then the correct output is not an overconfident trajectory but a refusal to make that claim. In mathematical terms, the scenario map may return an abstention state when the admissible set is empty, excessively broad, or regime-incompatible for the quantity of interest.

This abstaining behavior is a strength rather than a deficiency. It makes the scenario layer robust to exactly the kinds of observational weakness that would otherwise invite overinterpretation. It also keeps scenario analysis compatible with the counterfactual output policy of the repository, where rankings are structural, model-conditioned, and based on final axial length rather than on refractive shift alone.

## 9. Multimodal Initialization, Not Multimodal Dynamics

The framework is compatible with multimodal information, but only in a restricted sense. Additional modalities such as keratometry, canonical cycloplegic refraction, device lineage, and future imaging-derived descriptors may improve initialization, constrain the admissible observation map, or shrink feasible parameter sets. They may also determine whether a visit is canonical enough to enter fit-dependent inference. What they do not do in v1 is redefine the dynamics.

This restriction is deliberate. The dynamic core remains the three-state monthly system `x_t = [L_t, C_t, N_t]^T`. Multimodal data may inform `x_0`, `w_t`, `M_t`, or admissible bounds on `\theta_{child}`, but they do not justify new latent coordinates, multimodal transition networks, or a replacement of the structural state by a sensor-rich latent manifold. The paper therefore allows multimodal initialization and multimodal observational restriction while rejecting multimodal dynamics as the scientific center of v1.

The benefit of this choice is conceptual discipline. The model remains interpretable, its falsifiers remain visible, and any future gain from added modalities can be evaluated first as a change in observability or admissible initialization rather than as a silent replacement of the canonical dynamics.

## 10. Synthetic Falsification and Verifiable Predictions

Because the paper is theoretical and computational, falsifiability must be built into the manuscript rather than postponed to a later empirical phase. The most relevant falsification strategy is not to ask whether the model can fit some synthetic data generated from itself. It is to ask what empirical or synthetic patterns would count against the present closure.

Several such patterns are already visible. Recurrent need for axial shortening to fit real longitudinal series would count against the admissible-state geometry. Persistent inference of nonpositive `q_eff` within otherwise canonical data would count against the feedback interpretation. Apparent structural treatment effects that can be reproduced entirely through the orthokeratology optical channel would count against careless reading of refractive change. Likewise, if informative `AL` series with treatment variation consistently fail to reduce the feasible set for `\xi`, then the present low-dimensional personalization hypothesis would be weakened.

The synthetic program is therefore not decorative. It is the first place where the theory can expose misspecification under controlled conditions. Synthetic recovery, visit-ablation tests, provenance degradation tests, and misspecified rebound or washout scenarios are not substitutes for real data, but they are legitimate ways to ask whether the theory makes sharp predictions and whether those predictions fail in diagnostic ways. A mathematical contribution becomes more credible, not less, when it states in advance how it could be wrong.

## 11. Discussion

The central contribution of this paper is a mathematically explicit theory of pediatric axial myopia progression with explicit semantics for state, observation, control, admissibility, and abstention. That is stronger than a generic framework statement because it does not merely announce a modeling program. It states a concrete deterministic system, the information structure under which that system may be interpreted, and the falsifiers that would count against its adequacy.

This perspective also clarifies how the paper differs from risk calculators, empirical forecasting tools, or purely descriptive clinical models. The distinction is not a superiority claim. It is a difference in representational ambition. The present formulation separates structural state from refractive readout, distinguishes treatment memory from optical channel effects, links inference to regime-dependent observability, and allows set-valued answers when data do not isolate a unique child-level state. That is a mathematical program for disciplined longitudinal interpretation, not a declaration that existing empirical tools are obsolete.

The same caution applies to treatment interpretation. The control space is deliberately broad because multiple modalities have established pediatric evidence, but the model does not settle therapeutic hierarchy. `\beta_C` remains a relative structural signature, `\xi` remains the child-level magnitude term, and `\beta_N` remains the direct optical/corneal channel required for orthokeratology. The theory therefore supports scenario analysis without translating it into causal efficacy or clinical superiority.

## 12. Limitations and Scope

The present paper remains bounded in several important ways. First, determinism is a design decision for interpretability and auditability, not a claim that ocular growth is truly noise-free. Second, the operating point is frozen and age-aware, but it is not a universal normative atlas. Third, the regime analysis states observability and identifiability ceilings, but it does not prove that every real cohort meeting a regime label will yield sharp individual inference. Fourth, multimodal information is admitted only as initialization or observational restriction, not as a new dynamics layer.

The paper also keeps its non-claims explicit. It does not establish clinical validation, routine-care readiness, causal treatment effects, therapeutic superiority, or universal population transportability. It does not equate high myopia with pathologic myopia. It does not treat orthokeratology-induced refractive change as structural slowing by default. Finally, it does not treat abstention as failure. Under sparse or provenance-degraded data, abstention is part of the scientific correctness of the framework.

## Truth Status of the Main Claims

### Established evidence

- Axial length is the primary structural endpoint and spherical equivalent is a required secondary clinical output.
- Pediatric myopia is a longitudinal structural problem with heterogeneous burden and clinically important early-onset risk.
- Structural and refractive signals are not linearly interchangeable, especially under orthokeratology or degraded refractive provenance.

### Working hypothesis

- A three-state deterministic formulation can remain scientifically useful under sparse longitudinal pediatric follow-up.
- Set-valued inference and abstaining scenario analysis are more appropriate than forced point estimates when observability is weak.
- A child-level scalar structural-response magnitude `\xi` can summarize a meaningful part of treatment heterogeneity in regime `D`.

### Design decision

- The canonical state is `x_t = [L_t, C_t, N_t]^T` on a monthly eye-level grid.
- The base dynamics carry no free process noise.
- `\beta_C` remains relative and adimensional, while `\beta_N` preserves the direct optical/corneal orthokeratology channel.
- Multimodal information may constrain initialization or observation, but not replace the three-state dynamics.

### Speculation

- Clinical validation, deployment readiness, causal treatment effects, and therapeutic superiority remain outside the support of the present paper.
- Universal operating-point transportability across sites, populations, or devices remains unresolved.
- Any future multimodal dynamic expansion remains outside the claim surface of v1.

## Formal Propositions

1. **Proposition 1: Structural monotonicity on the admissible set.**  
   If `(x_t,\theta)` remains inside the admissible state-parameter set and `g_{em}(a_t)+\mu_t-C_t \ge 0` for all `t`, then the latent axial trajectory is nondecreasing on the monthly grid.

2. **Proposition 2: Refractive non-equivalence under orthokeratology.**  
   Because `\beta_N^{OK}\neq 0`, equality or improvement in refractive output does not uniquely determine equality or slowing of the structural axial trajectory under orthokeratology exposure.

3. **Proposition 3: Regime ceiling for child-level identifiability.**  
   In regimes `A` and `B`, canonical observations do not support individual structural identification of `{q_eff,\mu_0,\xi}`; in regime `C`, `\xi` remains non-identifiable without informative exposure variation; in regime `D`, `\xi` becomes estimable only when exposure history is informative and provenance is sufficiently closed.

4. **Proposition 4: Set-valued inference is the correct sparse-data object.**  
   Under deterministic dynamics without free process noise, sparse or provenance-limited longitudinal observations generally define a feasible set of compatible child-level states and parameters rather than a unique point estimate.

5. **Proposition 5: Multimodal information can contract feasible sets without changing dynamics.**  
   Additional canonical modalities may reduce uncertainty in initialization or observation provenance, but they do not alter the transition law of the v1 three-state model and therefore should not be introduced as new dynamic states in this formulation.

## Verifiable Predictions

1. Under orthokeratology initiation, early `SER` change should be larger and faster than latent `AL` change, producing a measurable structural-refractive mismatch even when the same model remains admissible.
2. Adding informative `AL` visits to a refractive series should contract the feasible set for `{L_0,N_0}` and net growth drive more strongly than adding refractive visits alone.
3. Canonical same-device and cycloplegic provenance should reduce residual ambiguity in `SER` interpretation more than mixed-device or noncanonical provenance, while `AL` should remain the more stable structural channel.
4. Informative treatment switching in regime `D` should contract the feasible set for `\xi`; if it does not, the child-level scalar treatment-response hypothesis is weakened.
5. Synthetic misspecification tests with hidden rebound, unresolved orthokeratology contamination, or provenance corruption should produce structured abstention or systematic falsification signals rather than smooth performance degradation.

## References

Reference formatting in the final submitted manuscript should be adapted to journal style. The list below is a drafting spine for Paper 1 and remains subordinate to the final human reference pass.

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
