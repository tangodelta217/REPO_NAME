# Paper 2 Paperization Workspace

## Que contiene esta carpeta

Esta carpeta contiene la capa de paperizacion operativa de Paper 2.

No contiene:

- canon cientifico;
- codigo o runtime;
- freeze artifacts;
- manuscrito final cerrado.

Contiene:

- scaffold del manuscrito;
- inventarios de figuras y tablas;
- mapas de fuentes y claims;
- plantillas de submission.

## Que artefacto manda para cada necesidad editorial

| necesidad | artefacto que manda |
|---|---|
| scaffold principal del manuscrito | `papers/paper2/manuscript/P2_MASTER.md` |
| abstract | `papers/paper2/manuscript/P2_ABSTRACT.md` |
| title page | `papers/paper2/manuscript/P2_TITLE_PAGE.md` |
| cover letter | `papers/paper2/manuscript/P2_COVER_LETTER.md` |
| graphical abstract notes | `papers/paper2/manuscript/P2_GRAPHICAL_ABSTRACT_NOTES.md` |
| inventario de figuras | `papers/paper2/figures/P2_FIGURE_INVENTORY.md` |
| inventario de tablas | `papers/paper2/figures/P2_TABLE_INVENTORY.md` |
| captions | `papers/paper2/figures/P2_CAPTIONS.md` |
| source map | `papers/paper2/sources/P2_SOURCE_MAP.md` |
| claim-to-source map | `papers/paper2/sources/P2_CLAIM_TO_SOURCE_MAP.md` |
| journal adaptation | `papers/paper2/submission/P2_JOURNAL_ADAPTATION.md` |
| disclosures | `papers/paper2/submission/P2_DISCLOSURES.md` |
| response-to-reviewers seed | `papers/paper2/submission/P2_RESPONSE_TO_REVIEWERS_SEED.md` |

## Dependencias que mandan fuera de esta carpeta

- release note: `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`
- claims boundary: `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`
- evidence ledger: `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md`
- reporting checklist: `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`
- scientific sign-off: `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`
- release package notes: `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`
- ranking evidence semantics: `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
- common paperization policies: `papers/common/`

## Orden recomendado de trabajo

1. Confirmar boundary en `docs/paper2/` antes de escribir prosa final.
2. Usar `manuscript/P2_MASTER.md` como estructura madre.
3. Preparar `sources/` antes de llenar resultados o discussion.
4. Congelar `figures/` y `captions` con wording research-only.
5. Completar `submission/` al final, reutilizando `papers/common/`.
