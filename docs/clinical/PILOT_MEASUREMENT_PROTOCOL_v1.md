# Pilot Measurement Protocol v1

## Scope

Este protocolo congela cómo debe capturarse una visita del piloto para que pueda entrar al pipeline clínico canónico de v1 sin cambiar:

- el núcleo matemático;
- los priors congelados;
- la política de inferencia por régimen.

Artefactos y documentos relacionados:

- `data/schemas/patient_longitudinal.schema.json`
- `data/schemas/pilot_visit.schema.json`
- `src/myopia_twin/io/patient_loader.py`
- `src/myopia_twin/io/regime_classifier.py`
- `src/myopia_twin/io/qc_rules.py`

- `docs/clinical/PILOT_VISIT_SCHEDULE_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_POLICY_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
- `docs/implementation/OBSERVATION_OPERATOR_SPEC.md`

## Truth Labels

### Evidence Established

- AL es el endpoint estructural primario.
- La refracción ciclopléjica es la salida clínica refractiva canónica cuando existe cierre de cicloplejía.
- El estado interno no es la observación; la provenance del acto de medición importa.
- Ortho-k puede contaminar SE/K por un canal óptico/corneal directo sin invalidar automáticamente la interpretabilidad estructural de AL.

### Working Hypothesis

- La provenance observacional cerrada reduce sobreclaim y mejora auditabilidad.
- Dos visitas longitudinalmente interpretables son el mínimo operativo para uso longitudinal, y tres o más son preferibles cuando sea factible.

### Design Decision

- El repo exige el par clínico canónico `AL + cycloplegic refraction` para uso model-conditioned canónico.
- El repo prefiere same-device longitudinal y flaggea mixed-device explícitamente.
- El repo bloquea fit canónico cuando falta cierre explícito de cicloplejía, provenance instrumental crítica o cierre operativo de ortho-k.
- Las modalidades experimentales y sidecars no sustituyen al par canónico.

### Speculation

- Cualquier threshold horario o tolerancia clínica universal no congelada por policy del repo o por protocolo local.
- La idea de que una visita no canónica pierde todo valor auditivo o descriptivo.

## Canonical Clinical Pair

La pareja clínica canónica del repo es:

- `AL` como endpoint estructural primario;
- `cycloplegic refraction` como salida refractiva canónica secundaria.

Lectura correcta:

- `AL` es obligatoria para uso model-conditioned canónico;
- `SE` sólo es canónica cuando `cycloplegia_status = complete` y la visita no cae en no-canonicality por provenance;
- `K` y otros sidecars pueden capturarse y ser útiles para observación, QC o restricciones auxiliares, pero no reemplazan al par `AL + cycloplegic refraction`.

## Visit Cadence

El repo no congela ventanas universales de calendario por mes dentro de este protocolo.

Sí congela dos reglas operativas tomadas de `docs/clinical/PILOT_VISIT_SCHEDULE_v1.md`:

- mínimo analizable: `2` visitas longitudinalmente interpretables;
- preferible cuando sea factible: `3` o más visitas.

Las ventanas exactas de baseline y follow-up siguen siendo una decisión del protocolo local o del IRB del sitio.

## Measurement Sequence

Orden operativo recomendado por visita:

1. confirmar contexto terapéutico y posible uso actual o reciente de orto-k;
2. cerrar el estado de cicloplejía de la refracción;
3. registrar `AL` y refracción ciclopléjica, y si existe queratometría, con provenance por dispositivo;
4. serializar metadatos de operador, software, hora local y orden de medida;
5. declarar si la visita es canónica o no canónica para uso model-conditioned.

## Required Observational Metadata

Cada visita del contrato longitudinal debe poder resolver, explícitamente o por derivación auditable, estos campos:

- `environment_context.outdoor_time_band`
- `environment_context.near_work_band`
- `environment_context.light_exposure_context`
- `environment_context.school_intensity_proxy`
- `refraction_context.refraction_class`
- `refraction_context.cycloplegia_status`
- `device_session_context.mixed_device_with_previous_visits`
- `device_session_context.software_changed_since_previous_visit`
- `device_metadata[*].software_version`
- `device_metadata[*].operator_code`
- `device_metadata[*].measurement_order`
- `device_metadata[*].time_of_day_local`
- `ortho_k_status.current_or_recent_use`
- `ortho_k_status.washout_status`
- `ortho_k_status.washout_hours`
- `ortho_k_status.optical_contamination_status`

## Cycloplegia Gate

Lectura canónica para v1:

- `cycloplegia_status = complete` y `cycloplegia_flag = true` en las medidas usadas para el fit permiten uso canónico de SE.
- `partial`, `none` o `unknown` bloquean el fit individual canónico aunque la visita siga almacenándose.
- El bloqueo debe quedar visible como `cycloplegia_incomplete`; no debe absorberse silenciosamente como ruido.

## Ortho-K Gate

No se fija aquí un threshold clínico universal nuevo.

La policy versionada del repo vive en:

- `docs/clinical/ORTHO_K_WASHOUT_POLICY_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`

Y separa explícitamente:

- interpretabilidad estructural de `AL`;
- canonicality refractiva;
- canonicality corneal/topográfica.

Se exige que el sitio declare:

- si hubo uso actual o reciente;
- si el washout está `complete`, `incomplete`, `unknown` o `not_applicable`;
- cuántas `washout_hours` existen cuando estén disponibles;
- si existe contaminación óptica `none`, `possible`, `present` o `unknown`.

Bloquean uso canónico:

- `washout_status = incomplete`
- `optical_contamination_status = possible`
- `optical_contamination_status = present`
- `current_or_recent_use = true` con refracción marcada como `canonical` pero sin cierre `complete`

Lectura correcta:

- `AL` puede seguir siendo estructuralmente interpretable si su provenance está cerrada;
- `SE` y `K` no deben tratarse como nativos durante `on_treatment`, `early_washout` o `unresolved_washout`;
- el threshold runtime por defecto de `72` horas es una `design decision` del repo, parametrizable y no universal.

## Device Provenance Gate

Para uso model-conditioned canónico, la visita debe registrar provenance suficiente por dispositivo:

- fabricante y modelo;
- versión de software;
- identificador del dispositivo del sitio;
- código de operador;
- orden de medida;
- hora local de adquisición;
- estado de harmonización.

Sin ese cierre, la visita puede conservarse para auditoría, pero no debe certificarse como input canónico del fitter.

## Same-Device Preference And Mixed-Device Flagging

Regla operativa:

- usar el mismo stack de biometría axial y refracción a través de la serie cuando sea factible;
- si cambia el stack, declararlo explícitamente en `device_session_context.mixed_device_with_previous_visits`;
- si cambia software o firmware relevante, declararlo en `device_session_context.software_changed_since_previous_visit`;
- si el stack mixto no tiene cierre suficiente, marcar `harmonization_status = mixed_unharmonized`.

Lectura correcta:

- `same-device` es preferencia operativa, no condición universal de verdad clínica;
- `mixed-device` no invalida por sí solo una visita, pero exige revisión de harmonización;
- `mixed_unharmonized` sí bloquea uso model-conditioned canónico.

## Environment Context Capture

`environment_context` debe capturarse como metadata pasiva y auditable.

No fija nuevos thresholds y no debe reinterpretarse como activación ya operacionalizada del canal `u_ENV`.

## Quality Flags And Canonicality

Toda visita debe serializar en `quality_flags` los flags derivados por el runtime.

Flags derivados relevantes:

- `canonical_refraction`
- `noncanonical_refraction`
- `device_metadata_recorded`
- `software_version_recorded`
- `operator_recorded`
- `measurement_order_recorded`
- `time_of_day_recorded`
- `adherence_source_recorded`
- `mixed_device_session`
- `software_changed_since_previous_visit`
- `device_harmonization_required`
- `washout_incomplete`
- `ortho_k_optical_contamination`
- `missing_axial_length`
- `missing_keratometry`
- `partial_eye_coverage`
- `cycloplegia_incomplete`
- `refraction_device_role_missing`
- `axial_length_device_role_missing`
- `keratometry_device_role_missing`

Bloqueantes operativos principales para uso model-conditioned canónico:

- `noncanonical_refraction`
- `cycloplegia_incomplete`
- `washout_incomplete`
- `ortho_k_optical_contamination`
- `missing_axial_length`
- falta de cierre de provenance instrumental crítica
- `mixed_unharmonized`

Warnings no bloqueantes por sí solos:

- `mixed_device_session`
- `software_changed_since_previous_visit`
- `device_harmonization_required`
- `missing_keratometry`
- `partial_eye_coverage`

## Canonical vs Noncanonical Capture

Se permite capturar visitas no canónicas para:

- auditoría;
- análisis descriptivo;
- revisión clínica del site.

No se permite:

- tratarlas como equivalentes a visitas canónicas en C/D;
- ocultar el motivo de no canonicality;
- usar una mejoría refractiva post orto-k como si fuera evidencia estructural.

## Governance Of Experimental Modalities

Modalidades o sidecars experimentales, por ejemplo:

- `AL/CR`
- placeholders `OCT` o coroides
- otras capas multimodales auxiliares

pueden capturarse si están claramente etiquetadas y con provenance cerrada.

No deben:

- sustituir `AL + cycloplegic refraction` como par clínico canónico;
- entrar por defecto en ranking individualizado;
- presentarse como evidencia estructural primaria;
- ocultar un bloqueo observacional del par canónico.

## Brief Changelog

- Se integró explícitamente el par clínico canónico `AL + cycloplegic refraction`.
- Se añadieron same-device preference, mixed-device flagging, cadence operativa del piloto y ledger de quality flags alineado con `src/myopia_twin/io/qc_rules.py`.
- Se enlazó la policy versionada de ortho-k washout/stabilization y la gobernanza de modalidades experimentales.
