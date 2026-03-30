# Frozen Prior Provenance v1

## Purpose

Este documento consolida la lectura humana del artefacto machine-readable:

- `data/priors/frozen_population_v1_provenance.json`
- `data/priors/frozen_population_v1.provenance.json`

Su función no es duplicar todo el JSON ni volverlo texto narrativo libre, sino dejar trazable:

- qué prior o familia está congelado;
- por qué se congeló ahora;
- bajo qué clase epistemológica debe leerse;
- qué fuente interna canónica gobierna su semántica.

Los snapshots numéricos siguen viviendo en:

- `data/priors/frozen_population_v1.json`
- `data/priors/frozen_population_v1_provenance.json`
- `data/priors/frozen_population_v1.provenance.json`

Este documento evita repetir números fuera de esas fuentes para no introducir drift.

## Source Of Truth

La provenance congelada de v1 debe leerse contra:

- `spec/POPULATION_LAYER_v1.md`
- `spec/MATH_MODEL_v1.md`
- `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md`
- `docs/adr/ADR-0007-time-base-and-units-closure.md`
- `docs/research/PRIOR_PROVENANCE_SCHEMA_v1.md`
- `data/priors/frozen_population_v1.json`
- `data/priors/frozen_population_v1_provenance.json`
- `data/priors/frozen_population_v1.provenance.json`

## Truth Hierarchy

### Evidence Established

- AL es la salida estructural primaria del repo.
- El grid interno es mensual discreto.
- Orto-k necesita un canal óptico/corneal directo separado.

### Working Hypothesis

- Un operating point poblacional congelado basta para Paper 2, synthetic stress tests y MVP restringido.
- La magnitud absoluta de respuesta estructural debe vivir en `xi`, no en `beta_C`.
- Las bibliotecas de sensibilidad sirven para robustez y falsificación, no para claims clínicos asentados.

### Design Decision

- La capa poblacional v1 queda congelada y versionada.
- `L_em(a)`, `g_em(a)`, `SE_em(a)` y `n_ref(a,K)` quedan cerradas como familias operativas.
- `rho_C`, `rho_N`, `gamma_L`, `lambda_mu`, `beta_C`, `beta_N` y las cajas fisiológicas del niño quedan fijados para simulación e inferencia restringida.

### Speculation

- transporte clínico externo por sitio, etnia, dispositivo o cohorte;
- equivalencia entre operating point v1 y norma clínica universal;
- interpretación de las bibliotecas `beta_C` como ranking clínico definitivo.

## How To Read The Freeze Ledger

Cada fila del manifiesto canónico `data/priors/frozen_population_v1_provenance.json` debe cerrar, como mínimo:

- el objeto congelado;
- sus unidades;
- su `source_type`;
- su `statement_class`;
- su `why_frozen_now`.

La intención no es afirmar certeza clínica total, sino impedir deriva silenciosa de:

- unidades;
- base temporal;
- origen de cada prior o familia derivada;
- motivo de congelamiento;
- frontera entre evidencia, hipótesis y diseño.

## Freeze Ledger

### Operating Domain And Reference Anchors

| Prior or family | Units | Source type | Statement class | Why frozen now | Canonical source |
|---|---|---|---|---|---|
| `reference.age_min_years` | `year` | `operating_point_freeze` | `design_choice` | Bounded age domain for reproducible simulation and fitting. | `spec/POPULATION_LAYER_v1.md` |
| `reference.age_max_years` | `year` | `operating_point_freeze` | `design_choice` | Reject unsupported extrapolation outside the accepted pediatric range. | `spec/POPULATION_LAYER_v1.md` |
| `reference.age_anchor_years` | `year` | `operating_point_freeze` | `design_choice` | Keep the closed-form reference families anchored to one auditable age. | `spec/POPULATION_LAYER_v1.md` |
| `reference.emmetropic_axial_anchor_mm` | `mm` | `operating_point_freeze` | `design_choice` | Give synthetic experiments and constrained initialization one reproducible axial anchor. | `spec/POPULATION_LAYER_v1.md` |
| `reference.emmetropic_axial_asymptote_mm` | `mm` | `operating_point_freeze` | `design_choice` | Close the axial reference family with a bounded asymptote and derivative. | `spec/POPULATION_LAYER_v1.md` |
| `reference.emmetropic_axial_rate_per_year` | `1/year` | `operating_point_freeze` | `design_choice` | Fix the speed of approach to the axial asymptote for reproducibility and tests. | `spec/POPULATION_LAYER_v1.md` |
| `reference.emmetropic_se_anchor_D` | `D` | `operating_point_freeze` | `design_choice` | Couple the refractive baseline to the structural reference family. | `spec/POPULATION_LAYER_v1.md` |
| `reference.emmetropic_se_age_slope_D_per_year` | `D/year` | `operating_point_freeze` | `design_choice` | Keep a stable refractive reference trend for auditable initialization and observation. | `spec/POPULATION_LAYER_v1.md` |
| `reference.keratometry_reference_D` | `D` | `operating_point_freeze` | `design_choice` | Provide a single keratometric anchor for the non-axial reference family. | `spec/POPULATION_LAYER_v1.md` |
| `reference.se_keratometry_slope_D_per_D` | `D/D` | `operating_point_freeze` | `design_choice` | Keep a simple explicit keratometric correction without adding states. | `spec/POPULATION_LAYER_v1.md` |

### Derived Reference Families And Nominal Dynamics

| Prior or family | Units | Source type | Statement class | Why frozen now | Canonical source |
|---|---|---|---|---|---|
| `reference.L_em_family` | `mm` | `derived_family` | `design_choice` | Give simulation, initialization, and local analysis one canonical structural reference family. | `spec/POPULATION_LAYER_v1.md` |
| `reference.g_em_family` | `mm/month` | `derived_family` | `design_choice` | Close the structural growth term on the monthly grid with explicit units. | `docs/adr/ADR-0007-time-base-and-units-closure.md` |
| `reference.SE_em_family` | `D` | `derived_family` | `design_choice` | Keep a stable refractive operating point without hidden conventions. | `spec/POPULATION_LAYER_v1.md` |
| `reference.n_ref_family` | `D` | `derived_family` | `design_choice` | Close the non-axial refractive reference used in the `N_t` update. | `docs/adr/ADR-0007-time-base-and-units-closure.md` |
| `nominal_population.gamma_L_D_per_mm` | `D/mm` | `operating_point_freeze` | `design_choice` | Avoid hidden observation degrees of freedom in fitter and synthetic stack. | `spec/POPULATION_LAYER_v1.md` |
| `nominal_population.rho_C` | `dimensionless` | `operating_point_freeze` | `design_choice` | Keep `rho_C` frozen and unit-closed per monthly step. | `docs/adr/ADR-0007-time-base-and-units-closure.md` |
| `nominal_population.rho_N` | `dimensionless` | `operating_point_freeze` | `design_choice` | Preserve a fixed discrete persistence for `N_t` and forbid freeing it per child. | `docs/adr/ADR-0007-time-base-and-units-closure.md` |
| `nominal_population.lambda_mu_per_year` | `1/year` | `operating_point_freeze` | `design_choice` | Make the `mu_t` decay law explicit without process noise or extra states. | `spec/POPULATION_LAYER_v1.md` |
| `nominal_population.beta_C_signature` | `dimensionless` | `operating_point_freeze` | `design_choice` | Freeze a default structural signature while preserving the no-overclaim rule on efficacy. | `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md` |
| `nominal_population.beta_N_signature` | `dimensionless` | `operating_point_freeze` | `design_choice` | Preserve the direct optical channel of ortho-k and prevent refractive change from being read as purely structural. | `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md` |
| `nominal_population.optical_nuisance_scale_D` | `D` | `operating_point_freeze` | `design_choice` | Keep the observational optical channel explicit while `beta_N` stays dimensionless. | `spec/POPULATION_LAYER_v1.md` |
| `nominal_population.reference_alias_tree` | `mixed` | `serialization_alias` | `design_choice` | Acknowledge the duplicated serialization of the reference tree without inventing new science. | `data/priors/frozen_population_v1.json` |

### Child-Level Hard Boxes

| Prior or family | Units | Source type | Statement class | Why frozen now | Canonical source |
|---|---|---|---|---|---|
| `child_parameter_box.mu0_min_mm_per_month` | `mm/month` | `operating_point_freeze` | `design_choice` | Avoid unsupported or non-physiological structural-drive solutions. | `spec/POPULATION_LAYER_v1.md` |
| `child_parameter_box.mu0_max_mm_per_month` | `mm/month` | `operating_point_freeze` | `design_choice` | Prevent runaway structural-drive estimates in sparse-data fitting. | `spec/POPULATION_LAYER_v1.md` |
| `child_parameter_box.q_eff_min_per_month` | `1/month` | `operating_point_freeze` | `design_choice` | Keep `q_eff` inside an explicit monthly stability box. | `docs/adr/ADR-0007-time-base-and-units-closure.md` |
| `child_parameter_box.q_eff_max_per_month` | `1/month` | `operating_point_freeze` | `design_choice` | Close `q_eff` on the monthly grid for fitter and simulation stability. | `docs/adr/ADR-0007-time-base-and-units-closure.md` |
| `child_parameter_box.response_gain_min_mm_per_month` | `mm/month` | `operating_point_freeze` | `design_choice` | Keep `xi` bounded below while `beta_C` remains relative and dimensionless. | `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md` |
| `child_parameter_box.response_gain_max_mm_per_month` | `mm/month` | `operating_point_freeze` | `design_choice` | Keep `xi` explicit, bounded, and separated from `beta_C`. | `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md` |

Nota operativa:

- `response_gain_mm_per_month` es el alias runtime de `xi`; su congelamiento no autoriza reinterpretar `beta_C` como magnitud absoluta de eficacia clínica.

### Sensitivity Libraries

| Prior or family | Units | Source type | Statement class | Why frozen now | Canonical source |
|---|---|---|---|---|---|
| `beta_C_sensitivity_library.class_agnostic_default` | `dimensionless` | `sensitivity_library` | `design_choice` | Provide a reproducible default key for structural sensitivity analysis in Paper 2. | `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md` |
| `beta_C_sensitivity_library.weak_ranked_structural` | `dimensionless` | `sensitivity_library` | `working_hypothesis` | Support controlled misspecification and sensitivity analysis without changing the core math. | `spec/POPULATION_LAYER_v1.md` |
| `beta_C_sensitivity_library.no_environment_effect` | `dimensionless` | `sensitivity_library` | `working_hypothesis` | Freeze a versioned sensitivity toggle for the environment channel. | `spec/POPULATION_LAYER_v1.md` |

## Practical Interpretation

- `operating_point_freeze` indica un valor congelado para reproducibilidad v1, no una verdad clínica universal.
- `derived_family` indica una familia analítica cerrada sobre el operating point congelado.
- `serialization_alias` no añade ciencia; sólo cierra auditabilidad de export.
- `sensitivity_library` indica variantes permitidas para análisis y falsificación, no claims comparativos definitivos.

## Boundary

La existencia de esta provenance no autoriza:

- liberar parámetros poblacionales a nivel niño;
- reinterpretar `beta_C` como eficacia clínica absoluta;
- usar las bibliotecas de sensibilidad como ranking clínico asentado;
- convertir el JSON congelado en norma clínica externa.

## Brief Changelog

- Se promovió `data/priors/frozen_population_v1_provenance.json` como manifiesto canónico machine-readable para runtime.
- Se dejó `data/priors/frozen_population_v1.provenance.json` como compatibilidad explícita para referencias previas.
- Se integró el ledger completo de priors congelados con referencia explícita a `why_frozen_now`.
- Se mantuvo la separación entre evidencia establecida, hipótesis de trabajo, decisión de diseño y especulación.
- Se evitó duplicar snapshots numéricos fuera del JSON y su provenance para no introducir drift documental.
