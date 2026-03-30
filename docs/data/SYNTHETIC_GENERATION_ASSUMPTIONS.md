# Synthetic Generation Assumptions

## Boundary

Este documento lista supuestos sintéticos y decisiones operativas del generador.
No es evidencia clínica.

## Evidence-Backed Inputs

- La ventana operativa de edad sigue la capa poblacional congelada v1.
- El core dinámico sigue el estado `[L, C, N]` con paso mensual.
- AL es la variable estructural primaria.
- Ortho-k requiere separación entre canal estructural y contaminación óptica/corneal observacional.

## Design Choices

- Cohorte `demo`: pequeña, coverage-first, con escenarios forzados para QA y demos.
- Cohorte `benchmark`: mediana, más variada, con mezcla probabilística de regímenes y escenarios.
- El rollout mensual usa siempre `canonical_step`.
- La observación pasa siempre por `ObservationOperator`.
- `K_t` nativo del ojo sintético se mantiene exógeno y piecewise-constant.
- El export bundle usa parquet + csv + jsonl + schema + data card.

## Synthetic Assumptions

- Sexo y buckets demográficos son etiquetas sintéticas pseudonimizadas.
- Los parámetros niño se muestrean dentro de la caja congelada v1; no representan prevalencias reales.
- La heterogeneidad interocular se sintetiza con offsets moderados de baseline.
- Los escenarios de tratamiento están diseñados para cubrir switching, discontinuation, interruption y edge cases ortho-k.
- La exposición ambiental `u_ENV` se sintetiza como serie contextual estacional simple.
- Los sidecars OCT/choroid son placeholders de integración y salen con `null` por defecto.

## Ortho-k Assumptions

- `ortho_k_recent_washout` fuerza visitas en ventana sensible de washout.
- `stabilized_post_ortho_k` crea casos donde la policy del repo recupera uso nativo de SER/K.
- `cessation_stress_test` existe para tensionar semántica de interrupción/retoma; no afirma rebound clínico universal.

## Device / Provenance Assumptions

- La cohorte `demo` fuerza casos `same_device`, `mixed_harmonized` y `mixed_unharmonized`.
- Los cambios de software son sparsos y explícitos por visita.
- La cycloplegia parcial se introduce como desvío versionado del repo, no como frecuencia clínica estimada.

## What The Generator Does Not Claim

- No modela performance clínica real.
- No modela distribución poblacional real.
- No reemplaza estudios observacionales ni pilotos.
- No convierte diseños de software en recomendaciones clínicas.
