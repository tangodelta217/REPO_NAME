# P1 Technical Supplement

## Scope

Technical supplement for [P1_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_MASTER.md).

This document is:

- `docs-only`
- `science-preserving`
- mathematically subordinate to:
  - `spec/MATH_MODEL_v1.md`
  - `spec/INFERENCE_SPEC_v1.md`
  - `spec/POPULATION_LAYER_v1.md`
  - `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`
  - `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`

It does not introduce:

- new latent states
- stochastic process noise in the base dynamics
- causal treatment semantics
- therapeutic-superiority claims

## Proof-status legend

- `proved`: the statement follows directly from the stated recurrence and assumptions.
- `proof sketch`: the statement is defensible under the stated assumptions, but a full theorem-proof treatment is not claimed here.
- `operational conjecture`: scientifically motivated and operationally useful, but not proved by the current manuscript package.

## 1. Complete Notation

### Indices and domains

| symbol | meaning | domain / unit |
|---|---|---|
| `t` | monthly discrete-time index | `t = 0,1,2,...,T` |
| `i` | analyzed eye-series / eye-level unit | index |
| `m` | control modality index | `m in {AT, SP, SCL, OK, ENV}` |
| `R` | inference regime | `R in {A,B,C,D}` |
| `a_t` | age at month `t` | years |
| `K_t` | keratometry or exogenous optical metadata | diopters |
| `d` | device / harmonization stratum | finite set `\mathcal{D}` |
| `p` | protocol / measurement-pattern stratum | finite set `\mathcal{P}` |
| `c` | cycloplegia stratum | finite set `\mathcal{C}` |
| `o` | orthokeratology provenance stratum | finite set `\mathcal{O}` |

### State, controls, outputs

| symbol | meaning | unit |
|---|---|---|
| `x_t = [L_t, C_t, N_t]^T` | canonical latent state | mixed |
| `L_t` | axial length | `mm` |
| `C_t` | fast inhibitory structural term | `mm/month` |
| `N_t` | non-axial refractive component | `D` |
| `u_t = [u_t^{AT}, u_t^{SP}, u_t^{SCL}, u_t^{OK}, u_t^{ENV}]^T` | adherence-weighted effective controls | dimensionless in `[0,1]^5` |
| `tilde y_t` | ideal clinical output | `[mm, D]^T` |
| `y_t` | realized visit-level observation | depends on measured channels |

### Parameters

| symbol | meaning | unit |
|---|---|---|
| `theta = (theta_pop, theta_child, theta_eye)` | full parameter partition | mixed |
| `theta_pop` | frozen population layer | mixed |
| `theta_child = {mu_0, q_eff, xi}` | child-level parameters | mixed |
| `theta_eye = {L_0, N_0}` | eye-level initial conditions | mixed |
| `gamma_L` | local AL-to-SE slope | `D/mm` |
| `rho_C, rho_N` | monthly persistence factors | dimensionless |
| `lambda_mu` | exponential decay rate of slow excess-growth drive | `1/year` |
| `kappa_N` | scale of direct optical/corneal channel | `D` |
| `beta_C` | relative structural treatment signature | dimensionless |
| `beta_N` | direct optical/corneal signature | dimensionless |
| `L_em(a)` | frozen axial operating manifold | `mm` |
| `g_em(a)` | frozen emmetropic axial growth | `mm/month` |
| `SE_em(a)` | frozen refractive operating manifold | `D` |
| `n_ref(a,K)` | reference non-axial refractive term | `D` |
| `mu_t` | slow excess-growth drive | `mm/month` |

### Canonical dynamics

\[
\mu_t=\mu_0\exp\big(-\lambda_\mu(a_t-a_0)\big)
\]

\[
L_{t+1}=L_t+\Delta\big(g_{em}(a_t)+\mu_t-C_t\big), \qquad \Delta=1 \text{ month}
\]

\[
C_{t+1}= \rho_C C_t + (1-\rho_C)\Big(q_{eff}(L_t-L_{em}(a_t))+\xi\,\beta_C^\top u_t\Big)
\]

\[
N_{t+1}= \rho_N N_t + (1-\rho_N)n_{ref}(a_t,K_t)+\kappa_N\,\beta_N^\top u_t
\]

### Ideal output map

\[
h(x_t,w_t)=
\begin{bmatrix}
L_t \\
-\gamma_L L_t + N_t
\end{bmatrix},
\qquad
w_t=(a_t,K_t)
\]

## 2. Formal Observation Operator `H_{d,p,c,o}`

### 2.1 Provenance classes

We use the following provenance strata.

- `d in \mathcal{D}`: device and harmonization stratum.
  Typical repo-facing examples are `same_device`, `harmonized_device`, and `mixed_unharmonized`.
- `p in \mathcal{P}`: measurement-pattern / protocol stratum.
  This includes which channels were measured and whether the session is canonically usable.
- `c in \mathcal{C}`: cycloplegia stratum.
  Typical values are `complete`, `partial`, `none`, `unknown`.
- `o in \mathcal{O}`: orthokeratology provenance stratum.
  This combines current/recent use, washout status, and optical-contamination status.

### 2.2 Operator family

Define the provenance-aware observation operator as the composition

\[
H_{d,p,c,o}
: \mathbb{R}^3 \times \mathcal W \to \mathbb{R}^{m_p},
\]

\[
H_{d,p,c,o}(x_t,w_t)
:=
P_p \circ D_d \circ C_c \circ O_o \big(h(x_t,w_t),w_t\big),
\]

where:

- `P_p` is the protocol/selection map that chooses which channels are recorded in the visit;
- `D_d` is a deterministic device/harmonization map;
- `C_c` is a deterministic cycloplegia map;
- `O_o` is a deterministic orthokeratology-provenance map;
- `m_p` is the output dimension implied by `p`.

The realized observation is

\[
y_t = H_{d_t,p_t,c_t,o_t}(x_t,w_t) + \varepsilon_t,
\]

with observation residual `\varepsilon_t`, but with no free process noise in the base dynamics.

### 2.3 Minimal structural properties

The operator family is required to satisfy the following minimal structural rules:

1. `AL` channel preservation:

\[
\big(H_{d,p,c,o}(x_t,w_t)\big)_{AL}
\]

must depend on `L_t` and provenance, but not on `N_t` as a structural substitute.

2. `SER` channel dependence:

\[
\big(H_{d,p,c,o}(x_t,w_t)\big)_{SER}
\]

must be allowed to depend on both `L_t` and `N_t`, and may be distorted by `c` and `o`.

3. Under orthokeratology provenance with unresolved washout or contamination, the refractive channel may be noncanonical for fit-dependent structural interpretation even if a numerical refractive reading exists.

4. `mixed_unharmonized` device lineage is outside fit-dependent canonical interpretation unless later harmonized explicitly.

### 2.4 Canonical versus noncanonical observations

Define a canonicality indicator

\[
\chi_{\mathrm{can}}(d,p,c,o)\in\{0,1\}
\]

by

\[
\chi_{\mathrm{can}}(d,p,c,o)=1
\]

only if:

- the measured channels match the active regime requirements;
- `c = complete` when `SER` is used canonically;
- `d` is device-compatible for the intended analysis cell;
- `o` does not indicate unresolved orthokeratology washout or optical contamination.

This indicator does not create new dynamics. It only gates whether the observation operator supports fit-dependent interpretation.

## 3. Formal Exposure-Memory Object `E_t^(m)`

### 3.1 Path-valued definition

For modality `m`, define the modality-specific exposure memory up to month `t` as the truncated provenance-bearing history

\[
E_t^{(m)}
:=
\Big\{
(s,u_s^{(m)},r_s^{(m)})
\;:\;
0 \le s \le t
\Big\},
\]

where:

- `u_s^{(m)}` is effective exposure at month `s`;
- `r_s^{(m)}` is any modality-specific provenance annotation relevant to interpretation, such as start/stop status, adherence evidence, switching, washout, or contamination flags.

This is the most conservative formal definition. It is exact, it does not add a latent state, and it preserves the fact that exposure memory in v1 is a deterministic functional of observed or curated history.

### 3.2 Scalar memory summaries

When a scalar summary is useful, define an auxiliary deterministic functional

\[
\bar E_t^{(m)}
:=
\sum_{s=0}^{t}\kappa_m(t-s)\,u_s^{(m)},
\]

with kernel `kappa_m(r) >= 0` and `sum_{r=0}^\infty \kappa_m(r) < \infty`.

Important reading rule:

- `bar E_t^(m)` is an auxiliary provenance summary.
- It is not part of the canonical state `x_t`.
- Different kernels may be useful operationally, but no universal modality-specific kernel is frozen in `P1`.

### 3.3 Relation to the hybrid-memory reading of the model

The hybrid-memory interpretation is then:

- endogenous dynamic memory is carried by `C_t`;
- exogenous exposure memory is carried by `E_t^(m)` or a deterministic summary derived from it;
- orthokeratology adds a direct refractive pathway through `beta_N`, so refractive memory need not equal structural memory.

## 4. Formal Admissible Sets

### 4.1 State admissibility at month `t`

Let

\[
\mathcal X_{\mathrm{ad}}(t)
:=
\Big\{
x=(L,C,N)\in\mathbb R^3
:
L>0,\;
g_{em}(a_t)+\mu_t-C \ge 0
\Big\}.
\]

This is the minimal state-admissible set in `P1`.

If finite-horizon bounds `[\underline C_t,\overline C_t]` and `[\underline N_t,\overline N_t]` are available, define the sharpened admissible set

\[
\mathcal X_{\mathrm{ad}}^{\sharp}(t)
:=
\Big\{
(L,C,N)\in\mathcal X_{\mathrm{ad}}(t)
:
\underline C_t \le C \le \overline C_t,\;
\underline N_t \le N \le \overline N_t
\Big\}.
\]

### 4.2 Child-specific admissible parameter set `Theta_i`

For eye-series `i`, define

\[
\vartheta_i := (L_{0,i},N_{0,i},\mu_{0,i},q_{eff,i},\xi_i).
\]

The admissible child-specific set is

\[
\Theta_i
:=
\Big\{
\vartheta_i :
L_{0,i}>0,\;
N_{0,i}\in\mathbb R,\;
\mu_{0,i}\in[\underline\mu,\overline\mu],\;
q_{eff,i}\in[\underline q,\overline q],\;
\xi_i\in[\underline\xi,\overline\xi],\;
C_{0,i}=q_{eff,i}\big(L_{0,i}-L_{em}(a_0)\big)+\xi_i\beta_C^\top u_0,
\;
x_t(\vartheta_i)\in\mathcal X_{\mathrm{ad}}(t)\ \forall t\le T
\Big\}.
\]

Here `[\underline\mu,\overline\mu]`, `[\underline q,\overline q]`, and `[\underline\xi,\overline\xi]` are the frozen child-level physiological boxes from the v1 population layer.

### 4.3 Regime- and data-conditioned feasible set

Given observed data `Y_i`, provenance path `M_i`, and active regime `R`, define the feasible set

\[
\mathcal F_i^{(R)}(Y_i,M_i)
:=
\Big\{
\vartheta_i \in \Theta_i :
Y_i \text{ is compatible with }
H_{d,p,c,o},
\text{ the residual tolerance, and the regime-}R
\text{ reporting ceiling}
\Big\}.
\]

This is the set-valued inferential object used later for robust dominance and abstention.

## 5. Propositions and Proof Status

### Proposition 1. Latent structural monotonicity

**Status:** `proved`

If `x_t` follows the canonical recurrence and

\[
g_{em}(a_t)+\mu_t-C_t \ge 0
\quad \text{for all } t=0,\dots,T-1,
\]

then the latent axial trajectory is nondecreasing:

\[
L_{t+1}\ge L_t
\quad \text{for all } t.
\]

Moreover, if `L_0>0`, then `L_t>0` for all `t`.

**Proof.**

From the recurrence,

\[
L_{t+1}-L_t = \Delta\big(g_{em}(a_t)+\mu_t-C_t\big),
\]

with `\Delta = 1` month. The assumption implies `L_{t+1}-L_t >= 0`. By induction, `L_t` is nondecreasing. Since `L_0>0` and only nonnegative increments are added, `L_t>0` for all `t`. QED.

### Proposition 2. Explicit finite-horizon bounds for `C_t`

**Status:** `proved`

Suppose there exists `\bar\delta_L(T) >= 0` such that

\[
|L_t-L_{em}(a_t)| \le \bar\delta_L(T)
\quad \text{for } t=0,\dots,T,
\]

and `u_t in [0,1]^5`. Then

\[
|C_t|
\le
\rho_C^t |C_0|

+
\big(1-\rho_C^t\big)
\Big(
q_{eff}\,\bar\delta_L(T) + \xi\,\|\beta_C\|_1
\Big)
\quad \text{for } t=0,\dots,T.
\]

**Proof.**

Take absolute values in the recurrence:

\[
|C_{t+1}|
\le
\rho_C |C_t|
+
(1-\rho_C)
\Big(
q_{eff}|L_t-L_{em}(a_t)| + \xi |\beta_C^\top u_t|
\Big).
\]

Because `u_t in [0,1]^5`, one has `|\beta_C^\top u_t| <= \|\beta_C\|_1`. The assumed bound on `|L_t-L_{em}(a_t)|` gives

\[
|C_{t+1}|
\le
\rho_C |C_t|
+
(1-\rho_C)B_C,
\qquad
B_C := q_{eff}\bar\delta_L(T)+\xi\|\beta_C\|_1.
\]

Unrolling the scalar affine recursion yields

\[
|C_t|
\le
\rho_C^t|C_0| + (1-\rho_C^t)B_C.
\]

QED.

### Proposition 3. Explicit finite-horizon bounds for `N_t`

**Status:** `proved`

Suppose there exists `\bar n_ref(T) >= 0` such that

\[
|n_{ref}(a_t,K_t)| \le \bar n_{ref}(T)
\quad \text{for } t=0,\dots,T,
\]

and `u_t in [0,1]^5`. Then

\[
|N_t|
\le
\rho_N^t|N_0|
+
\big(1-\rho_N^t\big)\bar n_{ref}(T)
+
\frac{1-\rho_N^t}{1-\rho_N}\,\kappa_N\|\beta_N\|_1
\quad \text{for } t=0,\dots,T.
\]

**Proof.**

From the recurrence,

\[
|N_{t+1}|
\le
\rho_N |N_t|
+
(1-\rho_N)|n_{ref}(a_t,K_t)|
+
\kappa_N |\beta_N^\top u_t|.
\]

Using `u_t in [0,1]^5` gives `|\beta_N^\top u_t| <= \|\beta_N\|_1`, hence

\[
|N_{t+1}|
\le
\rho_N |N_t|
+
(1-\rho_N)\bar n_{ref}(T)
+
\kappa_N\|\beta_N\|_1.
\]

Unrolling the affine recursion yields the stated bound. QED.

### Proposition 4. Conditional preservation of admissibility

**Status:** `proof sketch`

Assume:

1. `\vartheta_i \in \Theta_i`;
2. the forcing terms satisfy the boundedness assumptions of Propositions 2 and 3 on `0:T`;
3. the structural monotonicity constraint

\[
g_{em}(a_t)+\mu_t-C_t \ge 0
\]

holds throughout `0:T-1`.

Then the rollout remains in the sharpened admissible set

\[
x_t \in \mathcal X_{\mathrm{ad}}^{\sharp}(t)
\quad \text{for all } t \le T,
\]

with interval bounds generated by Propositions 2 and 3.

**Proof sketch.**

Use induction over `t`. Positivity and nondecreasing behavior of `L_t` follow from Proposition 1. Bounds on `C_t` and `N_t` follow from Propositions 2 and 3. Because `\vartheta_i \in \Theta_i` already enforces admissible initialization and pathwise structural monotonicity, the next state remains in the state-admissible set. The statement is conditional because boundedness of the forcing terms must be available on the chosen horizon. QED.

### Proposition 5. Refractive-only orthokeratology cannot identify structural slowing

**Status:** `proof sketch`

Consider regime `A` with refractive-only observations and orthokeratology exposure such that `\beta_N^{OK} \neq 0`. Then structural slowing in `L_t` is not identifiable from refractive observations alone.

**Proof sketch.**

Under refractive-only observation, the measured channel is of the form

\[
y_t^{SER}
=
\big(H_{d,p,c,o}(x_t,w_t)\big)_{SER}
+ \varepsilon_t,
\]

whose ideal component depends on the combination `-\gamma_L L_t + N_t`. Therefore the observation does not reveal `L_t` and `N_t` separately. For any small perturbation sequence `\delta_t` that preserves admissibility, define

\[
L_t' = L_t + \delta_t,
\qquad
N_t' = N_t + \gamma_L \delta_t.
\]

Then the ideal refractive output is unchanged:

\[
-\gamma_L L_t' + N_t'
=
-\gamma_L L_t + N_t.
\]

Under orthokeratology, the direct optical/corneal channel enters through `\beta_N^{OK} \neq 0`, so refractive behavior can change without uniquely determining structural change. Because regime `A` does not include axial length, there is no independent structural anchor capable of eliminating this equivalence class. Thus structural slowing is not identifiable from refractive-only orthokeratology data. A full theorem would require a fully specified operator family `H_{d,p,c,o}` and residual model; the present statement is therefore kept as a proof sketch rather than as a stronger global-identifiability theorem. QED.

## 6. Robust Dominance and Abstention

### 6.1 Scenario rollouts

Let `s` denote a future control scenario on horizon `H`, and let

\[
L_{T+H}^{(s)}(\vartheta_i)
\]

be the final axial length obtained by rolling out the deterministic model from the observed prefix up to `T` using admissible parameterization `vartheta_i`.

### 6.2 Robust structural dominance

Given the feasible set `\mathcal F_i^{(R)}(Y_i,M_i)`, scenario `s_a` robustly structurally dominates scenario `s_b` at horizon `H` if

\[
\sup_{\vartheta_i \in \mathcal F_i^{(R)}(Y_i,M_i)}
\Big(
L_{T+H}^{(s_a)}(\vartheta_i)
-
L_{T+H}^{(s_b)}(\vartheta_i)
\Big)
\le 0.
\]

If a nonzero margin `delta > 0` is desired, define

\[
s_a \prec_{\mathrm{rob},\delta} s_b
\iff
\sup_{\vartheta_i \in \mathcal F_i^{(R)}}
\Big(
L_{T+H}^{(s_a)}(\vartheta_i)
-
L_{T+H}^{(s_b)}(\vartheta_i)
\Big)
\le -\delta.
\]

Important boundary note:

- `delta = 0` is mathematically well-defined.
- No journal-facing clinical materiality threshold `delta > 0` is frozen in v1.
- Robust dominance is therefore a structural ordering concept, not a clinical-superiority claim.

### 6.3 Abstention

The model should abstain from scenario ordering when any of the following holds:

1. `\mathcal F_i^{(R)}(Y_i,M_i) = \emptyset`;
2. the active regime does not support the parameter or ranking claim requested;
3. provenance gates fail, for example noncanonical cycloplegia or unresolved orthokeratology washout/contamination;
4. there exists at least one scenario pair `(s_a,s_b)` and two feasible elements `vartheta_i^{(1)}, vartheta_i^{(2)}` such that the ordering flips:

\[
L_{T+H}^{(s_a)}(\vartheta_i^{(1)}) < L_{T+H}^{(s_b)}(\vartheta_i^{(1)})
\]

but

\[
L_{T+H}^{(s_a)}(\vartheta_i^{(2)}) > L_{T+H}^{(s_b)}(\vartheta_i^{(2)}).
\]

Abstention is therefore a mathematically disciplined output, not a model failure.

## 7. Identifiability by Regimes `A/B/C/D`

| regime | minimum observation surface | state components anchored directly | child-level quantities potentially reportable | quantities not structurally identifiable | status |
|---|---|---|---|---|---|
| `A` | cycloplegic `SER` only | none of `L_t` or `N_t` separately | refractive offset summary; downgraded forecast only | `L_0`, `q_eff`, `mu_0`, `xi`, structural slowing under ortho-k | `supported ceiling` |
| `B` | `SER + K` | partial support for refractive decomposition through `K_t` | improved refractive interpretation relative to `A`; still downgraded structural reading | direct individual structural identification equivalent to `AL`-enabled regimes | `supported ceiling` |
| `C` | `SER + AL` | `L_0` directly; `N_0` via output relation | net drive and, with informative spacing, local support for `q_eff` | `xi` when effective exposure does not vary informatively | `supported ceiling` |
| `D` | `SER + AL + treatment history` | same as `C`, plus exposure-conditioned interpretation | all of `C` plus `xi` in principle if exposure variation and provenance are informative | full separation of adherence from responsivity; global uniqueness is not guaranteed | `supported ceiling` |

### Operational conjectures about identifiability

- `operational conjecture 1`: canonical multimodal initialization contracts `\mathcal F_i^{(R)}` without changing the underlying dynamics.
- `operational conjecture 2`: regime `D` with sufficiently informative exposure variation can produce practically useful contraction of `xi`, even when point identifiability remains imperfect.

These conjectures are consistent with the repo design but are not proved here.

## 8. Failure Modes and Falsifiers

### Core falsifiers

| failure mode | target of falsification | reading |
|---|---|---|
| Canonical AL-enabled series repeatedly require `g_em(a_t)+mu_t-C_t < 0` to fit observed progression. | latent structural monotonicity and admissibility assumptions | counts directly against the current structural rollout constraint |
| Informative canonical fits repeatedly drive `q_eff <= 0` or to a practically nonpositive edge. | feedback interpretation of the `C_t` channel | counts against the sign structure of the fast inhibitory term |
| Structural AL response remains absent in canonical regime `D` despite informative treatment variation and closed adherence/provenance. | usefulness of the child-level structural-response scalar `xi` | weakens the current child-level personalization hypothesis |
| Canonical orthokeratology episodes show systematic residual structure in `AL` that cannot be absorbed without new latent states or violating admissibility. | adequacy of the present three-state closure under direct optical/corneal separation | counts against the sufficiency of the v1 state-space closure |

### Important model-weakening signals

| signal | implication |
|---|---|
| Repeated need for child-specific `rho_C`, `rho_N`, or free `C_0` in canonical data | suggests the current v1 closure is too rigid, though not by itself a formal falsifier of the deterministic core |
| Consistent improvement of fit only after introducing explicit rebound/washout latent states | suggests the hybrid-memory interpretation is incomplete for some modalities or time scales |
| No meaningful contraction of feasible sets when moving from regime `A/B` to `C/D` under canonical provenance | weakens the practical observability claims motivating the regime ladder |

### What is not a falsifier by itself

- sparse-data non-identifiability;
- abstention in provenance-degraded settings;
- device-stratum incompatibility;
- unresolved supplementary threshold for robust scenario margins.

These are expected boundaries of the current formulation, not scientific failures of the base theory.
