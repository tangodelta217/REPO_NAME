# P1 Proof Appendix v1

## Purpose

This appendix closes the formal-proof surface for Paper 1 without expanding the claim surface beyond what the repo already sustains.

It is intended to be integrated into `P1_v2` as a technical appendix.

It does not:

- change the canonical equations;
- promote working hypotheses into established evidence;
- turn Proposition 6 into a theorem;
- introduce new latent states, causal semantics, or clinical-readiness claims.

## Source precedence

The appendix is subordinate to:

1. `spec/MATH_MODEL_v2.md`
2. `spec/INFERENCE_SPEC_v2.md`
3. `spec/POPULATION_LAYER_v1.md`
4. `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md`
5. `preprints/arxiv_p1/P1_ARXIV_MAIN.md`

Integration note:

- the current manuscript source and the older `P1_TECHNICAL_SUPPLEMENT.md` contain earlier editorial scaffolds;
- this appendix freezes the proposition reading for `P1_v2`;
- this prompt does not rewrite the manuscript body or renumber the existing source files.

## Truth labels

### Evidence Established

- the canonical runtime is the three-state monthly model `x_t = [L_t, C_t, N_t]^T`;
- `AL` is the primary structural endpoint and `SER/SE` is the required secondary output;
- ortho-k preserves a direct optical/corneal channel through `beta_N`;
- the canonical rollout enforces the structural monotonicity guard `g_{em}(a_t)+mu_t-C_t >= 0`.

### Working Hypothesis

- the low-dimensional deterministic formulation remains scientifically useful under sparse longitudinal pediatric follow-up;
- additional multimodal restrictions may contract feasible sets in practice.

### Design Decision

- regime ceilings `A/B/C/D` define what may be inferred, not a universal observability theorem;
- non-uniqueness is surfaced through feasible sets and abstention rather than forced point estimates;
- multimodal sidecars may restrict initialization or canonicality, but they do not change the transition law.

### Speculation

- any general theorem claiming universal transportability, universal multimodal contraction, or closed-form clinical identifiability beyond the regime ceilings.

## Proposition status summary

| proposition | title | status in this appendix | reading |
|---|---|---|---|
| Prop. 1 | structural monotonicity | `proved` | complete line-by-line proof |
| Prop. 2 | finite-horizon affine envelopes for `C_t` and `N_t` | `proved` | complete derivation from unrolled affine recurrences |
| Prop. 3 | observability / identifiability ceiling by regime | `proof sketch` | extended regime-by-regime derivation, not a global identifiability theorem |
| Prop. 4 | non-uniqueness implies set-valued inference | `proved` | complete proof inside the repo's inference semantics |
| Prop. 5 | refractive-only ortho-k cannot identify structural slowing | `proof sketch` | explicit equivalence-class construction at the observation level |
| Prop. 6 | multimodal restriction may contract feasible sets without changing dynamics | `operational conjecture` | retained as a bounded research conjecture only |

Point3 editorial freeze decision:

- keep Proposition 1, Proposition 2, and Proposition 4 at `proved`;
- keep Proposition 3 and Proposition 5 at `proof sketch`, not as shorthand for closed general theorems;
- keep Proposition 6 at `operational conjecture`, not as a theorem claim.

## Canonical notation

The canonical state and update remain:

\[
x_t =
\begin{bmatrix}
L_t \\
C_t \\
N_t
\end{bmatrix},
\qquad
\Delta = 1 \text{ month},
\]

\[
L_{t+1} = L_t + \Delta\big(g_{em}(a_t)+\mu_t-C_t\big),
\]

\[
C_{t+1} = \rho_C C_t + (1-\rho_C)\Big(q_{eff}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t\Big),
\]

\[
N_{t+1} = \rho_N N_t + (1-\rho_N)n_{ref}(a_t,K_t) + \kappa_N\,\beta_N^\top u_t.
\]

With:

- `L_t` in `mm`;
- `C_t` and `mu_t` in `mm/month`;
- `N_t` in `D`;
- `q_eff` in `1/month`;
- `beta_C` and `beta_N` dimensionless;
- `a_t` in `year`;
- `K_t` exogenous and refractive-only.

## Proposition 1 (`proved`)

### Statement

If the structural monotonicity guard

\[
g_{em}(a_t)+\mu_t-C_t \ge 0
\quad \text{for all } t=0,\dots,T-1
\]

holds on the rollout horizon and `L_0 > 0`, then:

\[
L_{t+1} \ge L_t
\quad \text{for all } t=0,\dots,T-1,
\]

and therefore `L_t > 0` for all `t <= T`.

### Runtime anchors

- `spec/MATH_MODEL_v2.md`, Sections 2, 7, 8
- `src/myopia_twin/model/minimal.py::structural_velocity_mm_per_month`
- `src/myopia_twin/model/minimal.py::canonical_step`
- `tests/test_units_and_symbols.py`

### Proof

From the canonical recurrence,

\[
L_{t+1}-L_t
=
\Delta\big(g_{em}(a_t)+\mu_t-C_t\big).
\]

By spec, `Delta = 1 month`, so `Delta > 0`.

If

\[
g_{em}(a_t)+\mu_t-C_t \ge 0,
\]

then multiplying by `Delta` preserves the sign:

\[
\Delta\big(g_{em}(a_t)+\mu_t-C_t\big) \ge 0.
\]

Therefore

\[
L_{t+1}-L_t \ge 0,
\]

which implies

\[
L_{t+1} \ge L_t.
\]

Applying the same argument at each monthly step yields a nondecreasing sequence:

\[
L_0 \le L_1 \le \cdots \le L_T.
\]

If `L_0 > 0`, then every later term satisfies

\[
L_t \ge L_0 > 0.
\]

Hence the latent axial trajectory is nondecreasing and stays positive on the horizon. QED.

## Proposition 2 (`proved`)

### Statement

On any finite horizon `0:T`, if:

\[
|L_t - L_{em}(a_t)| \le \bar\delta_L(T),
\]

\[
|n_{ref}(a_t,K_t)| \le \bar n_{ref}(T),
\]

and `u_t in [0,1]^5`, then `C_t` and `N_t` admit explicit finite-horizon affine envelopes.

### Runtime anchors

- `spec/MATH_MODEL_v2.md`, Sections 3, 7, 8
- `spec/POPULATION_LAYER_v1.md`, Sections 3, 4, 6, 7
- `src/myopia_twin/model/minimal.py::fast_inhibition_target_mm_per_month`
- `src/myopia_twin/model/minimal.py::non_axial_reference_D`
- `tests/test_units_and_symbols.py`

### Derivation for `C_t`

Write the recurrence as

\[
C_{t+1}
=
\rho_C C_t + (1-\rho_C) F_t,
\]

with

\[
F_t := q_{eff}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t.
\]

Unrolling one step gives

\[
C_t
=
\rho_C^t C_0
+
(1-\rho_C)\sum_{s=0}^{t-1}\rho_C^{t-1-s}F_s.
\]

Take absolute values:

\[
|C_t|
\le
\rho_C^t |C_0|
+
(1-\rho_C)\sum_{s=0}^{t-1}\rho_C^{t-1-s}|F_s|.
\]

Now bound `F_s` term-by-term:

\[
|F_s|
\le
q_{eff}|L_s-L_{em}(a_s)|
+
\xi\,|\beta_C^\top u_s|.
\]

Because `u_s in [0,1]^5`,

\[
|\beta_C^\top u_s|
\le
\|\beta_C\|_1.
\]

Using the assumed axial-deviation bound,

\[
|F_s|
\le
q_{eff}\bar\delta_L(T)+\xi\|\beta_C\|_1
=: B_C(T).
\]

Substituting into the unrolled recurrence,

\[
|C_t|
\le
\rho_C^t |C_0|
+
(1-\rho_C)B_C(T)\sum_{s=0}^{t-1}\rho_C^{t-1-s}.
\]

The finite geometric sum is

\[
\sum_{s=0}^{t-1}\rho_C^{t-1-s}
=
\sum_{k=0}^{t-1}\rho_C^k
=
\frac{1-\rho_C^t}{1-\rho_C}.
\]

Therefore

\[
|C_t|
\le
\rho_C^t |C_0|
+
\big(1-\rho_C^t\big)\Big(q_{eff}\bar\delta_L(T)+\xi\|\beta_C\|_1\Big).
\]

This is an affine envelope in `|C_0|` and the bounded forcing term `B_C(T)`.

### Derivation for `N_t`

Write

\[
N_{t+1}
=
\rho_N N_t + (1-\rho_N)R_t + \kappa_N G_t,
\]

with

\[
R_t := n_{ref}(a_t,K_t),
\qquad
G_t := \beta_N^\top u_t.
\]

Unrolling gives

\[
N_t
=
\rho_N^t N_0
+
(1-\rho_N)\sum_{s=0}^{t-1}\rho_N^{t-1-s}R_s
+
\kappa_N \sum_{s=0}^{t-1}\rho_N^{t-1-s}G_s.
\]

Take absolute values and use the triangle inequality:

\[
|N_t|
\le
\rho_N^t |N_0|
+
(1-\rho_N)\sum_{s=0}^{t-1}\rho_N^{t-1-s}|R_s|
+
\kappa_N \sum_{s=0}^{t-1}\rho_N^{t-1-s}|G_s|.
\]

By assumption,

\[
|R_s| \le \bar n_{ref}(T).
\]

And because `u_s in [0,1]^5`,

\[
|G_s|
=
|\beta_N^\top u_s|
\le
\|\beta_N\|_1.
\]

Hence

\[
|N_t|
\le
\rho_N^t |N_0|
+
(1-\rho_N)\bar n_{ref}(T)\sum_{s=0}^{t-1}\rho_N^{t-1-s}
+
\kappa_N\|\beta_N\|_1\sum_{s=0}^{t-1}\rho_N^{t-1-s}.
\]

Using the same finite geometric identity,

\[
|N_t|
\le
\rho_N^t |N_0|
+
\big(1-\rho_N^t\big)\bar n_{ref}(T)
+
\frac{1-\rho_N^t}{1-\rho_N}\kappa_N\|\beta_N\|_1.
\]

This is the required finite-horizon affine envelope for `N_t`. QED.

## Proposition 3 (`proof sketch`)

### Statement

The observability and identifiability ceiling is regime-dependent:

- regime `A` does not support `AL`-equivalent structural identification;
- regime `B` improves refractive interpretation but still does not restore direct structural identifiability;
- regime `C` can contract the structural state with paired `AL` and `SER`;
- regime `D` can bound `xi` only when treatment history, adherence closure, and provenance are informative enough.

### Runtime anchors

- `spec/INFERENCE_SPEC_v2.md`
- `src/myopia_twin/inference/constrained_fit.py`
- `src/myopia_twin/inference/feasible_set.py`
- `src/myopia_twin/model/provenance_observation.py`
- `tests/test_constrained_fit.py`
- `tests/test_set_valued_inference.py`

### Extended proof sketch

This is not presented as a global identifiability theorem because the repo does not freeze one universal observation schedule, one universal residual model, or one universal operator family `H_{d,p,c,o}`.

It does support the following regime-by-regime ceiling derivation.

#### Regime `A`

Only refractive output is available. The ideal readout uses

\[
SER_t = -\gamma_L L_t + N_t.
\]

Without `AL`, the observation channel mixes `L_t` and `N_t`, so the structural state is not directly separated. Therefore individual structural identification of `L_0`, `q_eff`, `mu_0`, or `xi` is not licensed.

#### Regime `B`

Keratometry refines the exogenous term `n_{ref}(a_t,K_t)` and improves refractive decomposition, but the structural channel is still not directly observed. Hence `B` improves refractive interpretation relative to `A` without becoming `AL`-equivalent.

#### Regime `C`

Paired canonical `AL` and `SER` visits directly anchor `L_t` at visit times and allow

\[
N_t = SER_t + \gamma_L L_t
\]

at canonical visits. This materially contracts the structural state and the net drive. The repo's `regime="C"` fitter can recover `q_eff` and `mu_0` on synthetic canonical series, which is exactly the ceiling tested in `tests/test_constrained_fit.py`.

#### Regime `D`

`xi` enters through the structural forcing term

\[
\xi\,\beta_C^\top u_t.
\]

If treatment history does not vary informatively, or if adherence / provenance remain unresolved, then multiple `xi` values remain compatible with the observations and the repo downgrades to profile-only or low-confidence support. The positive result in `tests/test_constrained_fit.py` and the downgrade path in the same test file together justify a regime ceiling, not a universal identifiability theorem.

Therefore Proposition 3 remains an extended proof sketch: the ceiling is strongly supported by the model structure and runtime behavior, but not elevated here to a global theorem across all possible observation operators and datasets.

## Proposition 4 (`proved`)

### Statement

If more than one admissible pair `(x_0, theta_child)` belongs to the feasible set

\[
\mathcal{F}(Y_{0:T}),
\]

then the correct inferential object is set-valued rather than a unique child-level point estimate.

### Runtime anchors

- `spec/INFERENCE_SPEC_v2.md`
- `src/myopia_twin/inference/feasible_set.py`
- `src/myopia_twin/inference/set_valued.py`
- `tests/test_set_valued_inference.py`

### Proof

By definition,

\[
\mathcal{F}(Y_{0:T})
=
\Big\{(x_0,\theta_{child}) :
\text{the deterministic rollout satisfies the active observation operator, admissibility constraints, and residual tolerance}
\Big\}.
\]

Assume there exist two distinct admissible elements

\[
(x_0^{(1)},\theta_{child}^{(1)}) \in \mathcal{F}(Y_{0:T}),
\qquad
(x_0^{(2)},\theta_{child}^{(2)}) \in \mathcal{F}(Y_{0:T}),
\]

with

\[
(x_0^{(1)},\theta_{child}^{(1)}) \neq (x_0^{(2)},\theta_{child}^{(2)}).
\]

Then the observations and active constraints are compatible with at least two different admissible explanations.

Any inference rule that reports a unique child-level point without additional tie-breaking information would therefore be adding information not contained in:

- the observations `Y_{0:T}`;
- the active regime;
- the admissibility constraints;
- the residual tolerance.

Under the repo's inferential semantics, the scientifically licensed output is precisely the set of admissible explanations and its envelopes. Therefore, when non-uniqueness persists, the correct inferential object is set-valued. QED.

Boundary note:

- this is a complete proof inside the repo's inference semantics;
- it is not a theorem about every possible statistical estimator outside the repo's declared contract.

## Proposition 5 (`proof sketch`)

### Statement

Refractive-only orthokeratology data cannot by themselves identify structural slowing.

### Runtime anchors

- `spec/MATH_MODEL_v2.md`
- `spec/INFERENCE_SPEC_v2.md`
- `src/myopia_twin/model/minimal.py`
- `src/myopia_twin/ortho_k.py`
- `tests/test_ortho_k_policy.py`
- `tests/test_minimal_model.py`

### Extended proof sketch

In the ideal refractive channel,

\[
SER_t = -\gamma_L L_t + N_t.
\]

In orthokeratology, the non-axial path contains a direct optical/corneal term because

\[
\beta_N^{OK} \neq 0.
\]

Now choose any admissible perturbation sequence `delta_t` small enough to preserve the remaining box constraints and define

\[
L_t' = L_t + \delta_t,
\qquad
N_t' = N_t + \gamma_L \delta_t.
\]

Then the ideal refractive output is unchanged:

\[
-\gamma_L L_t' + N_t'
=
-\gamma_L(L_t+\delta_t) + (N_t+\gamma_L\delta_t)
=
-\gamma_L L_t + N_t.
\]

So at the observation level there is an equivalence class of latent structural / non-axial decompositions that preserve the same refractive readout.

Under ortho-k this ambiguity matters even more, because the direct optical/corneal term in `N_t` allows refractive change without requiring structural slowing in `L_t`. Therefore an observed refractive improvement under refractive-only orthokeratology does not uniquely identify a reduced structural velocity.

Why this remains a proof sketch rather than a complete theorem:

- a full theorem would require freezing the entire provenance-aware operator family, residual model, and admissibility construction for every visit pattern;
- the repo sustains the non-identifiability claim operationally and algebraically, but does not claim a fully general global-identifiability theorem here.

## Proposition 6 (`operational conjecture`)

### Statement

Canonical multimodal restrictions may contract feasible sets without changing the three-state dynamics.

### Why it remains a conjecture

This statement is deliberately not promoted to `proved` or `theorem`.

What the repo supports today:

- multimodal sidecars can contract feasible boxes through explicit `restriction_hints`;
- multimodal sidecars can also leave the feasible set unchanged and only restrict canonicality;
- multimodal sidecars can conflict with the current feasible set and therefore block the restricted surface altogether.

Those three behaviors are all exercised in runtime/tests:

- contraction: `tests/test_multimodal_restriction.py`
- unchanged-but-restricted canonicality: `tests/test_multimodal_restriction.py`
- blocked-on-conflict: `tests/test_multimodal_restriction.py`
- research-only translator gating and bounded evaluation: `tests/test_multimodal_raw_translators.py`, `tests/test_multimodal_translator_eval.py`

What the repo does not support yet:

- a general theorem that every canonical multimodal input strictly contracts `\mathcal{F}(Y_{0:T})`;
- a theorem guaranteeing monotone contraction across sites, devices, or sidecar families;
- any claim that multimodal restriction changes the transition law or identifies causal treatment effects.

Therefore the honest status is:

- operationally motivated;
- runtime-consistent;
- empirically challengeable;
- not a general theorem.

## Integration checklist for `P1_v2`

- keep Proposition 1 and Proposition 2 as complete proofs;
- keep Proposition 3 and Proposition 5 as extended proof sketches;
- keep Proposition 4 as complete but definition-level within the repo's inferential semantics;
- keep Proposition 6 explicitly labeled `operational conjecture`;
- do not rewrite these proof statuses into stronger theorem language unless spec and runtime change together.
