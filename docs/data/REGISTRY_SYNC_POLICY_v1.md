# Registry Sync Policy

## Purpose

Evitar drift silencioso entre:

- `docs/data/REAL_DATA_REGISTRY.md`
- `docs/data/DATASET_PRIORITY_RANKING.md`
- `data/external/registry.yaml`
- adapters y schemas placeholder ya declarados

Esta policy gobierna sincronización documental y machine-readable. No redefine acceso real a datasets ni crea permisos inexistentes.

## Truth Labels

### Evidence Established

- `registry.yaml` es la fuente machine-readable de datasets soportados o targeteados por el repo.
- `REAL_DATA_REGISTRY.md` y `DATASET_PRIORITY_RANKING.md` pueden incluir narrativa, pero no deben contradecir `registry.yaml`.
- `adapter_contract` y `open_dataset_contract` deben apuntar a módulos y schemas reales cuando el status sea `placeholder_ready`.

### Design Decision

- La sincronización docs ↔ registry se hace mediante manifests JSON embebidos en markdown y validados por tests.
- Los datasets `target_only` sí deben aparecer en `registry.yaml` si el documento comparativo ya los presenta como targets oficiales del repo.
- El ranking de prioridad documental se congela como decisión de repo; no es evidencia clínica.

### Speculation

- Cualquier cohort con acceso todavía `unknown`.
- Cualquier inferencia sobre fields no verificados públicamente.

## Required Sync Rules

1. `docs/data/REAL_DATA_REGISTRY.md` debe incluir un `Registry Sync Manifest`.
2. `docs/data/DATASET_PRIORITY_RANKING.md` debe incluir un `Priority Sync Manifest`.
3. `registry.yaml` debe contener exactamente los `dataset_id` listados en el manifest del registry doc.
4. El `open lane` del priority doc debe coincidir con los entries `access_type = open` del registry.
5. El `real-world lane` del priority doc debe coincidir con los entries no abiertos del registry, en el orden publicado por el repo.
6. El `executive_target` debe coincidir con el primer target del `real-world lane`.
7. Si un dataset se documenta como `placeholder_ready`, su módulo/schema/doc deben existir y ser importables.

## Adapter Readiness Semantics

- `placeholder_ready`: existe contract mínimo, schema y/o módulo real en el repo.
- `target_only`: dataset documentado y priorizado, pero sin adapter listo ni claim de ingestión inmediata.
- `not_applicable`: solo para surfaces que no corresponden, como `open_dataset_contract` en targets no abiertos.

## ACES-Specific Guardrails

- `ACES` sigue siendo `placeholder_ready`, no `production_ingestion_ready`.
- El adapter no inventa tratamiento, provenance ni device lineage ausente.
- Si el extracto autorizado contradice cycloplegia o secuencia longitudinal mínima, el adapter debe fallar explícitamente.

## Update Workflow

Cuando cambie un dataset target:

1. actualizar `registry.yaml`;
2. actualizar ambos manifests markdown;
3. actualizar narrativa y ranking si cambian;
4. ajustar tests de sync y tests del adapter afectado;
5. no declarar `open raw` sin fuente primaria verificada.

## Deferred By Design

- Esta policy no obliga a que todos los datasets tengan adapter placeholder.
- Esta policy no fuerza ingestión real ni descarga de datos protegidos.
- Esta policy no convierte un `target_only` en cohort operacional.
