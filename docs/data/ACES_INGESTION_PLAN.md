# ACES Ingestion Plan

## Purpose

Preparar una ruta de ingestión para `ACES / Anyang Childhood Eye Study` sin descargar ni mezclar datos privados.

El objetivo inmediato es dejar:

- schema placeholder de extracto autorizado;
- adapter placeholder hacia `patient_longitudinal`;
- tests de validación y mapping;
- documentación operativa para una futura solicitud real.

## Boundary

- Este repo no incluye datos reales de ACES.
- El adapter solo acepta un extracto autorizado que ya venga preparado según el contrato placeholder.
- Si faltan campos necesarios para el payload canónico, el adapter falla y no rellena silenciosamente.
- Si el extracto contradice la secuencia longitudinal mínima, la cycloplegia declarada o el lineage de dispositivos, el adapter falla explícitamente.

## Files

- `src/myopia_twin/external/aces_adapter.py`
- `data/external/schemas/aces_longitudinal.schema.json`
- `examples/external/aces_placeholder_extract.json`

## Source-to-Canonical Mapping

| ACES extract field | Canonical target | Policy |
|---|---|---|
| `source_patient_id` | `patient_id` | passthrough |
| `date_of_birth` | `date_of_birth` | passthrough if available |
| `sex` | `sex` | passthrough |
| `ethnicity_bucket` | `ethnicity_bucket` | passthrough if available |
| `parental_myopia_count` | `parental_myopia_count` | required |
| `visit_date` | `visit_date` | required |
| `cycloplegia_status=complete` | `refraction_context.cycloplegia_status=complete` | canonical SER allowed |
| `cycloplegia_status!=complete` | `refraction_context.refraction_class=noncanonical` | blocks canonical SER |
| `eyes[].axial_length_mm` | `eyes[].axial_length_mm` | passthrough if present |
| `eyes[].spherical_equivalent_cycloplegic_D` | same | required |
| `eyes[].keratometry_D` | `eyes[].keratometry_D` | passthrough if present |
| `device_metadata` | `device_metadata` | passthrough if provided |
| `device_metadata` + visits previas | `device_session_context` | inferred when possible; contradictions fail |
| missing treatment provenance | `treatment.class="unknown"` | intentional, no invented treatment history |

## Why `treatment.class = "unknown"`

ACES es prioritario para:

- priors
- onset/premyopia
- natural history
- external validation

No se está tratando aquí como un dataset terapéutico con provenance canónica completa. Por eso el adapter no inventa `observation` si el extracto autorizado no documenta tratamiento.

## Readiness Checklist Before Real Ingestion

1. Confirmar vía de acceso y acuerdo de uso.
2. Confirmar tabla o export autorizado con identificador de paciente, fecha o edad por visita, sexo y parental myopia.
3. Confirmar si el extracto lleva `AL`, `cycloplegic SER` y `K/corneal`.
4. Confirmar si se dispone de metadata de dispositivo suficiente para provenance.
5. Confirmar si hay historia terapéutica utilizable o si debe seguir en `unknown`.
6. Correr el adapter sobre una muestra controlada y validar contra `patient_longitudinal.schema.json`.

## What Can Be Done Now

- mantener schema y tests vivos;
- refinar el mapping contract;
- preparar un manifiesto de variables solicitadas;
- construir fixtures vacíos o synthetic-compatible para CI.
- validar orden de visitas, duplicados de ojo y coherencia mínima de cycloplegia/device lineage.

## What Still Needs Permission

- cualquier dato paciente-nivel real;
- cualquier tabla con identificadores o fechas reales;
- cualquier ingestión fuera del placeholder autorizado.
