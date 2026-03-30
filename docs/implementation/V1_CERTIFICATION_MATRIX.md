# V1 Certification Matrix

## Scope

Este documento queda conservado como artefacto historico de certificacion `rc1`.

No es la postura de release actual del repositorio.
La lectura canónica vigente para release posture vive en:

- `data/contracts/release_posture_status_v1.json`
- `docs/implementation/RELEASE_POSTURE_REBASELINE_v2.md`

Esta matriz define la antigua certificación `v1-only` usada para decidir si el repositorio podía etiquetarse como `v0.1.0-rc1` interno de investigación.

Queda explícitamente separada de:

- la ruta legacy bootstrap;
- la aceptación cuantitativa final de Paper 2, que sigue `blocked` por thresholds `null`.

## Pass Rule

La certificación `v1-only` pasa si todos los criterios siguientes están en `PASS`.

Notas de lectura:

- `Paper 2 thresholds explícitamente blocked` cuenta como `PASS` de certificación porque el criterio no exige thresholds levantados; exige que el bloqueo sea explícito y auditado.
- `legacy fuera del alcance` cuenta como `PASS` cuando el repo la aísla del sello v1.

## Criteria

| Criterion ID | Criterio | Evidencia principal | Estado actual |
|---|---|---|---|
| `canonical_documents_present` | Presencia de documentos canónicos requeridos para v1 | `spec/`, `docs/clinical/`, `docs/implementation/`, `docs/research/` | PASS |
| `test_v1_green` | Suite `make test-v1` en verde | `Makefile`, `tests/conftest.py` | PASS |
| `e2e_green` | E2E clínico en verde | `tests/test_e2e_patient_to_fit_report.py`, `tests/test_e2e_patient_to_counterfactual_report.py` | PASS |
| `reporting_contracts_green` | Contratos de reporting y schemas en verde | `tests/test_fit_result_schema.py`, `tests/test_counterfactual_report_schema.py` | PASS |
| `clinical_input_contracts_green` | Contrato clínico/loader/clasificador en verde | `tests/test_patient_schema_validation.py`, `tests/test_patient_loader.py`, `tests/test_regime_classifier.py`, `tests/test_qc_rules.py` | PASS |
| `prior_provenance_green` | Prior congelado y provenance en verde | `tests/test_frozen_prior_provenance.py` | PASS |
| `paper2_acceptance_harness_present` | Harness de aceptación Paper 2 presente y operativo | `src/myopia_twin/experiments/acceptance.py`, `config/paper2_acceptance_v1.json`, `tests/test_paper2_acceptance.py` | PASS |
| `paper2_thresholds_explicitly_blocked` | Thresholds de Paper 2 explícitamente `blocked`, no omitidos | `config/paper2_acceptance_v1.json`, `docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md`, `tests/test_paper2_threshold_governance.py` | PASS |
| `legacy_out_of_scope_of_v1_certification` | Legacy explícitamente fuera del alcance del sello v1 | `pyproject.toml`, `tests/conftest.py`, `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md` | PASS |
| `no_clinical_recommendation_automation_language_explicit` | Lenguaje explícito de no automatización de recomendación clínica | `docs/implementation/RELEASE_CHECKLIST_v0.1.0-rc1.md`, `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md` | PASS |

## Out Of Scope

- pasar `make test-legacy`;
- convertir thresholds de Paper 2 en números;
- aceptar cuantitativamente Paper 2;
- autorizar automatización clínica o despliegue clínico.
