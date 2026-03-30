# Clinical Protocol v1

## Purpose

Este documento congela el boundary clínico-operativo mínimo del paquete v1 para:

- captura longitudinal;
- fit restringido C/D;
- reporting auditable;
- contrafactuales model-conditioned de investigación.

No cambia ecuaciones ni parámetros congelados.

## Target Population

- miopía axial pediátrica típica;
- rango operativo aproximado 6-15 años;
- uso interno de investigación.

## Out Of Scope

- miopía sindrómica, patológica o de inicio muy precoz;
- despliegue clínico asistencial;
- recomendación terapéutica automatizada;
- claims de eficacia comparativa definitiva.

## Minimum Valid Visit For Canonical Pipeline

Para que una visita sea elegible para uso canónico en el pipeline longitudinal v1, debe cerrar:

- SE con cicloplejía explícitamente confirmada;
- AL por ojo cuando se pretenda régimen C/D;
- provenance observacional crítica por dispositivo;
- estado observacional de orto-k cuando exista uso actual o reciente.

Campos concretos:

- `eyes[*].cycloplegia_flag`
- `environment_context`
- `refraction_context`
- `device_session_context`
- `device_metadata`
- `ortho_k_status`

## Regime Policy

- `A`: SE solo; permitido para clasificación, no para fit individual.
- `B`: SE + K; permitido para clasificación, no para fit individual.
- `C`: SE + AL con provenance canónica suficiente.
- `D`: SE + AL + tratamiento con provenance canónica suficiente.

La clasificación por régimen no autoriza por sí sola el fit. La visita también debe pasar el gating observacional.

## Visit-Level Blocking Conditions

Bloquean fit individual canónico:

- `cycloplegia_incomplete`
- `noncanonical_refraction`
- `washout_incomplete`
- `ortho_k_optical_contamination`
- `mixed_device_without_harmonization`
- falta de `device_metadata`, `software_version`, `measurement_order`, `time_of_day_local` u `operator_code`

## Nonblocking But Traceable Conditions

Se conservan como warnings, no como aprobación silenciosa:

- `mixed_device_session`
- `software_changed_since_previous_visit`
- `device_harmonization_required`
- `missing_keratometry`
- `partial_eye_coverage`
- `environment_context_missing_passthrough_defaults`

## Environment Context Boundary

`environment_context` se captura y se devuelve para auditoría, pero no operacionaliza `u_ENV` en v1 rc1.

Campos:

- `outdoor_time_band`
- `near_work_band`
- `light_exposure_context`
- `school_intensity_proxy`

## Reporting Contract

Los reportes JSON deben exponer:

- régimen detectado;
- `low_confidence_reasons`;
- `non_identifiability_causes`;
- provenance suficiente para auditar por qué una visita fue soportada o bloqueada.

`low_confidence_reasons` debe leerse como unión de:

- flags del clasificador clínico;
- flags de baja confianza del fitter.

## Related Documents

- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`
- `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`
