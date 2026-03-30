# Unit Ledger

## Scope

Este ledger fija el significado operacional de simbolos y units del nucleo canonico P1.

No cambia ecuaciones.
No agrega estados latentes.
No convierte decisiones de runtime en evidencia clinica.

La jerarquia obligatoria sigue siendo:

- `evidence_established`
- `working_hypothesis`
- `design_decision`
- `speculation`

## Time Base

- `Delta = 1 month`
- `12 months = 1 year`
- `a_t` se expresa en `year`
- la malla interna es mensual aunque las visitas externas sean irregulares

## Canonical Ledger

| Symbol | Runtime names | Units | Class | Role | Operational note |
| --- | --- | --- | --- | --- | --- |
| `Delta` | `dt_months` | `month` | `design_decision` | internal step | Canonical value is `1 month`. |
| `a_t` | `age_years` | `year` | `design_decision` | exogenous grid coordinate | Age at the start of each monthly step. |
| `K_t` | `keratometry_D` | `D` | `design_decision` | exogenous refractive input | Observed when available, otherwise closed to `K_ref`. |
| `x_t` | `MinimalState` | `mixed` | `design_decision` | state vector | Canonical state is `[L_t, C_t, N_t]^T`. |
| `L_t` | `axial_length_mm` | `mm` | `evidence_established` | structural state | Primary structural endpoint. |
| `C_t` | `inhibition_mm_per_month` | `mm/month` | `working_hypothesis` | fast state | Effective inhibitory signal on structural growth. |
| `N_t` | `refractive_offset_D` | `D` | `working_hypothesis` | refractive state | Non-axial refractive component. |
| `u_t` | `ControlVector` | `dimensionless` | `design_decision` | control | Effective exposure already weighted by adherence. |
| `L_em(a)` | `emmetropic_axial_length` | `mm` | `design_decision` | frozen reference | Operating-point axial manifold. |
| `g_em(a)` | `emmetropic_growth_mm_per_month` | `mm/month` | `design_decision` | frozen reference | Monthly structural growth along `L_em`. |
| `SE_em(a)` | `emmetropic_se_reference_D` | `D` | `design_decision` | frozen reference | Refractive reference along the manifold. |
| `n_ref(a, K)` | `non_axial_reference_D` | `D` | `design_decision` | frozen reference | Refractive reference for `N_t`; not a velocity. |
| `gamma_L` | `gamma_L_D_per_mm` | `D/mm` | `design_decision` | population parameter | Local operating-point AL->SE slope. |
| `rho_C` | `rho_C` | `dimensionless` | `design_decision` | population parameter | Monthly discrete persistence of `C_t`. |
| `rho_N` | `rho_N` | `dimensionless` | `design_decision` | population parameter | Monthly discrete persistence of `N_t`. |
| `lambda_mu` | `lambda_mu_per_year` | `1/year` | `design_decision` | population parameter | Slow decay rate of `mu_t` with age in years. |
| `mu_0` | `mu0_mm_per_month` | `mm/month` | `working_hypothesis` | child parameter | Baseline slow excess structural drive. |
| `mu_t` | `excess_drive_mm_per_month` | `mm/month` | `design_decision` | derived child term | `mu_0 * exp(-lambda_mu * (a_t - a_0))`. |
| `q_eff` | `q_eff_per_month` | `1/month` | `working_hypothesis` | child parameter | Effective feedback gain. |
| `xi` | `xi`, `response_gain_mm_per_month` | `mm/month` | `working_hypothesis` | child parameter | Absolute structural treatment-response magnitude. |
| `beta_C` | `beta_C`, `beta_C_signature` | `dimensionless` | `design_decision` | population parameter | Relative structural signature only. |
| `beta_N` | `beta_N`, `beta_N_signature` | `dimensionless` | `design_decision` | population parameter | Direct optical/corneal signature. |
| `kappa_N` | `kappa_N`, `optical_nuisance_scale_D` | `D` | `design_decision` | population parameter | Refractive scale applied to `beta_N`. |

## Closed Relations

### `mu_t`

`mu_t = mu_0 * exp(-lambda_mu * (a_t - a_0))`

- `mu_0` is `mm/month`
- `lambda_mu` is `1/year`
- `a_t - a_0` is `year`
- therefore `mu_t` remains `mm/month`

### `xi` and `beta_C`

The structural treatment term is:

`xi * beta_C^T * u_t`

- `xi` is `mm/month`
- `beta_C` is `dimensionless`
- `u_t` is `dimensionless`
- therefore the full term is `mm/month`

Interpretation:

- `beta_C` fixes only the relative signature
- `xi` carries the absolute child-level structural magnitude
- this is a design closure, not a clinical efficacy claim

### `a_t`

Between visit ages `a_i` and `a_{i+1}`:

- interval months = `round(12 * (a_{i+1} - a_i))`
- internal monthly ages = `a_i + k/12` for `k = 0..m_i-1`

This is the canonical interpolation rule shared by runtime modules.

### `K_t`

`K_t` is:

- exogenous
- observed when available
- piecewise constant over the current interval
- replaced by `K_ref` only when missing and the runtime needs to evaluate `n_ref(a_t, K_t)`

`K_t` enters only the refractive reference path `n_ref(a_t, K_t)` in the canonical core.

## Hard Safety Notes

- No PHI in ledgers, tests or examples.
- Do not rewrite `beta_C` as absolute clinical efficacy.
- Do not turn monthly interpolation or `K_ref` fallback into evidence claims.
- Do not claim causal treatment effects from model-conditioned counterfactuals.
