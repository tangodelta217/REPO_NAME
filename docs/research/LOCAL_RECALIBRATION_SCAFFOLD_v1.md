# Local Recalibration Scaffold v1

## Purpose

Definir un workflow explícito para futura recalibración local del operating point y de partes limitadas de la manifold poblacional sin usar todavía un dataset real y sin fingir validación externa.

Este scaffold es infraestructura y gobierno de proceso. No cambia:

- `frozen_population_v1.json`
- ecuaciones del core
- claims de validez externa

## Evidence Established

- La capa poblacional v1 es un `operating point` congelado, no una norma clínica universal.
- El runtime canónico sigue siendo mensual, determinista y con `AL` como endpoint estructural primario.
- La provenance line-by-line de términos congelados ya existe y permite distinguir `design_choice` de superficies más evidence-backed.
- Cualquier recalibración local futura necesitará visitas reales, deidentificadas y canónicas; el scaffold no sustituye esa cohorte.
- Site/device qualification, harmonization observacional y starter packet piloto deben estar cerrados antes de plantear recalibración local real.

## Working Hypothesis

- La primera recalibración local futura debería centrarse en partes del operating point/manifold observacional antes que en firmas terapéuticas o claims comparativos.
- Un workflow explícito y fail-closed evita que un ajuste exploratorio se lea como validación clínica o como sustitución del freeze canónico.

## Design Decision

- El template operativo vive en `configs/recalibration/population_recalibration_template.yaml`.
- El helper del scaffold vive en `src/myopia_twin/population/recalibration_scaffold.py`.
- Los estados del workflow quedan limitados a:
  - `not_enough_data`
  - `dry_run_only`
  - `ready_for_recalibration`
- El workflow siempre puede emitir un `recalibration_report_placeholder` como artefacto de planificación, incluso cuando no hay datos suficientes.
- El scaffold separa explícitamente:
  - requisitos canónicos de input
  - filtros de canonicality
  - artefactos previos obligatorios
  - familias candidatas de primera ola
  - familias explícitamente fuera de primera ola

## Speculation

- Qué tamaño de cohorte real será suficiente para una recalibración local estable sigue abierto; este scaffold no inventa sample size clínico.
- Qué subset exacto de parámetros podrá moverse con seguridad dependerá de identifiabilidad, mezcla de dispositivos y calidad de la cohorte real.

## Canonical Inputs Required

El workflow futuro requerirá, como mínimo:

- cohorte longitudinal real, deidentificada y permitida para investigación
- entradas canónicas `patient_longitudinal` o derivables desde `pilot_visit`
- lineage congelado del prior y versión explícita del operating point
- evidencia cerrada de:
  - `site_device_qualification`
  - `device_harmonization_policy`
  - `pilot_site_starter_packet`
- resumen de cobertura canónica por sujeto y por visita
- reporte de exclusiones por canonicality/QC

## Canonicality Filters Required

Antes de cualquier recalibración local real se exigirán, como mínimo:

- `AL` presente para la ruta estructural
- provenance instrumental cerrada por modalidad usada
- exclusión de `mixed_device_unharmonized`
- exclusión de `washout_incomplete`
- exclusión de `ortho_k_optical_contamination`
- exclusión de `cycloplegia_incomplete` cuando `SE` vaya a informar la recalibración
- preferencia `same_device_same_software`; los casos degradados pueden quedar en cola de análisis, no en set primario
- mínimo analizable de `2` visitas longitudinalmente interpretables por sujeto
- `3+` visitas como preferible cuando sea factible

## Site/Device Prerequisites

Antes de una recalibración local real deben estar cerrados:

- `SITE_DEVICE_QUALIFICATION_v1`
- policy machine-readable de harmonization
- starter packet de sitio
- inventario de dispositivos resoluble a `site_device_id`
- evidencia de que los casos usados no dependen de correcciones numéricas inventadas entre stacks

## Workflow Outputs

### `dry_run_only`

Salida esperable cuando:

- existe el scaffold, los manifests frozen y la política de sitio están definidos;
- no hay cohorte real adjunta;
- o aún faltan artefactos locales cerrados.

### `not_enough_data`

Salida esperable cuando:

- sí existe cohorte real adjunta;
- pero la cobertura canónica real no alcanza para plantear recalibración local seria.

El scaffold no fija un tamaño de muestra clínico; sólo declara insuficiencia cuando faltan sujetos canónicos o visitas longitudinalmente interpretables.

### `ready_for_recalibration`

Salida esperable cuando:

- artefactos previos están cerrados;
- existe cohorte real deidentificada;
- y la cobertura canónica mínima está presente.

Esto no significa recalibración ejecutada ni validación externa completada.

### `recalibration_report_placeholder`

Artefacto de planificación que puede emitirse siempre para dejar explícitos:

- gating de entrada
- familias candidatas
- familias prohibidas por ahora
- claims aún bloqueados

## Candidate Families For First Recalibration Wave

Podrían considerarse primero, cuando exista cohorte real adecuada:

- `reference.L_em_family`
- `reference.SE_em_family`
- `reference.keratometry_reference_D`
- `reference.se_keratometry_slope_D_per_D`

Lectura correcta:

- son partes del operating point/manifold y de la referencia observacional;
- su movimiento potencial sigue siendo local y research-only;
- no convierten el modelo en validado externamente.

## Families Not For First Wave

No deberían abrirse en primera ola:

- `beta_C_signature`
- `beta_N_signature`
- bibliotecas de sensibilidad como si fueran verdad clínica
- `rho_C`
- `rho_N`
- `lambda_mu`
- cajas duras `child_parameter_box.*`

Razón:

- mezclan dinámica, identifiabilidad y semántica terapéutica demasiado pronto;
- son más propensas a sobreclaim si se mueven con cohortes locales pequeñas o heterogéneas.

## Claims Still Prohibited After The Scaffold

Incluso con el scaffold cerrado siguen prohibidos:

- claims de validación externa ya lograda
- claims de readiness clínica
- claims de eficacia comparativa definitiva
- uso de sintético como evidencia de recalibración real
- reinterpretar el operating point local como norma universal
- tratar una posible recalibración local como autorización para clinical decision support

## Operational Boundary

Qué ya puede hacerse:

- validar el template YAML
- evaluar readiness documental y de canonicality declarada
- producir un placeholder report
- dejar explícita la cola de prerequisitos antes de tocar priors

Qué sigue requiriendo datos reales:

- decidir si hay cobertura suficiente
- ajustar parámetros/local manifold
- medir estabilidad del ajuste
- comparar contra freeze canónico
- cualquier claim de transporte o validación externa
