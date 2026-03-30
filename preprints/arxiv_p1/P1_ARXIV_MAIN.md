# A Deterministic State-Space Digital Twin for Pediatric Axial Myopia: Provenance-Aware Observation, Set-Valued Inference, and Falsifiable Scenario Analysis

## Author Block

- Carolina Picotti, Hospital Santa Bárbara, Puertollano, Spain
- Mariano Millañanco, Universidad de Sevilla, Seville, Spain
- Corresponding author: Mariano Millañanco (`marmilfer@alum.us.es`)

## Preprint Notice

This manuscript is a preprint and has not been peer reviewed.

## arXiv Category Suggestion

- Primary category: `q-bio.QM`
- Optional secondary category: `q-bio.TO`

## Journal Compatibility Note

This arXiv-facing preprint is intended as a theoretical and quantitative-biology dissemination route for `Paper 1`. Posting a preprint is commonly compatible with later journal submission, but final compatibility with `Vision Research` should still be confirmed by the human submitter at posting time.

## Package Note

In the public arXiv package, `Fig. 1-4`, `Table 1A`, `Table 1B`, and `Table 2-4` are intended to remain integrated in the compiled manuscript. Version `v1` is prepared as a clean `source submission`, does not include ancillary files, and keeps the technical supplement reserved for a future version only.

## Abstract

Pediatric myopia progression is a longitudinal structural problem in which axial growth, refractive readouts, treatment exposure, and measurement provenance are not interchangeable. We formulate pediatric axial myopia as a deterministic monthly state-space system with canonical eye-level state `x_t = [L_t, C_t, N_t]^T`, axial length `L_t` in millimeters as the primary structural endpoint, spherical equivalent as a required secondary output, and orthokeratology represented with a direct optical/corneal channel separate from structural slowing. Effective controls `u_t` encode adherence-weighted treatment and environmental exposure, while a provenance-aware observation layer keeps device context, cycloplegia, and post-orthokeratology refractive contamination explicit. Sparse and heterogeneous pediatric longitudinal series need not identify a unique child-level parameter tuple, so the correct inferential object is the feasible set of admissible trajectories and parameters rather than a forced point estimate. The framework therefore defines admissible states, invariants, regime-dependent observability and identifiability assumptions, and set-valued inference under non-uniqueness. Scenario analysis is model-conditioned rather than causal and may abstain when provenance, observability, or identifiability are insufficient. Multimodal inputs are restricted to initialization or observational restriction and do not replace the three-state dynamics. The contribution is a mathematically explicit and empirically challengeable formulation for longitudinal pediatric myopia analysis, rather than a validation report, a therapeutic ranking engine, or a clinically ready decision system.

## 1. Introduction

Pediatric myopia is now common enough, early enough, and heterogeneous enough that a mathematically explicit treatment of progression is warranted. Global pediatric prevalence has risen substantially over recent decades, and earlier onset increases cumulative exposure to axial elongation and later entry into high-myopia risk states. That clinical burden is structural, not merely refractive. It also remains longitudinal: clinicians do not face a single measurement problem, but repeated decisions under changing treatment exposure, sparse visits, variable cycloplegia, device changes, and orthokeratology-specific optical contamination.

These features make pediatric myopia a good candidate for mathematical modeling, but only under disciplined claims. The objective of the present paper is not to offer a clinical validation report, a causal model of treatment effect, or a therapeutic ranking. It is to state a falsifiable deterministic state-space theory for pediatric axial myopia progression in which the main quantities, units, admissible states, observational assumptions, identifiability ceilings, and non-claims are all explicit. A model can be scientifically useful before it is clinically validated if it exposes what must be true for its interpretations to hold and what future data would count against it.

The central claim is that pediatric axial myopia can be represented as a low-dimensional deterministic dynamical system with provenance-aware observation, hybrid treatment memory, regime-dependent observability, set-valued inference under sparse data, and abstaining scenario analysis when support is inadequate. The result is intended for theoretical and computational vision science: a mathematically explicit object that can be analyzed, falsified, and later confronted with synthetic and pilot data.

The chosen state partition is minimal rather than maximal. Three states are enough to keep axial structure (`L_t`), fast structural control (`C_t`), and non-axial refractive contribution (`N_t`) separate without introducing extra latent coordinates. A two-state formulation would have to absorb either structural control or non-axial refractive behavior into another coordinate and would therefore blur the orthokeratology-specific distinction between structural slowing and direct optical/corneal change. A monthly grid matches the cadence at which pediatric follow-up, treatment switching, and provenance changes are typically curated, while continuous-time formulations are left secondary because the inferential object here is organized around sparse visit-scale updates rather than continuously observed trajectories.

`Fig. 1` is intended to frame the clinical problem and scope in the main manuscript. `Table 3` and `Table 4` are intended to remain in the main manuscript so that the claims boundary and falsifier surface stay visible in the primary preprint rather than displaced into a future supplementary route.

## 2. State-Space Formulation

The canonical eye-level state is

\[
x_t =
\begin{bmatrix}
L_t \\
C_t \\
N_t
\end{bmatrix},
\]

where `L_t` is axial length in millimeters, `C_t` is an effective fast inhibitory signal acting on structural growth in millimeters per month, and `N_t` is a non-axial refractive component in diopters. Time is discrete on a fixed monthly grid with step `\Delta = 1` month.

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

with entries for atropine, spectacle intervention, soft contact lens intervention, orthokeratology, and environmental exposure. Each control is interpreted as adherence-weighted effective exposure rather than as nominal prescription.

The ideal clinical output is

\[
\tilde y_t =
\begin{bmatrix}
L_t \\
-\gamma_L L_t + N_t
\end{bmatrix},
\]

with axial length as the primary structural endpoint and spherical equivalent as the required secondary clinical output. `AL` and `SER` are clinically related but not structurally equivalent, and they are especially not interchangeable under orthokeratology.

Parameters are partitioned as frozen population terms, child-level parameters `{ \mu_0, q_eff, \xi }`, and eye-level initial conditions `{ L_0, N_0 }`. Units remain fixed throughout the formulation: `L_t` in `mm`, `C_t` and `\mu_t` in `mm/month`, `N_t` and `SER` in `D`, and `q_eff` in `1/month`.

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

No new latent states are introduced. In particular, `\mu_t` remains a slow parametric drive rather than a fourth dynamic state.

`Fig. 2`, `Table 1A`, and `Table 1B` are the intended main-text anchors for the canonical state-space backbone, outputs, controls, and parameter roles.

## 3. Provenance-Aware Observation Operator

Clinical observation is not identified with the ideal output channel. Instead, the visit-level observation is written

\[
y_t = \mathcal{O}_{m_t}\big(\tilde y_t,w_t\big) + \varepsilon_t,
\]

where `m_t` denotes provenance metadata and `\varepsilon_t` is visit-level residual error. In v1, provenance includes at least cycloplegia status, device family, software lineage, operator or session order when tracked, and orthokeratology washout or contamination context when relevant.

This operator prevents observational shortcuts. A refractive reading with incomplete cycloplegia is not the same object as canonical cycloplegic `SER`. A biometry value obtained under a different device lineage is not silently identical to a same-device continuation. A post-orthokeratology refractive observation can carry direct optical history that is not reducible to structural change.

The base dynamics carry no free process noise. Residual error enters only at the observation layer and may be heteroscedastic, protocol-sensitive, and non-Gaussian in practice. This is both a design decision and part of what makes the theory falsifiable.

`Fig. 3`, `Table 1A`, and `Table 1B` are intended to remain in the main manuscript to keep the separation between latent state, clinical observation, and provenance-aware readout explicit.

## 4. Hybrid Treatment-Memory Dynamics

The model carries treatment memory in a hybrid way. One component is endogenous and dynamical: `C_t` persists through `\rho_C` and therefore retains a low-order memory of prior structural deviation and prior control input. The second component is exogenous and provenance-bearing: treatment history is encoded through the time path of `u_t`, which may reflect initiation, continuation, switching, discontinuation, adherence change, or temporary interruption.

To make that second component explicit without enlarging the canonical state, let `E_t^(m)` denote an auxiliary exposure-memory summary for modality `m \in \{AT,SP,SCL,OK,ENV\}` with update

\[
E_{t+1}^{(m)}=\eta_m E_t^{(m)} + u_t^{(m)},
\qquad
E_0^{(m)}=0,
\qquad
0 \le \eta_m < 1.
\]

`E_t^(m)` is a deterministic exogenous summary of curated exposure history, not a new latent coordinate in `x_t`. In minimal v1 form, it may be used to define the effective exposure sequence entering the forcing terms `\beta_C^\top u_t` and `\beta_N^\top u_t`, or to gate provenance-sensitive canonicality in the observation operator when washout or contamination remains unresolved.

This hybrid treatment-memory interpretation is especially important for orthokeratology. Structural influence enters the `C_t` channel through the relative signature `\beta_C`, scaled by the child-level structural magnitude `\xi`. At the same time, direct optical or corneal influence enters the refractive channel through `\beta_N`, which in v1 is reserved for orthokeratology. Refractive improvement under orthokeratology therefore cannot be read as structural slowing by default.

## 5. Admissible State Space and Invariants

The theory is defined on an admissible state-parameter set rather than on all of `\mathbb{R}^3`. At minimum, the model requires

\[
L_t>0,\qquad q_{\mathrm{eff}}>0,\qquad \mu_0\ge 0,\qquad \xi\ge 0,\qquad 0<\rho_C,\rho_N<1.
\]

The principal rollout invariant is structural monotonicity:

\[
g_{em}(a_t)+\mu_t-C_t \ge 0.
\]

Under this condition, monthly axial change cannot become structurally negative. The model refuses to explain away noisy or provenance-degraded observations by imposing biologically implausible axial shortening on the latent state.

The operating point defined by `L_em(a)`, `g_em(a)`, `SE_em(a)`, and `n_ref(a,K)` is an age-indexed reference manifold, not a universal normative standard. Likewise, `\beta_C` is a relative structural signature and `\beta_N` is a direct optical/corneal channel marker rather than an absolute therapeutic truth.

## 6. Observability and Identifiability by Regimes A/B/C/D

The inferential ceiling of the model is regime-dependent.

- In regime `A`, only cycloplegic `SER` is available, so the structural state is only weakly constrained.
- In regime `B`, keratometry improves refractive interpretation but does not restore structural observability to the level of direct `AL`.
- In regime `C`, the pair `(AL,SER)` makes the state materially more observable and can constrain net structural drive.
- In regime `D`, informative treatment history can make `\xi` estimable in principle, but only when adherence closure, provenance quality, and exposure variation are sufficiently informative.

Observability and identifiability are therefore regime-specific assumptions, not universal properties of the model.

`Fig. 4` is the intended main-text boundary figure for regimes `A-D`, while `Table 2` anchors the frozen operating-point reading rules without turning them into a clinical norm.

## 7. Set-Valued Inference

Under sparse data, the correct inferential object is often a set rather than a point. Let `Y_{0:T}` denote the observed visit sequence together with provenance. The feasible set is

\[
\mathcal{F}(Y_{0:T})=
\Big\{(x_0,\theta_{child}) \;:\; \text{the deterministic rollout satisfies the observation operator, admissibility constraints, and residual tolerance under the active regime}\Big\}.
\]

Because no free process noise is introduced, uncertainty is represented by feasible envelopes, profile classes, and parameter boxes rather than by an unrestricted latent stochastic term. Point estimates remain useful when the feasible set contracts sufficiently. When it does not, the scientifically honest answer is set-valued.

## 8. Robust Scenario Analysis with Abstention

Scenario analysis is defined by altering the future control path while holding the child-level parameterization fixed, unless a scenario explicitly changes adherence or another exogenous conditioning element. This is narrower than causal inference and must remain narrower. Scenario outputs are model-conditioned rollouts, not identified treatment effects.

The same logic implies abstention. If provenance is unresolved, if the feasible set remains too wide, if a regime does not support a claimed parameter, or if orthokeratology-related optical contamination makes the observation operator scientifically noncanonical, then the correct output is not an overconfident trajectory but a refusal to make that claim.

## 9. Multimodal Initialization, Not Multimodal Dynamics

The framework is compatible with multimodal information, but only in a restricted sense. Additional modalities may improve initialization, constrain the admissible observation map, or shrink feasible parameter sets. They may determine whether a visit is canonical enough to enter fit-dependent inference. What they do not do in v1 is redefine the dynamics.

The dynamic core remains the three-state monthly system `x_t = [L_t, C_t, N_t]^T`. Multimodal data may inform `x_0`, `w_t`, `M_t`, or admissible bounds on `\theta_{child}`, but they do not justify new latent coordinates, multimodal transition networks, or a replacement of the structural state by a sensor-rich latent manifold.

## 10. Synthetic Falsification Program and Verifiable Predictions

Because this paper is theoretical and computational, falsifiability must be built into the manuscript as a program rather than as a results section. Relevant falsifiers include recurrent need for latent axial shortening, persistent inference of nonpositive `q_eff` under otherwise canonical data, apparent structural treatment effects that can be reproduced entirely through the orthokeratology optical channel, and repeated failure of informative `AL` series with treatment variation to contract the feasible set for `\xi`.

The synthetic program is therefore not decorative. Synthetic recovery, visit-ablation tests, provenance degradation tests, and misspecified rebound or washout scenarios are legitimate ways to ask whether the theory makes sharp predictions and whether those predictions fail in diagnostic ways. The full synthetic stress-test battery belongs to the later empirical program (`P3/P4`), where those tests can be run as explicit studies; in `P1` they serve a falsifiability-and-design function rather than a claim of complete validation.

## 11. Discussion

The central contribution of this paper is a mathematically explicit theory of pediatric axial myopia progression with explicit semantics for state, observation, control, admissibility, and abstention. This differs from risk calculators, empirical forecasting tools, or descriptive clinical models not by superiority, but by representational ambition: the formulation separates structural state from refractive readout, distinguishes treatment memory from optical channel effects, links inference to regime-dependent observability, and allows set-valued answers when data do not isolate a unique child-level state.

The same caution applies to treatment interpretation. The control space is deliberately broad because multiple modalities have established pediatric evidence, but the model does not settle therapeutic hierarchy. `\beta_C` remains a relative structural signature, `\xi` remains the child-level magnitude term, and `\beta_N` remains the direct optical/corneal channel required for orthokeratology.

`Table 3` should remain in the main manuscript as the truth-hierarchy summary, and `Table 4` should remain in the main manuscript as the limitations-and-falsifiers summary.

## 12. Limitations and Scope

This paper does not establish clinical validation, routine-care readiness, causal treatment effects, therapeutic superiority, or universal population transportability. It does not equate high myopia with pathologic myopia. It does not treat orthokeratology-induced refractive change as structural slowing by default. Under sparse or provenance-degraded data, abstention is part of the scientific correctness of the framework.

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

### Proposition 1 (`proved`). Structural monotonicity on the admissible set.

If `g_{em}(a_t)+\mu_t-C_t \ge 0` on the rollout horizon and `L_0>0`, then the latent axial trajectory is nondecreasing and remains positive.  
Proof idea: this follows directly from the recurrence `L_{t+1}-L_t=\Delta(g_{em}(a_t)+\mu_t-C_t)` with `\Delta=1`. The line-by-line proof is omitted in this deposit.

### Proposition 2 (`proved`). Finite-horizon boundedness of `C_t` and `N_t`.

On any finite horizon with bounded axial deviation from `L_{em}(a_t)`, bounded reference term `n_{ref}(a_t,K_t)`, and `u_t \in [0,1]^5`, the trajectories `C_t` and `N_t` admit explicit affine envelopes.  
Proof idea: unroll the two affine recurrences and bound `\beta_C^\top u_t` and `\beta_N^\top u_t` by `\ell_1` norms. The explicit envelope derivation is omitted in this deposit.

### Proposition 3 (`proof sketch`). Regime-dependent identifiability ceiling.

Regimes `A` and `B` do not support `AL`-equivalent structural identification, regime `C` can contract the structural state with paired `AL` and `SER`, and regime `D` can only bound `\xi` when treatment history, adherence closure, and provenance are sufficiently informative.  
Proof sketch: the ceiling follows from which channels are observed, how the observation operator mixes structure and refractive readout, and whether treatment history is informative enough to break parameter equivalence classes.

### Proposition 4 (`proof sketch`). Non-uniqueness implies set-valued inference.

If more than one admissible pair `(x_0,\theta_{child})` satisfies the observation operator, admissibility constraints, and residual tolerance under the active regime, then the data do not license a unique child-level parameterization and the correct inferential object is `\mathcal{F}(Y_{0:T})`.  
Proof sketch: this is immediate from the definition of the feasible set; once non-uniqueness persists after applying the active constraints, any single point estimate would add information not supplied by the data.

### Proposition 5 (`proof sketch`). Refractive-only orthokeratology cannot identify structural slowing.

Under refractive-only observation with `\beta_N^{OK}\neq 0`, structural slowing in `L_t` is not uniquely identifiable from refractive observations alone.  
Proof sketch: the refractive channel depends on the combination `-\gamma_L L_t + N_t`, so admissible perturbations in `L_t` and `N_t` can preserve the refractive readout while changing the latent structural interpretation. A fuller algebraic construction is reserved for an extended version.

### Proposition 6 (`operational conjecture`). Multimodal restriction can contract feasible sets without changing dynamics.

Additional modality-specific information may reduce the width of `\mathcal{F}(Y_{0:T})` by improving initialization or canonicality restrictions while leaving the three-state monthly dynamics unchanged.  
Reason for status: this reading is operationally consistent with the current formulation, but its contraction value is not proved in full generality and remains a target for later empirical study.

## Verifiable Predictions

1. Under orthokeratology initiation, early `SER` change should outpace latent `AL` change.
2. Adding informative `AL` visits should contract the feasible set more strongly than adding refractive visits alone.
3. Canonical same-device and cycloplegic provenance should reduce residual ambiguity in `SER` interpretation.
4. Informative treatment switching in regime `D` should contract the feasible set for `\xi`.
5. Synthetic misspecification tests with hidden rebound or unresolved orthokeratology contamination should produce abstention or falsification signals rather than smooth degradation.

## References

1. Liang et al. Global prevalence, trend and projection of myopia in children and adolescents from 1990 to 2050. 2025. PubMed PMID: 39317432.
2. IMI Defining and Classifying Myopia. 2019. PubMed PMID: 30817826.
3. Jonas JB, Ang M, Cho P, et al. IMI Pathologic Myopia. 2021. PubMed PMID: 33909033.
4. IMI Impact of Myopia. 2021. PubMed PMID: 33909036.
5. Wolffsohn JS, Flitcroft DI, Gifford KL, et al. IMI Clinical Myopia Control Trials and Instrumentation Report. IOVS. 2019;60:M132-M160. PubMed PMID: 30817830.
6. IMI Instrumentation for Myopia Management. 2025. PubMed PMID: 40600762.
7. Mutti et al. CLEERE axial-length percentile work. 2025. PubMed PMID: 41129327.
8. Tideman et al. Axial length growth and risk of developing myopia in European children. 2018. PubMed PMID: 29265742.
9. Liu et al. Axial length and spherical equivalent association. 2022. PubMed PMID: 35766199.
10. Guo et al. Axial length and ocular optics in preschool children. 2017. PubMed PMID: 28711218.
11. Peñaranda et al. Cycloplegia and axial-versus-refractive repeatability. 2024. PubMed PMID: 39090603.
12. Cochrane living systematic review and network meta-analysis for myopia control. 2025. PubMed PMID: 39945354.
13. IMI Interventions for Controlling Myopia Onset and Progression. 2025. PubMed PMID: 40960225.
14. IMI Risk Factors for Myopia. 2021. PubMed PMID: 33909035.
15. IMI Prevention of Myopia and Its Progression. 2021. PubMed PMID: 33909032.
16. Mutti et al. CLEERE onset model. 2024. PubMed PMID: 38684060.
17. Jones-Jordan et al. Childhood progression heterogeneity. 2021. PubMed PMID: 34463720.
