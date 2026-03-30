# Prior Numeric Traceability v1

## Purpose

Close coefficient-level and term-level numeric lineage for the canonical runtime without changing equations or recalibrating the population layer.

This document is operational and audit-oriented.
It does not promote the frozen operating point into external clinical truth.

## Evidence Established

- The canonical core remains the three-state monthly model `x_t = [L_t, C_t, N_t]^T`.
- The population layer is frozen for the canonical runtime and already serialized in `data/priors/frozen_population_v1.json`.
- The runtime also depends on frozen terms that do not live inside that JSON:
  - time-base closure;
  - interval assimilation and age interpolation rules;
  - keratometry fallback closure;
  - baseline `C_0` closure;
  - the canonical SE observation map;
  - the monotonicity guard used in `canonical_step`.

## Working Hypothesis

- Stronger release-facing credibility requires lineage at the level of coefficients and runtime closure terms, not only family-level provenance notes.
- Making `units` and `time_basis` explicit for every frozen runtime-affecting term reduces silent drift between `spec`, docs, Python defaults, and machine-readable artifacts.

## Design Decision

- Frozen population leaves now have coefficient-level lineage in:
  - `data/priors/frozen_population_v1_lineage.json`
- Frozen runtime-only terms now have explicit lineage in:
  - `data/priors/frozen_runtime_terms_v1_lineage.json`
- `src/myopia_twin/governance/prior_lineage.py` is the canonical loader for these two manifests.
- A term is considered covered only if it carries, at minimum:
  - `symbol_or_json_path`
  - `current_value`
  - `units`
  - `time_basis`
  - `statement_class`
  - `source_type`
  - `source_ref_or_design_ref`
  - `why_frozen_now`
  - `uncertainty_note`
  - `runtime_consumers`
  - `canonical_reading`
  - `forbidden_reading`

## Coverage Summary

### Population JSON lineage

- Coverage target: every scientific leaf in `data/priors/frozen_population_v1.json`
- Coverage status: closed
- Entry count: `46`

Covered categories:

- reference anchors and rates
- nominal population coefficients
- `beta_C` coefficients coefficient-by-coefficient
- `beta_N` coefficients coefficient-by-coefficient
- child parameter box thresholds
- `beta_C` sensitivity-library coefficients coefficient-by-coefficient

Alias closure:

- the duplicated `nominal_population.reference.*` tree is covered through explicit alias paths from the canonical `/reference/*` entries

### Runtime-only lineage

- Coverage target: frozen canonical runtime terms not stored in `frozen_population_v1.json`
- Coverage status: closed
- Entry count: `13`

Covered runtime-only terms:

- `Delta`
- `MONTHS_PER_YEAR`
- `CANONICAL_TIME_STEP_YEARS`
- canonical state order
- canonical control order
- month-assimilation rule
- monthly age-interpolation rule
- piecewise-constant `K_t` rule
- `K_t -> K_ref` fallback rule
- `mu_t` law
- `C_0` closed form
- SE observation map
- structural-velocity floor at `0.0 mm/month`

## What Changed Relative To Prior Provenance

Before this pass, provenance was already strong enough to:

- cover scientific leaves;
- freeze `units`;
- record `why_frozen_now`;
- expose runtime-readable provenance.

What remained weaker:

- coefficient-level lineage for vector terms;
- explicit lineage for runtime closure terms outside the population JSON;
- one machine-readable place stating exactly which runtime consumers depend on each frozen value or rule.

This pass closes those gaps without changing numeric values.

## Explicit Design-Choice Surface

Most frozen runtime-supporting values remain `design_choice` rather than evidence-backed clinical constants.

This is intentional.

Examples:

- age-domain bounds and reference anchors
- `gamma_L`, `rho_C`, `rho_N`, `lambda_mu`, `kappa_N`
- `K_ref` and `kappa_K`
- child parameter box limits
- `Delta = 1 month`
- age assimilation and interpolation rules
- `K_t` fallback closure
- baseline `C_0` closure
- SE observation map
- monotonicity clamp at `0.0 mm/month`

The manifests now say that explicitly through:

- `statement_class`
- `evidence_backing_status`
- `uncertainty_note`
- `forbidden_reading`

## Boundary

These lineage manifests do not authorize:

- recalibration of the population layer;
- reinterpretation of `beta_C` as absolute clinical efficacy;
- reinterpretation of `beta_N` as structural slowing;
- promotion of internal time-base closure into external clinical evidence;
- release of care-facing claims.

## Validation

Validation is now expected to check:

- complete leaf coverage for `frozen_population_v1.json`
- explicit closure of runtime-only frozen terms
- non-empty `units`, `time_basis`, and `runtime_consumers`
- sync between machine-readable artifacts and the governance loader
