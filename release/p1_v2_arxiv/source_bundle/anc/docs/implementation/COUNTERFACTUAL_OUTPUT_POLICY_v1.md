# Counterfactual Output Policy v1

## Scope

Esta política congela cómo se exponen y ordenan las salidas contrafactuales del runtime v1.

No cambia:

- ecuaciones;
- priors congelados;
- semántica de `beta_C`, `beta_N` o `xi`.

Debe leerse junto a:

- `docs/implementation/COUNTERFACTUAL_OUTPUT_CONTRACT_v1.md`
- `src/myopia_twin/counterfactual/scenarios.py`
- `src/myopia_twin/counterfactual/runner.py`
- `src/myopia_twin/reporting/output_contract.py`
- `src/myopia_twin/reporting/render_markdown.py`

## Truth Labels

### Evidence Established

- AL es el endpoint estructural primario del proyecto.
- SE debe co-reportarse, pero puede moverse por un canal óptico/corneal directo, especialmente en ortho-k.
- Los outputs del repo son model-conditioned y no deben presentarse como inferencia causal fuerte.

### Working Hypothesis

- Un workflow set-valued con abstención preserva mejor la honestidad inferencial que un punto único forzado cuando el conjunto factible no contrae suficiente.
- La lectura contrafactual robusta puede ser más útil que el ranking puntual bajo observabilidad incompleta.

### Design Decision

- La base de ranking es `axial_length_primary`.
- `A/B` no emiten ranking individualizado.
- Las modalidades experimentales quedan fuera del ranking individualizado por defecto.
- El runtime finaliza en `supported`, `low_confidence`, `unsupported_for_individual_fit` o `data_quality_blocked`.

### Speculation

- umbral clínico universal de superioridad entre escenarios;
- equivalencia entre ranking model-conditioned y recomendación terapéutica;
- lectura de `beta_C` como eficacia clínica absoluta.

## Output Decomposition

Toda salida canónica debe separar:

- `observed_data`
- `fitted_or_fixed_parameters`
- `counterfactual_scenarios`
- `ranking`
- `warnings_and_disclaimers`

El contrato final queda congelado en `docs/implementation/COUNTERFACTUAL_OUTPUT_CONTRACT_v1.md`.

## Ranking Basis

El ranking estructural se basa en:

- `axial_length_primary`

Racional:

- AL es el endpoint estructural primario del proyecto;
- SE puede moverse por canal óptico directo, especialmente en orto-k.

`SE` debe co-reportarse, pero no gobierna el ranking estructural.

## Deterministic Tie-Breaking

Cuando varias estrategias empatan en AL final dentro de la precisión numérica del runtime actual, el orden reproducible se cierra por:

1. `final_axial_length_mm`
2. `final_spherical_equivalent_D`
3. `scenario.name`

Lectura correcta:

- este cierre es de reproducibilidad de software;
- no implica equivalencia clínica ni preferencia científica adicional.

## No Tolerance Threshold Frozen Yet

No existe todavía un umbral científico congelado para declarar:

- empate clínicamente indiferente;
- diferencia estructural material;
- superioridad modal asentada.

Por tanto:

- el JSON debe ser determinista;
- la interpretación clínica de diferencias pequeñas sigue bloqueada como claim.

## Final Status Policy

### `supported`

Se reserva para casos donde:

- el régimen soporta fit individual;
- existe `fit_result` soportado;
- el conjunto admisible no queda vacío;
- la decisión robusta es `evaluable`.

### `low_confidence`

Se usa cuando:

- el motor puede correr;
- el caso no está totalmente bloqueado;
- pero la lectura individualizada queda degradada por spread set-valued, warnings de identificabilidad, provenance warnings o decisión robusta no puntual.

### `unsupported_for_individual_fit`

Se usa cuando:

- el régimen o el contrato observacional no soportan ranking individualizado por canon;
- típicamente `A/B`, o situaciones donde el soporte estructural individual no existe aunque el pipeline no esté roto.

### `data_quality_blocked`

Se usa cuando el motivo principal es bloqueo de calidad o provenance, por ejemplo:

- `cycloplegia_incomplete`
- `noncanonical_refraction`
- `washout_incomplete`
- `ortho_k_optical_contamination`
- `mixed_device_without_harmonization`
- falta de metadatos críticos de dispositivo, software, operador o orden de medición

## Eligibility For Counterfactual Output

En la ruta pública canónica actual, la superficie user-facing debe usar:

- `supported`
- `low_confidence`
- `unsupported_for_individual_fit`
- `data_quality_blocked`

La ruta legacy de reportes queda en cuarentena histórica. Si se audita material previo al cutover, sus etiquetas eran:

- `counterfactual_completed`
- `unsupported_for_counterfactual`

## Robust Decision Surface

El contrato contrafactual expone además una decisión robusta separada:

- `evaluable`
- `gray_zone`
- `abstain`

Lectura correcta:

- `supported` significa soporte individual suficiente para emitir ranking canónico;
- `low_confidence` significa pipeline runnable pero lectura individual degradada;
- `robust_counterfactual_decision.status` indica si el ranking puntual es interpretable;
- `gray_zone` o `abstain` no son errores de software por sí solos.

## Set-Valued Basis

La base del bloque contrafactual user-facing es:

- `fit_admissible_set(...)` para resumir el conjunto admisible finito;
- `run_robust_counterfactual_ranking(...)` para construir orden parcial y abstención.

El ranking puntual que sigue apareciendo en el JSON:

- es una referencia reproducible del mejor miembro admisible;
- no debe sobreescribir la decisión robusta cuando el estado sea `gray_zone` o `abstain`.

## Regime Boundary

- `A/B` no deben emitir ranking individualizado.
- `C` puede contraer estado y producir salidas individualizadas solo si el soporte realmente cierra.
- `D` puede acotar `xi` solo cuando la historia terapéutica es informativa y el conjunto admisible contrae suficiente.
- cuando el régimen no soporta individualización, el output correcto es abstención o `unsupported_for_individual_fit`, no un ranking “aproximado”.

## Orthokeratology Decomposition

Para ortho-k el output debe separar:

- `predicted_structural_effect`
- `predicted_direct_optical_effect`
- `combined_output_projection`

Lectura correcta:

- la separación se implementa como `design decision` del repo para no confundir shift óptico con slowing estructural;
- no es una verdad clínica universal;
- no autoriza leer mejora de `SE` como evidencia estructural en ausencia de soporte adecuado.

## Governance Of Experimental Modalities

Modalidades experimentales contrafactuales o auxiliares quedan fuera del ranking individualizado por defecto.

Hoy esto incluye:

- escenarios marcados como `experimental` en `src/myopia_twin/counterfactual/scenarios.py`;
- sidecars observacionales o multimodales como `AL/CR`, OCT o placeholders de coroides.

Reglas:

- pueden exponerse para auditoría o análisis;
- no deben gobernar el ranking individualizado por defecto;
- no sustituyen el basis `axial_length_primary`;
- si se incluyen, deben quedar etiquetadas explícitamente como fuera del ranking por defecto.

## Low-Confidence Semantics

`low_confidence_reasons` en contrafactual debe heredar exactamente la misma unión usada en el fit:

- flags del clasificador;
- flags del fitter.

No debe exponer una semántica distinta según el reporte consumido.

## Disclaimers That Must Stay Frozen

- `research_use_only_not_for_clinical_decision_making`
- `ranking_is_structural_and_based_on_final_axial_length_not_on_refractive_shift`
- `orthokeratology_can_change_SE_through_a_direct_optical_channel`
- `counterfactuals_hold_child_parameters_fixed_and_only_change_control_vectors`
- `counterfactual_rankings_are_model_conditioned_not_clinically_settled`

En el contrato nuevo se mantienen además guardrails explícitos de:

- `outputs_are_model_conditioned_not_causal_effect_estimates`
- `beta_C_is_a_relative_signature_not_absolute_clinical_efficacy`
- `experimental_modalities_are_excluded_from_individualized_ranking_by_default`

## Brief Changelog

- Se alineó la policy con el contrato de salida canónico nuevo (`supported`, `low_confidence`, `unsupported_for_individual_fit`, `data_quality_blocked`).
- Se añadió separación explícita para ortho-k entre efecto estructural, óptico directo y proyección combinada.
- Se integró la gobernanza de modalidades experimentales y se reforzó el boundary no-causal/model-conditioned.
