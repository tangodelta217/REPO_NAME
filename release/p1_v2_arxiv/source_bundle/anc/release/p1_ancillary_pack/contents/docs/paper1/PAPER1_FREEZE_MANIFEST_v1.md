# Paper 1 Freeze Manifest v1

## Freeze set exacto

El freeze set mínimo de Paper 1 queda compuesto por:

- `docs/research/PAPER_1_THEORY.md`
- `docs/paper1/PAPER1_CLOSEOUT_PACKAGE_v1.md`
- `docs/paper1/PAPER1_FREEZE_MANIFEST_v1.md`
- `docs/paper1/PAPER1_SOURCE_SPINE_v1.md`
- `docs/paper1/PAPER1_RELEASE_CHECKLIST_v1.md`
- `docs/paper1/PAPER1_CLOSURE_AUDIT_v1.md`
- `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`
- `docs/paper1/PAPER1_FREEZE_GAPS_v1.md`

Dentro de ese set:

- `PAPER1_CLOSURE_AUDIT_v1.md` y `PAPER1_FREEZE_GAPS_v1.md` quedan como registro histórico de pre-closeout;
- no deben leerse como blockers activos una vez presente este paquete y el backbone freezeable.

## Archivos canónicos

Los siguientes archivos gobiernan el contenido científico y el boundary de claims de Paper 1:

- `spec/MASTER_SPEC_v0.md`
- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `spec/POPULATION_LAYER_v1.md`
- `docs/adr/ADR-0001-primary-endpoint-axial-length.md`
- `docs/adr/ADR-0002-deterministic-state-space-core.md`
- `docs/adr/ADR-0003-eye-as-unit-monthly-grid.md`
- `docs/adr/ADR-0004-minimal-publicable-dynamics.md`
- `docs/adr/ADR-0005-inference-tiering-by-data-regime.md`
- `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md`
- `docs/adr/ADR-0007-time-base-and-units-closure.md`
- `docs/adr/ADR-0010-legacy-quarantine-and-public-api.md`

## Archivos de soporte

Los siguientes archivos sostienen trazabilidad, provenance o acquisition semantics, pero no sustituyen al canon:

- `docs/clinical/CLINICAL_PROTOCOL_v1.md`
- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`
- `docs/research/FROZEN_PRIOR_PROVENANCE_v1.md`
- `docs/research/PRIOR_PROVENANCE_SCHEMA_v1.md`
- `data/priors/frozen_population_v1.json`
- `data/priors/frozen_population_v1.provenance.json`
- `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`
- `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md`

## Archivos explícitamente fuera del claim surface

Quedan fuera del claim surface de Paper 1:

- todos los artefactos de `docs/paper2/`, `artifacts/paper2/` y runners de Paper 2;
- cualquier output de performance, ranking o threshold de Paper 2;
- runtime legacy bootstrap y sus imports de compatibilidad;
- cualquier documento o test que pudiera leerse como validación clínica del gemelo digital;
- cualquier material exploratorio no referenciado por `docs/research/PAPER_1_THEORY.md` o por este paquete.

## Tensiones conocidas no bloqueantes

- El legacy bootstrap sigue presente en el repo, pero está cuarentenado y fuera del canon científico de Paper 1.
- La aplicabilidad de TRIPOD, TRIPOD+AI y PROBAST+AI es parcial y de framing, no de compliance formal completa.
- La política A/B/C/D está cerrada como boundary científico, aunque no debe confundirse con madurez operativa idéntica en todos los regímenes.
- La capa poblacional v1 es útil como operating point, pero no debe promocionarse a norma externa.
- Los problemas de identificabilidad con datos escasos deben leerse primero como límite del régimen, no automáticamente como bug.

## Supuestos de freeze

- El freeze es interno y editorial, no regulatorio ni clínico.
- `docs/research/PAPER_1_THEORY.md` es el entrypoint manuscrito principal.
- Los documentos de `docs/paper1/` ordenan, acotan y auditan; no reemplazan al canon científico en `spec/`.
- Las fuentes externas solo enmarcan lenguaje, reporting y cautela de claims; no validan el modelo del repo.
- Cualquier cambio futuro que altere alcance científico, semántica de parámetros, naturaleza de contrafactuales o interpretación clínica exigiría reabrir audit, ledger y specs.
