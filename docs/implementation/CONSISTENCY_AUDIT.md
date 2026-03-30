# Consistency Audit

## Scope

Auditoría estática de coherencia entre `src/`, `tests/`, `data/schemas/`, `docs/implementation/`, `docs/research/` y `spec/`, usando `AGENTS.md` como contrato operativo.

Restricciones respetadas en esta pasada:

- no se modificó código productivo;
- no se modificaron ecuaciones ni specs;
- no se ejecutó refactor;
- la revisión se basó en lectura cruzada de canon, runtime, tests, schemas y documentación.

Nota de alcance: `docs/clinical/` no existe en el árbol actual del repositorio. Esa ausencia es en sí misma un hallazgo de contrato y limita la auditoría del protocolo clínico a `docs/research/PAPER_3_PILOT.md`.

## Executive Summary

- El camino científico v1 existe y está razonablemente bien conectado para simulación sintética, ajuste restringido C/D, reportes y experimentos Paper 2.
- El mayor riesgo actual no está en las ecuaciones v1, sino en la convivencia de un runtime bootstrap legacy todavía activo y todavía cubierto por tests, lo que hace que `pytest` no equivalga automáticamente a alineación científica con v1.
- El puente clínico y los reportes ya son auditables, pero el contrato clínico sigue siendo más permisivo que el protocolo implícito de inferencia y del piloto: faltan campos/validaciones para cicloplejía efectiva, dispositivo, hora del día, washout de orto-k y operador.
- La base temporal canónica es mensual discreta, pero la capa clínica entra por fechas continuas y luego redondea a meses enteros en puntos críticos; eso es una decisión de software válida, pero hoy está infraespecificada y puede producir interpretaciones ambiguas.
- El contrato de reportes está estabilizado, aunque hay drift menor entre runtime y schema/traceability: `fit_report` compone `low_confidence_reasons` con flags del clasificador, pero la trazabilidad lo atribuye solo a `confidence.py`; además, el reporte contrafactual no expone esa misma unión cuando el fit sí existe.
- El harness de aceptación de Paper 2 es reproducible y versionado, pero sigue correctamente bloqueado por ausencia de thresholds científicos fijados.

## 1. Inventario de Módulos Activos vs Legacy

| Área | Estado | Módulos | Observación |
|---|---|---|---|
| Núcleo científico v1 | Activo | `src/myopia_twin/model/minimal.py`, `src/myopia_twin/population/frozen.py`, `src/myopia_twin/model/analysis.py` | Alineado con `spec/MATH_MODEL_v1.md` y `spec/POPULATION_LAYER_v1.md`. |
| Inferencia v1 | Activo | `src/myopia_twin/inference/reduced_model.py`, `src/myopia_twin/inference/constrained_fit.py`, `src/myopia_twin/inference/confidence.py` | Implementa régimen C/D y diagnósticos/flags. |
| Capa sintética / Paper 2 | Activo | `src/myopia_twin/synthetic/cohort.py`, `src/myopia_twin/experiments/identifiability.py`, `src/myopia_twin/experiments/counterfactual.py`, `src/myopia_twin/experiments/acceptance.py` | Camino operativo principal para Paper 2. |
| Capa clínica y contratos | Activo | `src/myopia_twin/io/patient_schema.py`, `src/myopia_twin/io/patient_loader.py`, `src/myopia_twin/io/regime_classifier.py`, `src/myopia_twin/report/fit_report.py`, `src/myopia_twin/report/counterfactual_report.py` | Funciona, pero el contrato clínico queda por debajo del residual admisible del spec. |
| CLI reproducible | Activo | `src/myopia_twin/cli/run_paper2.py`, `src/myopia_twin/cli/evaluate_paper2.py`, `src/myopia_twin/cli/fit_patient.py`, `src/myopia_twin/cli/report_patient.py` | Buena cobertura operativa. |
| Tipos compartidos | Activo | `src/myopia_twin/domain/types.py`, `src/myopia_twin/evaluation/metrics.py` | Utilidad transversal. |
| Bootstrap v0 | Legacy pero vivo | `src/myopia_twin/model/state.py`, `src/myopia_twin/model/dynamics.py`, `src/myopia_twin/model/observation.py`, `src/myopia_twin/simulation/simulate.py`, `src/myopia_twin/inference/fit_individual.py` | Sigue importable y sigue testeado. Es la mayor fuente de ambigüedad arquitectónica. |
| Ontología de control legacy | Legacy / transicional | `src/myopia_twin/treatment/ontology.py` | Alineada con el vocabulario de tratamientos, pero acoplada sobre todo al runtime bootstrap. |
| Artefactos de build | No deberían versionarse | `src/**/__pycache__/`, `tests/**/__pycache__/`, `.report_smoke_tmp/` | No rompen ciencia, pero ensucian auditoría y difuminan el contrato del repo. |

## 2. Tabla de Coherencia Spec -> Code -> Tests -> Docs

| Tema | Spec canon | Code | Tests | Docs | Estado | Comentario |
|---|---|---|---|---|---|---|
| Núcleo canónico de 3 estados y tiempo mensual | `spec/MATH_MODEL_v1.md:27-32`, `spec/MATH_MODEL_v1.md:46-60`, `AGENTS.md:19-28` | `src/myopia_twin/model/minimal.py` | `tests/test_minimal_model.py`, `tests/test_observability_analysis.py`, `tests/test_population_layer.py` | `README.md:47`, `AGENTS.md:78-84` | Parcialmente alineado | El camino v1 existe y está probado, pero coexiste con un runtime legacy no aislado. |
| Población congelada y `beta_C` relativa | `spec/POPULATION_LAYER_v1.md:23-24`, `spec/MATH_MODEL_v1.md:31-32`, `spec/INFERENCE_SPEC_v1.md:33` | `src/myopia_twin/population/frozen.py`, `src/myopia_twin/model/minimal.py`, `src/myopia_twin/inference/constrained_fit.py` | `tests/test_population_layer.py`, `tests/test_constrained_fit.py` | `docs/implementation/FITTER_NOTES.md`, `docs/implementation/REPORT_CONTRACT_v1.md` | Alineado | No se observa promoción explícita de `beta_C` a eficacia clínica absoluta en la capa v1. |
| Canal óptico directo de orto-k | `spec/MATH_MODEL_v1.md:213-217`, `spec/INFERENCE_SPEC_v1.md:18-20` | `src/myopia_twin/model/minimal.py`, `src/myopia_twin/report/counterfactual_report.py` | `tests/test_minimal_model.py:41-72`, `tests/test_counterfactual_ranking.py` | `README.md:70-71`, `docs/implementation/REPORT_CONTRACT_v1.md:25-27` | Alineado | Bien preservado en runtime y reportes. |
| Inference tiering A/B/C/D | `spec/INFERENCE_SPEC_v1.md:76-84`, `AGENTS.md:47`, `AGENTS.md:165` | `src/myopia_twin/io/regime_classifier.py`, `src/myopia_twin/inference/constrained_fit.py` | `tests/test_regime_classifier.py`, `tests/test_constrained_fit.py`, `tests/test_low_confidence_flags.py` | `docs/implementation/CLINICAL_INPUT_BRIDGE.md`, `docs/implementation/FITTER_NOTES.md` | Parcialmente alineado | C/D operativos; A/B quedan como `unsupported`, lo cual es coherente, pero el lenguaje de soporte/inferencia no está completamente congelado en un ADR operativo. |
| Residual admisible y covariables observacionales | `spec/INFERENCE_SPEC_v1.md:182-203` | `src/myopia_twin/inference/constrained_fit.py` usa residual robusto, pero `src/myopia_twin/io/*` y `data/schemas/patient_longitudinal.schema.json` no capturan dispositivo/hora/washout/operador | No hay tests de esas covariables | `docs/implementation/CLINICAL_INPUT_BRIDGE.md` no las cubre | Divergente | El modelo residual permitido por el spec no puede expresarse con el contrato clínico actual. |
| Criterios de aceptación mínimos de inferencia | `spec/INFERENCE_SPEC_v1.md:235-242` | `src/myopia_twin/model/analysis.py`, `src/myopia_twin/inference/reduced_model.py` | `tests/test_minimal_model.py`, `tests/test_observability_analysis.py`, `tests/test_population_layer.py` | `AGENTS.md:86-123` | Mayormente alineado | Existen pruebas de recuperación de `q_eff`, open-loop, observabilidad local y coherencia emetrópica. |
| Puente clínico auditable | `spec/INFERENCE_SPEC_v1.md:156-164`, `docs/research/PAPER_3_PILOT.md:9-15` | `src/myopia_twin/io/patient_schema.py`, `src/myopia_twin/io/patient_loader.py`, `src/myopia_twin/io/regime_classifier.py` | `tests/test_patient_schema_validation.py`, `tests/test_patient_loader.py`, `tests/test_fit_patient_cli.py` | `docs/implementation/CLINICAL_INPUT_BRIDGE.md` | Parcialmente alineado | Buen puente técnico, pero el schema es más laxo que el protocolo clínico implícito y que el residual del spec. |
| Contrato de reportes | `spec/INFERENCE_SPEC_v1.md:163-178` | `src/myopia_twin/report/fit_report.py`, `src/myopia_twin/report/counterfactual_report.py` | `tests/test_fit_result_schema.py`, `tests/test_counterfactual_report_schema.py`, `tests/test_report_patient_cli.py` | `docs/implementation/REPORT_CONTRACT_v1.md` | Parcialmente alineado | Contrato estable, pero hay drift en trazabilidad y semántica de `low_confidence_reasons`. |
| Paper 2 acceptance / regression | `docs/research/PAPER_2_IDENTIFIABILITY.md:18-27` | `src/myopia_twin/experiments/acceptance.py`, `config/paper2_acceptance_v1.json` | `tests/test_paper2_acceptance.py`, `tests/test_paper2_regression_snapshots.py` | `docs/implementation/PAPER2_ACCEPTANCE_v1.md` | Alineado con bloqueo explícito | Reproducible y versionado, pero todavía no aceptable científicamente por falta de thresholds. |
| Runtime bootstrap v0 | `spec/MATH_MODEL_v1.md:4-5`, `AGENTS.md:138`, `AGENTS.md:160-161` | `src/myopia_twin/model/state.py`, `src/myopia_twin/model/dynamics.py`, `src/myopia_twin/model/observation.py`, `src/myopia_twin/simulation/simulate.py` | `tests/test_simulation.py`, `tests/test_observation.py` | `README.md:43-47`, `AGENTS.md:156-166` | Divergente pero documentado | Está reconocido como tensión, pero sigue siendo una ruta ejecutable y validada por tests. |

## 3. Inconsistencias en Nomenclatura

1. `orthokeratology` en el canon y la capa v1 frente a `orthok` / `orthok_gain_mm_per_month` en `src/myopia_twin/model/state.py:58-63`.
2. `C_t` en el spec frente a `inhibition_mm_per_month` en `src/myopia_twin/model/minimal.py:15-23` y `compensation_signal` en `src/myopia_twin/model/state.py:18-19`.
3. `N_t` en el spec frente a `refractive_offset_D` en `src/myopia_twin/model/minimal.py:17-23`.
4. `xi` en el spec frente a `response_gain_mm_per_month` en `src/myopia_twin/model/minimal.py:77-83` y `src/myopia_twin/report/fit_report.py:337-345`.
5. `kappa_N` en el spec frente a `optical_nuisance_scale_D` en `src/myopia_twin/model/minimal.py:80-82` y `src/myopia_twin/report/fit_report.py:114-119`.
6. `SE cicloplejico` en el spec frente a la mezcla de `spherical_equivalent_cycloplegic_D` en schema/loader y `spherical_equivalent_D` en fitter/report.
7. `mu_0` o `drive neto` en el spec frente a `net_drive_surrogate` en `src/myopia_twin/io/regime_classifier.py:80-89`.
8. `beta_C` / `beta_N` del canon frente a `beta_C_signature` / `beta_N_signature` en runtime y `beta_c_library_key` en contratos.

Impacto: no rompe ecuaciones, pero aumenta fricción cognitiva y el riesgo de claims cruzados entre la ruta v1 y la legacy.

## 4. Inconsistencias en Units / Time Base

1. El canon fija tiempo discreto mensual (`spec/MATH_MODEL_v1.md:27`, `spec/POPULATION_LAYER_v1.md:50`), pero la capa clínica entra por fechas continuas y calcula meses fraccionales desde días (`src/myopia_twin/io/patient_loader.py:35-45`).
2. En clasificación y reconstrucción, la separación entre visitas se redondea a meses enteros (`src/myopia_twin/io/regime_classifier.py:64-71`, `src/myopia_twin/report/fit_report.py:266-272`). Eso puede ocultar irregularidad intra-mensual o producir saltos discretos no explícitos.
3. El runtime v1 mezcla unidades correctas pero heterogéneas en superficie: `lambda_mu_per_year` convive con `q_eff_per_month` y `mu0_mm_per_month` (`src/myopia_twin/model/minimal.py:85-102`, `src/myopia_twin/report/fit_report.py:107-119`, `:320-345`). La mezcla es científicamente válida, pero la documentación operativa debería explicitarla mejor.
4. El bootstrap legacy usa `compensation_signal` como dimensión implícita/dimensionless (`src/myopia_twin/model/state.py:18-19`) mientras que el canon v1 exige `C_t` en `mm/month` (`spec/MATH_MODEL_v1.md:57-59`). Esto sí es una inconsistencia científica real si la ruta legacy se interpreta como equivalente al canon.

## 5. Inconsistencias entre Report Schemas y Fitter / Counterfactual Runtime

1. Dialecto de schema mezclado:
   - `data/schemas/patient_longitudinal.schema.json` usa `draft/2020-12`.
   - `data/schemas/fit_result.schema.json` y `data/schemas/counterfactual_report.schema.json` usan `draft-07`.
   - Esto está documentado en `docs/implementation/REPORT_CONTRACT_v1.md:18`, pero sigue siendo una fricción contractual.
2. `fit_report` compone `low_confidence_reasons` como unión de flags del clasificador y razones del fitter (`src/myopia_twin/report/fit_report.py:357-361`), pero la trazabilidad de ese campo apunta solo a `src/myopia_twin/inference/confidence.py::low_confidence_reasons` (`src/myopia_twin/report/fit_report.py:204-214`). La trazabilidad es incompleta.
3. El reporte fit y el contrafactual no tienen la misma semántica para `low_confidence_reasons`:
   - Fit report soportado: unión de flags del clasificador y del fitter.
   - Counterfactual soportado: solo `fit_result.low_confidence_reasons` (`src/myopia_twin/report/counterfactual_report.py:129-130`).
   - Counterfactual no soportado: solo flags del clasificador (`src/myopia_twin/report/counterfactual_report.py:46-65`).
4. `parameter_status.fixed` expone nombres de runtime como `optical_nuisance_scale_D` y `beta_C_signature`, no los nombres canónicos `kappa_N` y `beta_C`. No rompe schema, pero sí empeora trazabilidad científica.
5. La base de ranking contrafactual está bien fijada a `final_axial_length_mm_ascending` (`src/myopia_twin/report/counterfactual_report.py:58-59`, `:133-134`), pero el contrato no indica aún una política para empates clínicamente indiferentes o diferencias por debajo de tolerancia.

## 6. Inconsistencias entre Protocolo Clínico y Loader / Schema

Como `docs/clinical/` no existe, la referencia clínica disponible es `docs/research/PAPER_3_PILOT.md`.

1. El piloto sugiere al menos 2 visitas e idealmente 3+ (`docs/research/PAPER_3_PILOT.md:10-14`), pero el schema acepta 1 visita (`data/schemas/patient_longitudinal.schema.json:42-45`) y el loader/clasificador la procesa; luego el sistema devuelve `unsupported` o baja confianza. Eso es técnicamente útil, pero protocolariamente más laxo.
2. El piloto pide AL y SE cicloplejico disponibles (`docs/research/PAPER_3_PILOT.md:12-14`), pero:
   - `axial_length_mm` es opcional en schema (`data/schemas/patient_longitudinal.schema.json:151-158`);
   - `cycloplegia_flag` también es opcional (`data/schemas/patient_longitudinal.schema.json:164-169`);
   - el clasificador no usa `cycloplegia_flag` para degradar o bloquear (`src/myopia_twin/io/regime_classifier.py:95-151`).
3. El spec de inferencia permite correcciones deterministas por dispositivo, cicloplejía, hora del día, washout de orto-k y operador (`spec/INFERENCE_SPEC_v1.md:190-196`), pero el schema clínico no modela `device`, `time_of_day`, `orthokeratology_washout` ni `operator`.
4. El bridge documenta que `date_of_birth` faltante no invalida schema pero bloquea el fit (`docs/implementation/CLINICAL_INPUT_BRIDGE.md:32-38`); eso es coherente como decisión de software, pero implica que el contrato de entrada es más amplio que el contrato operativo de inferencia.
5. El tratamiento se modela a nivel de visita, no a nivel de ojo (`data/schemas/patient_longitudinal.schema.json:84-133`). Eso es compatible con la hipótesis de parámetros compartidos a nivel niño, pero debería estar explicitado como decisión de diseño en un documento más fuerte que `docs/implementation/`.
6. El schema captura bandas de outdoor/nearwork (`data/schemas/patient_longitudinal.schema.json:56-82`), pero el fitter v1 no las transforma en el canal `environment` del control canónico. En la práctica, el input clínico conserva la información pero el runtime la ignora.
7. El mapeo `adherence_band -> adherence_effective` (`low=0.33`, `medium=0.66`, `high=1.0`) está solo en software/documentación operativa (`src/myopia_twin/io/patient_loader.py:16-20`, `docs/implementation/CLINICAL_INPUT_BRIDGE.md:34-38`). No está congelado por ADR ni config versionada.

## 7. Riesgos de Sobreclaim Científico

1. Que usuarios internos interpreten el paso de tests legacy como certificación del núcleo v1.
2. Que `beta_C_signature` o bibliotecas de sensibilidad se lean como eficacia clínica modal, pese a las advertencias correctas del canon.
3. Que el soporte de régimen D se lea como separación robusta entre adherencia y responsividad; el spec explícitamente lo prohíbe (`spec/INFERENCE_SPEC_v1.md:83`, `:217-219`).
4. Que un contrafactual basado en SE se sobreinterprete si no se recuerda que el ranking estructural se hace por AL, especialmente en orto-k.
5. Que inputs no cicloplejicos o con cicloplejía desconocida entren al mismo pipeline y se consuman como si fueran equivalentes a régimenes definidos sobre SE cicloplejico.
6. Que la aceptación Paper 2 se comunique como “fallando” o “pasando” cuando en realidad el estado correcto hoy es “blocked” por ausencia de thresholds científicos.

## 8. Riesgos de Contrato Roto

1. Ausencia completa de `docs/clinical/`, pese a ser parte del alcance esperado del repo en esta fase.
2. Trazabilidad incompleta de `low_confidence_reasons` en `fit_result`.
3. Semántica no uniforme de `low_confidence_reasons` entre fit report y counterfactual report.
4. Dialectos de JSON Schema mezclados dentro del mismo sistema.
5. Artefactos `__pycache__` y directorios temporales dentro del árbol, que pueden contaminar snapshots, tooling y revisiones.
6. `README.md` sigue describiendo al repo como “base fundacional” y “dinámica de referencia no validada clínicamente” (`README.md:41-47`) mientras ya existe un stack más amplio de IO, reports y acceptance; el mensaje ya no representa todo el estado operativo.

## 9. Backlog Priorizado

### P0

1. Aislar o desactivar la ruta bootstrap legacy en `pytest` por defecto, o al menos separar explícitamente su suite para que no cuente como evidencia v1.
2. Crear `docs/clinical/` y congelar un protocolo clínico mínimo: definición de visita válida, cicloplejía admisible, política de washout orto-k y requisitos de metadatos de medición.
3. Endurecer el contrato clínico para distinguir explícitamente SE cicloplejico confirmado, SE de cicloplejía desconocida y SE no cicloplejico.
4. Extender el schema/loader para soportar las covariables del residual admisible: dispositivo, hora del día, washout de orto-k y operador.

### P1

5. Resolver la discrepancia de trazabilidad y semántica entre `fit_report` y `counterfactual_report` para `low_confidence_reasons`.
6. Congelar explícitamente la política de discretización temporal clínica: cómo se redondean meses, qué se considera visita informativa y cómo se tratan intervalos submensuales.
7. Decidir y documentar si las bandas de outdoor/nearwork alimentarán el canal `environment` del control canónico o quedarán fuera del runtime v1.
8. Mover el mapeo `adherence_band -> adherence_effective` a config versionada o ADR operativo para evitar deriva silenciosa.

### P2

9. Armonizar nomenclatura de contratos y reportes con el canon matemático (`xi`, `kappa_N`, `C_t`, `N_t`) sin romper compatibilidad.
10. Unificar o justificar formalmente los dialectos de JSON Schema en el repo.
11. Limpiar `__pycache__` y directorios temporales del árbol de trabajo.
12. Actualizar `README.md` para reflejar el estado real del stack v1, el puente clínico y el estado “blocked” de aceptación Paper 2.

## 10. Top 10 Issues Priorizados

1. `P0` La ruta legacy bootstrap sigue activa y sigue cubierta por tests; hoy `pytest` no equivale a conformidad científica v1.
2. `P0` No existe `docs/clinical/`; falta protocolo clínico congelado y auditable.
3. `P0` El schema/loader no modela dispositivo, hora del día, washout de orto-k ni operador, aunque el spec los admite en el residual.
4. `P0` `cycloplegia_flag` es opcional y no participa en clasificación o gating de inferencia, pese a que el régimen A se define sobre SE cicloplejico.
5. `P1` La base temporal clínica usa fechas continuas pero el runtime redondea a meses enteros en puntos críticos.
6. `P1` `fit_report` y `counterfactual_report` no comparten la misma semántica para `low_confidence_reasons`.
7. `P1` La trazabilidad del campo `low_confidence_reasons` en `fit_result` es incompleta respecto al runtime real.
8. `P1` El canal `environment` existe en el control canónico, pero el bridge clínico no lo operacionaliza.
9. `P1` El mapeo de adherencia por bandas vive solo en código/documentación operativa; no está congelado por ADR o config.
10. `P2` Persiste deriva de nomenclatura y de dialecto de schema entre capas clínicas, de reporting y runtime.

## 11. Recommended Next Step

La siguiente intervención debería ser documental/contractual, no matemática:

1. congelar un `docs/clinical/CLINICAL_PROTOCOL_v1.md`;
2. definir el gating de cicloplejía y metadatos observacionales;
3. separar formalmente la suite legacy de la suite v1;
4. corregir el contrato de reportes para que `traceability` y `low_confidence_reasons` reflejen exactamente el runtime actual.
