# Paper 1 Closeout Package v1

## Propósito del paquete

Este paquete cierra Paper 1 a nivel editorial y de auditoría para freeze interno.

No reabre:

- ciencia;
- matemática;
- priors;
- implementación;
- claims clínicos;
- workstreams nuevos.

Su función es dejar a un reviewer interno nuevo un entrypoint corto y sin ambigüedad sobre:

- qué es Paper 1;
- qué no es Paper 1;
- qué documentos mandan;
- qué claims están permitidos;
- qué riesgos residuales permanecen abiertos pero no bloquean el freeze.

## Veredicto de cierre

`cerrar para freeze interno`

Base del veredicto:

- el backbone de manuscrito ya existe en `docs/research/PAPER_1_THEORY.md`;
- el boundary de claims ya existe en `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`;
- el audit de cierre y los freeze gaps ya están absorbidos por remediación documental posterior;
- la distancia restante es de lectura, orden y gobernanza editorial, no de ciencia nueva.

Importante:

- `docs/paper1/PAPER1_CLOSURE_AUDIT_v1.md` debe leerse como audit histórico pre-remediación;
- `docs/paper1/PAPER1_FREEZE_GAPS_v1.md` debe leerse como registro de gaps ya absorbidos, no como blocker activo del freeze actual.

## Intended Use de Paper 1

Paper 1 debe usarse como:

- paper fundacional;
- paper teórico;
- paper de especificación científica del modelo;
- artefacto de boundary para claims, alcance y limitaciones;
- base de ensamblaje editorial para freeze interno de manuscrito.

## Intended Non-Use de Paper 1

Paper 1 no debe usarse como:

- paper de validación clínica;
- paper de performance prospectiva;
- comparador terapéutico definitivo;
- pieza de readiness clínica;
- argumento de causalidad;
- soporte para eficacia clínica absoluta por modalidad;
- soporte para norma clínica externa o percentiles poblacionales.

## Orden de lectura recomendado

1. `docs/paper1/PAPER1_CLOSEOUT_PACKAGE_v1.md`
2. `docs/research/PAPER_1_THEORY.md`
3. `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`
4. `docs/paper1/PAPER1_FREEZE_MANIFEST_v1.md`
5. `docs/paper1/PAPER1_SOURCE_SPINE_v1.md`
6. `docs/paper1/PAPER1_RELEASE_CHECKLIST_v1.md`
7. `docs/paper1/PAPER1_CLOSURE_AUDIT_v1.md`

## Mapping a artefactos canónicos

| Pregunta del reviewer | Artefacto que manda |
|---|---|
| ¿Qué afirma exactamente Paper 1? | `docs/research/PAPER_1_THEORY.md` |
| ¿Qué claims están permitidos o prohibidos? | `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` |
| ¿Qué se congela exactamente en el freeze? | `docs/paper1/PAPER1_FREEZE_MANIFEST_v1.md` |
| ¿Qué fuentes externas solo se usan como framing? | `docs/paper1/PAPER1_SOURCE_SPINE_v1.md` |
| ¿Qué gates binarios deben estar en PASS? | `docs/paper1/PAPER1_RELEASE_CHECKLIST_v1.md` |
| ¿Cuál fue el audit de cierre pre-remediación? | `docs/paper1/PAPER1_CLOSURE_AUDIT_v1.md` |
| ¿Qué gaps existían y por qué ya no bloquean? | `docs/paper1/PAPER1_FREEZE_GAPS_v1.md` |
| ¿Dónde vive el canon científico real? | `spec/` y `docs/adr/` |

## Riesgos residuales

- Paper 1 sigue siendo un paper fundacional y puede ser mal leído como paper de validación si se ignora el boundary documental.
- La utilidad bajo datos longitudinales escasos sigue siendo hipótesis de trabajo, no validación clínica cerrada.
- La capa poblacional v1 sigue siendo un operating point congelado y podría sobrerreificarse como norma si se la cita fuera de contexto.
- Las fuentes externas del `source spine` son de framing; no deben migrar a lenguaje de validación del modelo del repo.
- El legacy bootstrap sigue existiendo en el repositorio, pero permanece fuera del claim surface de Paper 1.

## Decision Note de freeze interno

Desde este paquete, el freeze de Paper 1 debe interpretarse así:

- la ciencia canónica de Paper 1 no se reabre sin ADR y spec update;
- el backbone manuscrito no se reescribe salvo corrección editorial menor;
- cualquier texto nuevo debe seguir la jerarquía `evidencia establecida / hipótesis de trabajo / decisión de diseño / especulación`;
- cualquier intento de convertir Paper 1 en validación clínica, causalidad o ranking terapéutico debe tratarse como scope drift y rechazarse.
