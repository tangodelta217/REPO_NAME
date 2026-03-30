# Pilot Site Starter Packet v1

## Purpose

Empaquetar un starter packet operativo, desidentificado y validable para apertura de sitio en captura piloto.

El packet no cambia el core, no introduce PHI y no reclama readiness clínica. Su función es alinear:

- inventario instrumental del sitio;
- templates de visita piloto;
- QC/provenance mínimos;
- secuencias ortho-k washout/recovery;
- excepciones de cicloplejía;
- linkage mínimo de adverse events.

## Evidence Established

- El par clínico canónico sigue siendo `AL + cycloplegic refraction`.
- La provenance instrumental crítica debe quedar serializada por visita.
- Los cambios de stack/software se clasifican y degradan o bloquean; no se corrigen numéricamente.
- `SE/K` pueden quedar bloqueados por ortho-k mientras `AL` sigue siendo estructuralmente interpretable si su provenance está cerrada.
- Si un dato crítico no existe, el starter packet debe usar `unknown` o `not_captured`, no inventarlo.

## Working Hypothesis

- Un packet de sitio con templates tipados reduce drift entre captura piloto, bundle raw, loader, QC y observation runtime.
- Un conjunto pequeño de templates cubre la mayoría de rutas críticas del repo antes de abrir un onboarding más ambicioso.

## Design Decision

- El contrato agregador del starter packet es `data/schemas/pilot_site_packet.schema.json`.
- Los templates de visita basal y seguimiento son payloads válidos de `pilot_visit.schema.json`, no una ontología separada.
- El packet incluye sidecars templateados para:
  - `cycloplegia_exception`
  - `ortho_k_washout_sequence`
  - `adverse_event_link`
- La validación del packet exige:
  - consistencia de `site_id` y `study_subject_id`
  - baseline/follow-up válidos bajo `pilot_visit.schema.json`
  - `quality_flags` serializados sin huecos
  - inventario suficiente para resolver los `site_device_id` usados en las visitas
  - linkage AE mínimo consistente con `event_ids`

## Speculation

- El packet no prueba equivalencia cuantitativa entre dispositivos ni sustituye un programa de pilot qualification real.
- El packet no es un adapter EHR ni una capa de ingestión externa.

## Templates Included

- `site_inventory_template.json`
- `baseline_visit_template.json`
- `followup_visit_template.json`
- `ortho_k_washout_sequence_template.json`
- `cycloplegia_exception_template.json`
- `adverse_event_link_template.json`

## Critical Routes Covered

- inventario de dispositivos del sitio y `site_device_id` resolubles
- visita basal canónica con `AL/SER/K`, provenance y `quality_flags`
- visita de seguimiento canónica con adherencia, fuente de adherencia e instrumentación de captura
- excepción de cicloplejía documentada y desidentificada
- secuencia ortho-k con `washout_status`, `washout_hours`, contaminación óptica y recuperación nativa
- linkage mínimo de adverse event a visita y sidecar
- serialización explícita de `unknown` / `not_captured` cuando aplique

## What The Packet Does Not Do

- no contiene PHI;
- no recomienda terapia;
- no abre integraciones EHR;
- no aplica correcciones numéricas de harmonization;
- no eleva el repo a clinical decision support.

## Runtime Surfaces

- `src/myopia_twin/io/pilot_site_packet.py`
- `src/myopia_twin/io/qc_rules.py`
- `src/myopia_twin/io/pilot_transform.py`
- `src/myopia_twin/io/patient_schema.py`

## Operational Use

Lectura correcta:

- el sitio puede copiar estos templates y reemplazar identificadores sintéticos por identificadores deidentificados del estudio;
- cada template mantiene explícitos los campos críticos para que `loader`, `QC` y `patient_longitudinal` no tengan que adivinar;
- cualquier vacío honesto debe quedar como `unknown` o `not_captured`.
