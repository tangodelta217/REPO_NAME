# Paper 2 Acceptance v1

## Objetivo

El paquete experimental de Paper 2 ya era corrible. Este harness lo vuelve:

- evaluable;
- reproducible por seed y configuración;
- versionado mediante config y snapshots.

## Qué congela

- `config/paper2_acceptance_v1.json` fija la configuración experimental base.
- `docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md` fija la gobernanza científica de thresholds sin inventar números.
- `docs/research/PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv` deja trazabilidad compacta por métrica.
- `docs/implementation/PAPER2_THRESHOLD_GOVERNANCE_v1.md` explica qué parte del config es runtime y qué parte es metadata documental.
- El manifiesto resuelve la seed efectiva por celda como `base_seed + matrix_index`.
- Los snapshots golden detectan drift de métricas agregadas sin tocar la semántica experimental.

## Qué no congela todavía

`docs/research/PAPER_2_IDENTIFIABILITY.md` no fija números de aceptación. Por eso:

- todos los thresholds cuantitativos quedan `null`;
- la política es `missing_threshold_is_blocking`;
- una evaluación sin threshold científico no hace `pass`, hace `blocked`.

El cierre documental de ese bloqueo ahora vive en:

- `docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md`
- `docs/research/PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv`
- `docs/implementation/PAPER2_THRESHOLD_GOVERNANCE_v1.md`

## Artefactos

- `paper2_acceptance_report.json`
- `paper2_acceptance_report.md`
- `paper2_regression_snapshot.json`
- `paper2_summaries_for_acceptance.json`

## Reporte

El reporte expone:

- estado global;
- estado por celda de la matriz;
- agregado por régimen `A/B/C/D`;
- agregado por escenario `stable/switch` y `adherence_known/unknown`;
- razones explícitas de `fail` o `blocked`.

## Golden snapshots

El snapshot de regresión no reemplaza la aceptación científica. Su función es detectar drift computacional del paquete experimental bajo una configuración reproducible y una selección fija de celdas representativas.

## TODOs científicos bloqueantes

- fijar umbral máximo admisible de `parameter recovery error`;
- fijar umbral máximo admisible de `AL forecast MAE`;
- fijar umbral máximo admisible de `SE forecast MAE`;
- fijar umbral mínimo admisible de `ranking stability`;
- fijar umbral máximo admisible de `low-confidence rate`;
- decidir si esos thresholds son globales o estratificados por régimen.

Esos TODOs siguen abiertos a propósito. El dossier no los resuelve con números; solo los vuelve explícitos, trazables y testeables.
