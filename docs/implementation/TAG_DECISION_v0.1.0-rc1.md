# Tag Decision v0.1.0-rc1

## Decision

`ready_to_tag_internal_rc1`

## Scope Of This Decision

Esta decisión aplica solo a la certificación:

- `v1-only`
- `internal research`

No implica:

- aceptación cuantitativa final de Paper 2;
- despliegue clínico;
- automatización de recomendación clínica.

## Basis

La decisión se apoya en:

- `docs/implementation/V1_CERTIFICATION_MATRIX.md`
- `release/research_rc1_manifest.json`
- `make certify-v1`

## Explicit Exclusions

### Legacy

La ruta legacy bootstrap permanece en el repo por compatibilidad histórica, pero queda explícitamente fuera del alcance de esta certificación.

### Paper 2 thresholds

Los thresholds cuantitativos de Paper 2 siguen `blocked` por ausencia de soporte suficiente y por política explícita de gobernanza. Eso no bloquea este tag interno porque la certificación exige que el bloqueo sea visible y auditable, no que los thresholds estén levantados.

## Intended Use Boundary

Este tag interno no autoriza:

- recomendación clínica automatizada;
- prescripción terapéutica automática;
- ranking terapéutico clínicamente asentado.
