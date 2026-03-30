# Ortho-K Washout Policy v1

## Scope

Esta policy cierra la semántica runtime de ortho-k para el repo.

No es una verdad clínica universal.
No redefine el núcleo dinámico.
No convierte shift óptico/corneal en slowing estructural.

La fuente clínica de captura sigue siendo:

- `current_or_recent_use`
- `washout_status`
- `washout_hours`
- `optical_contamination_status`

Esta policy añade una lectura operativa versionada para fitting, contrafactuales y reporting.

## Repo Policy Statuses

La policy distingue:

- `no_ortho_k`
- `on_treatment`
- `early_washout`
- `unresolved_washout`
- `stabilized_off_treatment`

La clasificación depende de:

- uso actual o reciente;
- si ortho-k sigue activo en tratamiento;
- `washout_status`;
- `washout_hours`;
- `optical_contamination_status`.

## Default Repo Threshold

El runtime v1 usa por defecto:

- `stabilization_min_washout_hours = 72`
- `early_washout_upper_bound_hours = 72`

Eso es una decisión de diseño del repo.
No debe citarse como threshold clínico universal.
La policy queda parametrizable en código.

## Canonicality Separation

La policy separa tres capas:

### Structural AL Interpretability

- AL no se invalida automáticamente por ortho-k.
- Si la provenance de AL está cerrada, la interpretabilidad estructural de AL puede seguir soportada incluso cuando SE/K no son nativos.

### Refractive Canonicality

- `SE` no puede tratarse como nativa en:
  - `on_treatment`
  - `early_washout`
  - `unresolved_washout`
- `SE` sólo puede volver a tratarse como nativa en `stabilized_off_treatment`, con washout cerrado por la policy del repo y contaminación óptica ausente.

### Corneal / Topographic Canonicality

- `K` no debe usarse como si fuera nativa durante:
  - `on_treatment`
  - `early_washout`
  - `unresolved_washout`
- En esos casos el runtime conserva `K` observada para auditoría, pero no la usa como input nativo estructural.

## Required Flags

La policy puede producir:

- `ortho_k_optical_contamination`
- `washout_incomplete`
- `native_eye_not_recovered`

Lectura correcta:

- `ortho_k_optical_contamination` marca riesgo o presencia de shift óptico/corneal directo;
- `washout_incomplete` marca que el repo no considera cerrado el retorno a condición nativa;
- `native_eye_not_recovered` marca que SE/K no deben tratarse como lecturas nativas para fitting o contrafactuales canónicos.

## Runtime Consequences

- los fits estructurales no deben absorber SE/K post-ortho-k como si fueran nativos cuando la policy no lo soporta;
- los contrafactuales no deben presentar SE/K como baseline nativa si la policy las marca no recuperadas;
- el fallback permitido para `K` no nativa en el rollout estructural es volver a `K_ref`, no inventar un nuevo estado latente ni meter ruido libre;
- la policy no autoriza claims causales sobre rebound, cessation o recuperación corneal.

## Boundary

- esta policy es `repo-versioned`;
- puede cambiar sólo con actualización explícita de spec/docs/tests;
- no debe presentarse como guía clínica universal fuera del contexto del repo.
