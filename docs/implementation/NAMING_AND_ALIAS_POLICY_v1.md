# Naming And Alias Policy v1

## Purpose

Esta politica congela la normalizacion de nombres visibles en contratos v1 sin tocar:

- ecuaciones;
- priors numericos;
- semantica del modelo;
- significado cientifico de los parametros internos.

## Canonical Rule

En contratos externos y reportes v1, cuando existe nombre canonico fijado por `spec/`, ese nombre pasa a ser la referencia primaria.

Ejemplos cerrados:

- `xi` es el nombre canonico de la magnitud infantil de respuesta estructural.
- `kappa_N` es el nombre canonico de la escala del canal optico directo.
- `beta_C` y `beta_N` son los nombres canonicos de las firmas poblacionales relativas.
- `environment_context` es el contenedor canonico para covariables observacionales pasivas del canal ambiente.

## Deprecated Aliases

Los nombres legacy no se borran silenciosamente. Quedan como aliases deprecados y auditables.

Mapa cerrado en `config/field_aliases_v1.json`:

- `response_gain_mm_per_month` -> `xi`
- `optical_nuisance_scale_D` -> `kappa_N`
- `beta_C_signature` -> `beta_C`
- `beta_N_signature` -> `beta_N`
- `outdoor_hours_per_day_band` -> `environment_context.outdoor_time_band`
- `nearwork_hours_per_day_band` -> `environment_context.near_work_band`

## Output Policy

En reportes v1:

- el nombre primario expuesto debe ser canonico cuando la transicion no cambie el modelo;
- los aliases legacy deben viajar como `deprecated_aliases` cuando aplique;
- el alias es compatibilidad documental, no una segunda semantica cientifica.

## Input Policy

Para `patient_longitudinal`:

- `environment_context` es la forma canonica;
- los campos legacy de visita siguen aceptandose como aliases de entrada;
- el loader debe normalizarlos a `environment_context`;
- esa normalizacion debe quedar auditada por flags explicitos.

## Environment Context Boundary

`environment_context` queda definido como passthrough auditable. En esta version:

- no alimenta `u_ENV`;
- no recalibra `beta_C`;
- no altera el fitter;
- no introduce thresholds ni efectos causales nuevos.

Los cuatro campos congelados son:

- `outdoor_time_band`
- `near_work_band`
- `light_exposure_context`
- `school_intensity_proxy`

## Bilingual Schema Note

La politica de nombres convive con una politica bilingue de dialectos JSON Schema:

- input clinico longitudinal en `draft/2020-12`;
- piloto puntual y contratos de reporte en `draft-07` por compatibilidad runtime.

La gobernanza de dialectos queda en `docs/adr/ADR-0011-schema-dialect-and-naming-normalization.md`.
