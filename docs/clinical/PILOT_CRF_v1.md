# PILOT CRF v1

## Objetivo

Este CRF operativo convierte el piloto clínico en un contrato auditable para captura de visitas compatibles con:

- `data/schemas/pilot_visit.schema.json`
- `data/schemas/pilot_device_metadata.schema.json`
- `data/schemas/pilot_adverse_event.schema.json`
- `src/myopia_twin/io/qc_rules.py`

No cambia el núcleo matemático. Solo fija cómo se captura provenance, calidad y eventos para decidir si una visita es apta para uso model-conditioned.

## Identificadores permitidos

- `study_subject_id`
- `site_id`
- `visit_id`

Regla:

- usar solo identificadores desidentificados;
- no registrar nombre, fecha de nacimiento completa, dirección, teléfono ni cualquier PHI directa.

## Bloques obligatorios por visita

### 1. Visit header

- `visit_date`
- `visit_order`
- `patient_age_years`

### 2. Refraction context

- `refraction_class`: `canonical` o `noncanonical`
- `cycloplegia_status`: `complete`, `partial`, `none`, `unknown`
- `time_of_day_band`
- `canonical_deviation_reason`

Regla:

- si `refraction_class = canonical`, `canonical_deviation_reason` debe ser `null`;
- si `refraction_class = noncanonical`, debe existir una razón explícita.

### 3. Device session context

- `mixed_device_with_previous_visits`
- `software_changed_since_previous_visit`

Estos campos no sustituyen los metadatos por dispositivo. Son banderas de sesión para harmonization review.

### 4. Device metadata

Registrar una entrada por modalidad usada:

- `axial_length`
- `refraction`
- `keratometry` si estuvo disponible

Campos obligatorios por dispositivo:

- `manufacturer`
- `model`
- `software_version`
- `site_device_id`
- `operator_code`
- `measurement_order`
- `time_of_day_local`
- `harmonization_status`

### 5. Treatment and adherence

- `current_treatment_class`
- `adherence_band`
- `source_of_adherence`
- `ortho_k_status`

`source_of_adherence` debe ser explícito incluso cuando no aplique:

- usar `not_applicable` si la visita está en observación y no existe concepto operativo de adherencia.

### 6. Eye measurements

Por ojo:

- `eye`
- `spherical_equivalent_D`
- `axial_length_mm`
- `keratometry_D`

`axial_length_mm` y `keratometry_D` pueden ser `null` para reflejar captura incompleta, pero eso debe quedar reflejado en `quality_flags` y en QC.

## Quality Flags obligatorios

`quality_flags` debe serializar todas las banderas derivadas por `src/myopia_twin/io/qc_rules.py`.

Flags operativos:

- `canonical_refraction`
- `noncanonical_refraction`
- `device_metadata_recorded`
- `software_version_recorded`
- `measurement_order_recorded`
- `time_of_day_recorded`
- `adherence_source_recorded`
- `operator_recorded`
- `mixed_device_session`
- `software_changed_since_previous_visit`
- `device_harmonization_required`
- `ortho_k_optical_contamination`
- `washout_incomplete`
- `missing_axial_length`
- `missing_keratometry`
- `partial_eye_coverage`
- `cycloplegia_incomplete`

Regla:

- si el contexto de la visita activa una bandera derivable, esa bandera debe aparecer en `quality_flags`;
- omitir una bandera derivada convierte la visita en no auditable y bloquea su uso model-conditioned.

## Canonical vs noncanonical refraction

Lectura operativa:

- `canonical`: refraction apta para uso model-conditioned si además no se activan reglas QC bloqueantes;
- `noncanonical`: se puede capturar y conservar, pero bloquea el uso model-conditioned canónico.

Ejemplos de causas de no canonicality:

- cicloplejía incompleta o ausente;
- orto-k reciente sin washout cerrado;
- desvío protocolario;
- provenance incompleta de orden, hora o software.

## Archivos de ejemplo

- `examples/pilot_visit_example.json`
- `examples/pilot_adverse_event_example.json`
