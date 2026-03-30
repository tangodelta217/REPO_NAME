# Generation R Ingestion Plan

## Purpose

Preparar `Generation R` como target europeo realista del repo sin descargar datos protegidos ni sobredescribir acceso o variables no verificadas.

En esta pasada, `Generation R` queda preparado como:

- `placeholder_ready`
- `validation_only_collaboration_extract`
- no `open raw`
- no `patient_longitudinal` mapping frozen

## Boundary

- Este repo no incluye datos reales de `Generation R`.
- La cohorte sigue siendo de acceso por `collaboration`, no descarga abierta.
- El placeholder de esta pasada valida un extracto mínimo de colaboración, pero no convierte todavía a `patient_longitudinal`.
- Si la colaboración real entrega un extracto con otra semántica temporal o de sampling, el adapter canónico deberá redefinirse con evidencia concreta del extracto autorizado.

## Evidence Established

- La página oficial de colaboración publica una ruta formal de colaboración.
- Fuentes publicadas reportan en niños:
  - `axial length`
  - `corneal radius`
  - `cycloplegic autorefraction` a los 9 años
  - muestreo no uniforme de refracción ciclopléjica a los 6 años
  - `eye MRI` en subprogramas/oleadas específicas

Fuentes primarias / oficiales:

- https://generationr.nl/researchers/collaboration/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6002955/

## Working Hypothesis

- Un extracto de colaboración útil para el repo probablemente pueda definirse alrededor de:
  - `study_wave`
  - `age_years`
  - `axial_length_mm`
  - `corneal_radius_mm`
  - `spherical_equivalent_cycloplegic_D` cuando exista
  - `refraction_sampling_frame`
  - `cycloplegia_status`
  - sidecars multimodales básicos

Esto sigue siendo hipótesis operativa hasta ver un extracto autorizado.

## Design Decision

- El repo declara `Generation R` como `placeholder_ready` porque ya tiene:
  - plan de ingestión
  - schema mínimo machine-readable
  - módulo importable de validación placeholder
- El placeholder es **validation-only**.
- No se congela aún mapping a `patient_longitudinal` porque faltan detalles críticos del extracto real:
  - si habrá `exam_date` o solo `age_years`
  - si la refracción se entrega para todos los niños o solo submuestras por wave
  - si el extracto separa claramente `noncycloplegic` vs `cycloplegic`
  - cómo se serializan multimodal sidecars y provenance instrumental

## Known Variables vs TBD

### Known from sources

- `axial_length_mm`: yes
- `corneal_radius_mm`: yes
- `cycloplegic spherical equivalent`: yes at least in reported 9-year subsamples
- `study wave / age-based follow-up`: yes
- `eye MRI availability`: yes in reported subprograms

### Hypothetical extract fields chosen by repo for placeholder validation

- `source_child_id`
- `study_wave`
- `age_years`
- `axial_length_sampling_frame`
- `corneal_sampling_frame`
- `refraction_sampling_frame`
- `multimodal_sidecars.eye_mri_available`

Estos campos son decisiones de diseño del placeholder, no prueba de que el extracto real vendrá exactamente así.

### Explicitly TBD

- `exam_date`
- `device lineage`
- `operator/session metadata`
- historia de tratamiento utilizable
- granularidad de imagen multimodal reutilizable
- cualquier mapeo canónico a `patient_longitudinal`

## Placeholder Files

- `docs/data/GENERATION_R_INGESTION_PLAN.md`
- `data/external/schemas/generation_r_extract.schema.json`
- `src/myopia_twin/external/generation_r_adapter.py`
- `examples/external/generation_r_placeholder_extract.json`

## Why There Is No Canonical Mapping Yet

El repo exige un bridge honesto a `patient_longitudinal`.

Para `Generation R`, hoy no está justificado congelar ese bridge porque no sabemos con precisión suficiente:

- qué columna temporal real entregará la colaboración;
- qué subset tiene refracción ciclopléjica por wave;
- si habrá fields de provenance observacional comparables a los del piloto del repo.

Por eso el adapter actual valida el extracto placeholder y falla con `NotImplementedError` si se intenta convertir.

## Suggested Collaboration Request Surface

Solicitar de forma conservadora:

1. diccionario de variables del subcohorte oftálmico pediátrico;
2. confirmación de waves con `AL`, `CR` y `cycloplegic refraction`;
3. confirmación de si la refracción ciclopléjica es `all examined`, `subsample` o `clinically indicated subset` por wave;
4. confirmación de disponibilidad de `exam_date` o edad exacta por visita;
5. confirmación de disponibilidad de sidecars multimodales reutilizables;
6. restricciones de uso, publicación y redistribución.

## What Can Be Done Now

- mantener vivo el schema de colaboración placeholder;
- validar extractos sintéticos o vacíos contra ese contrato;
- preparar correo y paquete de solicitud de colaboración;
- seguir refinando el bridge solo cuando exista extracto autorizado o diccionario de variables más preciso.

## What Still Needs Permission

- cualquier dato niño-nivel real;
- cualquier fecha o identificador real de participante;
- cualquier export autorizado de `Generation R`;
- cualquier mapping definitivo hacia `patient_longitudinal`.
