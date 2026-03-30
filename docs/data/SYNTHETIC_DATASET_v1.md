# Synthetic Dataset v1

## Purpose

Este contrato define el dataset sintético de alta fidelidad del repo `Myopia Digital Twin`.

Su uso permitido es:

- QA y regression testing;
- demos reproducibles;
- benchmarking del fitter;
- stress tests de abstención, provenance y semántica ortho-k;
- artefactos sintéticos para Paper 2.

Su uso no permitido es:

- evidencia clínica real;
- validación externa;
- claims de eficacia o accuracy clínica;
- sustituto de cohortes observacionales reales.

## Canon Preserved

- estado interno `x_t = [L_t, C_t, N_t]^T`
- tiempo discreto mensual `Delta = 1 month`
- AL como endpoint estructural primario
- SER como salida clínica secundaria
- sin nuevos estados latentes en v1
- sin ruido de proceso libre
- observación con provenance
- `beta_C` relativo y adimensional
- `beta_N` como canal directo ortho-k
- memoria exógena permitida fuera de `x_t`
- mezcla explícita de regímenes `A/B/C/D`

## Dataset Objects

El builder principal vive en:

- `src/myopia_twin/synthetic/cohort_builder.py`
- `src/myopia_twin/synthetic/export.py`

Los objetos de primer nivel son:

- `SyntheticDataset`
- `SyntheticPatientDataset`
- `SyntheticEyeDataset`
- `SyntheticLatentMonthRecord`
- `SyntheticObservedVisitRecord`

## What Is Generated

Por paciente:

- pseudónimo y metadatos demográficos sintéticos mínimos
- OD y OS
- edad basal dentro de la ventana operativa del repo
- parámetros niño `L0`, `N0`, `mu0`, `q_eff`, `xi`
- trayectoria latente mensual completa
- escenario de tratamiento sintético versionado
- schedule observacional sparse con régimen `A/B/C/D`

Por visita observada:

- AL, SER y K cuando el régimen/provenance lo permite
- provenance de dispositivo, software, operador y orden de sesión
- cycloplegia status
- flags ortho-k / washout / contamination
- `overall_support_status` en `supported`, `low_confidence` o `blocked`
- separación entre `observed_value` y `fit_value`

## Provenance Classes

Cada grupo de campos sintéticos se anota con:

- `evidence_backed`
- `design_choice`
- `synthetic_assumption`

Esto no convierte esos campos en evidencia clínica; solo documenta su origen epistemológico dentro del repo.

## Sidecars

El dataset puede exportar sidecars opcionales:

- `AL/CR`
- placeholders OCT/choroid

Estos sidecars:

- son restricciones auxiliares o placeholders de integración;
- no entran en la dinámica canónica;
- no deben leerse como nuevos estados latentes.

## Export Bundle

`export_synthetic_dataset(...)` escribe:

- `observed_visits.parquet`
- `latent_months.parquet`
- `synthetic_long.csv`
- `observed_visits.jsonl`
- `synthetic_observed_visit.schema.json`
- `synthetic_dataset_summary.json`
- `DATA_CARD.md`

## Validation

Antes de dar por válido el dataset, el runtime ejecuta:

- monotonicidad estructural
- coherencia de unidades
- consistencia latent/observed
- semántica ortho-k
- semántica provenance

Si alguno falla, el `validation_report` del dataset queda en `passed = false`.

## Non-Claims

- El dataset no demuestra transportabilidad clínica.
- El dataset no demuestra rendimiento clínico.
- Los escenarios de cesación/rebound son stress tests condicionados al modelo, no causalidad afirmada.
