# Counterfactual Output Contract v1

Este contrato fija la salida canónica del motor contrafactual como `model-conditioned` y `non-causal`.

## Principios

- El ranking primario usa `axial_length_primary`.
- `SE` se co-reporta, pero no gobierna el ranking estructural.
- Los outputs separan siempre:
  - `observed_data`
  - `fitted_or_fixed_parameters`
  - `counterfactual_scenarios`
  - `ranking`
  - `warnings_and_disclaimers`
- `A/B` no emiten ranking individualizado.
- Modalidades experimentales quedan fuera del ranking por defecto.

## Estatus finales

- `supported`: el caso soporta ranking individualizado, el fit puntual es util y la decision robusta es `evaluable`.
- `low_confidence`: existe motor contrafactual runnable, pero la lectura individualizada queda degradada por set-valued spread, warnings de identificabilidad o decision robusta no puntual.
- `unsupported_for_individual_fit`: el regimen o el contrato observacional no soportan ranking individualizado por definicion del canon.
- `data_quality_blocked`: la causa principal es bloqueo de calidad/provenance en vez de falta estructural de regimen.

## Cutover Operativo

- La CLI pública `report_patient` debe emitir este contrato como salida por defecto.
- `src/myopia_twin/report/counterfactual_report.py` queda solo como shim de compatibilidad explícita hacia este contrato.
- El nombre de archivo `counterfactual_report_*.json` puede mantenerse temporalmente por bajo churn, pero el payload canónico es `counterfactual-output-contract-v1`.
- `source_observed_environment_context`, `fit_support_status` y `set_valued_support_status` se preservan para evitar bypass semántico del soporte interno.

## Ortokeratology

Para ortho-k el output separa tres capas:

- `predicted_structural_effect`
- `predicted_direct_optical_effect`
- `combined_output_projection`

La separacion se implementa como descomposicion operativa del modelo: misma dinamica estructural y misma historia de control, con el canal directo `beta_N` apagado solo para aislar la proyeccion estructural. Esto es una `design decision` del repo, no una verdad clinica universal.

## Guardrails

- `beta_C` se expone solo como firma relativa congelada.
- El contrato incluye guardrails machine-readable para impedir leer `beta_C` como eficacia clinica absoluta.
- Los disclaimers deben dejar claro que el output no es una estimacion causal ni una recomendacion clinica.
