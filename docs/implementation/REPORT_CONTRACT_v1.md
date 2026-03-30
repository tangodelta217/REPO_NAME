# Report Contract v1

## Alcance

Este contrato define una salida estable, auditable y reutilizable para:

- CLI;
- notebooks;
- una UI futura no web en esta fase.

No cambia el núcleo matemático ni la política de inferencia. Solo fija cómo se exponen los resultados del ajuste y del bloque contrafactual.

## Contratos JSON

- `data/schemas/fit_result.schema.json`
- `data/schemas/counterfactual_report.schema.json`

`Design Decision`

- Los nombres de archivo legacy de schema se conservan por bajo churn, pero la verdad pública actual es:
  - `fit_result.schema.json` = contrato público de fit con `status` canónico support-aware;
  - `counterfactual_report.schema.json` = contrato público canónico de `reporting/output_contract`, aunque el filename siga siendo legacy.

Los schemas de reporte permanecen en `draft-07` por compatibilidad con el runtime actual. El repositorio usa una policy bilingüe explícita:

- `patient_longitudinal` en `draft/2020-12`;
- `pilot_visit`, `fit_result` y `counterfactual_report` en `draft-07`.

La gobernanza de esta mezcla queda fijada por `docs/adr/ADR-0011-schema-dialect-and-naming-normalization.md`.

## Reglas de lectura

- El bloque de ajuste se reporta por ojo.
- `L0` y `N0` se reportan como `anchored_from_observation`, no como parámetros libres.
- Los parámetros poblacionales congelados se listan en `fixed`.
- Cuando exista nombre canonico fijado por `spec/`, el reporte expone ese nombre como primario y conserva el nombre legacy en `deprecated_aliases`.
- El ranking contrafactual usa `final_axial_length_mm` como criterio estructural primario.
- `SE` se conserva en el reporte, pero no gobierna el ranking porque orto-k mantiene un canal óptico directo.
- El reporte contrafactual expone dos capas distintas:
  - referencia puntual determinista del mejor miembro admisible;
  - decisión robusta sobre el conjunto admisible con estado `evaluable`, `gray_zone` o `abstain`.

## Campos mínimos

### Fit report

- datos observados usados en el ajuste;
- `status` público canónico: `supported`, `low_confidence`, `unsupported_for_individual_fit` o `data_quality_blocked`;
- `fit_support_status` y `set_valued_support_status` para impedir bypass semántico del soporte interno;
- régimen detectado;
- parámetros `anchored`, `fitted` y `fixed`;
- `fit_quality`;
- `set_valued_fit_summary` con intervalo admisible finito sobre la grilla vigente;
- `identifiability_warnings`;
- `low_confidence_reasons` como unión de clasificador clínico + fitter;
- `environment_context` por visita como passthrough auditable;
- `forecast_12_24_36m`;
- `non_identifiability_causes`;
- disclaimers;
- `traceability`.

### Counterfactual report

- `contract_version = counterfactual-output-contract-v1`;
- estado basal del escenario contrafactual;
- `status` público canónico: `supported`, `low_confidence`, `unsupported_for_individual_fit` o `data_quality_blocked`;
- `fit_support_status` y `set_valued_support_status` para impedir bypass semántico;
- `observed_data`;
- `fitted_or_fixed_parameters`;
- `counterfactual_scenarios`;
- `ranking` con `robust_counterfactual_status` y bloqueo explícito de ranking individual cuando no hay soporte;
- `fit_summary`;
- `source_observed_environment_context` como passthrough auditable desde la última visita observada;
- `warnings_and_disclaimers` con la misma semántica de baja confianza del fitter;
- disclaimers;
- `traceability`.

## Trazabilidad campo -> módulo

Cada JSON incluye un bloque `traceability` que apunta al módulo productor principal de cada campo. La idea no es repetir toda la cadena de llamada, sino dejar claro qué módulo debe auditarse cuando un campo cambie.

## Reglas adicionales cerradas en rc1

- `observed_data_used` debe exponer también `refraction_class`, `cycloplegia_status` y `observational_quality_flags`.
- `low_confidence_reasons` no puede cambiar de semántica entre fit y contrafactual.
- `robust_counterfactual_decision.status` es el campo que gobierna si un ranking puntual puede leerse como interpretable.
- El criterio de ranking contrafactual queda gobernado por `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`.

## Cutover Notes

- `src/myopia_twin/report/counterfactual_report.py` queda como shim explícito hacia `src/myopia_twin/reporting/output_contract.py`.
- `src/myopia_twin/cli/report_patient.py` ya debe consumir la capa canónica `reporting/`.
- El nombre de archivo `counterfactual_report_*.json` se conserva en la CLI por compatibilidad operativa, pero el payload ya no es el contrato legacy.

## Disclaimers congelados

- `research_use_only_not_for_clinical_decision_making`
- `population_layer_is_a_frozen_operating_point_not_an_external_normative_reference`
- `beta_C_is_relative_and_must_not_be_interpreted_as_absolute_clinical_efficacy`
- `orthokeratology_refractive_signal_can_include_a_direct_optical_channel`
- `counterfactual_rankings_are_model_conditioned_not_clinically_settled`
