# Repo Baseline Audit

## Scope

- Fecha de baseline: `2026-03-28`.
- Esta pasada es documental y de auditoria; no cambia ecuaciones ni codigo productivo.
- Se leyeron `spec/`, `docs/adr/`, `docs/research/`, `README.md`, `docs/clinical/` relevantes y el runtime v1/legacy clave.
- Esta auditoria distingue entre ausencia intencional por diseno, bloqueo de governance y gap real de integracion.

## Executive Summary

- El camino cientifico `v1` esta implementado de punta a punta para modelo determinista de 3 estados, capa poblacional congelada, fit restringido `C/D`, observacion con provenance, reportes y pipeline sintetico de Paper 2.
- El legacy bootstrap sigue vivo pero en cuarentena explicita; eso es una tension arquitectonica conocida, no el runtime recomendado.
- La inferencia set-valued, la abstencion y el ranking robusto existen en el repo, pero la ruta principal `report_patient -> counterfactual_report` sigue entregando un ranking puntual desde un fit puntual.
- Los thresholds de acceptance de Paper 2 siguen correctamente bloqueados por falta de soporte empirico congelado; eso es governance, no bug.
- `environment_context` esta capturado y auditado end-to-end, pero no operacionaliza `u_ENV` en el modelo v1 actual.
- `docs/clinical/` ya existe y cierra buena parte del boundary clinico-operativo que auditorias previas marcaban como faltante.

## Truth Labels For This Audit

### Evidence Established

- Existe runtime canonico v1 alineado con `[L, C, N]`, tiempo mensual y `AL` como endpoint primario.
- Existe capa poblacional congelada con provenance machine-readable.
- Existen fitter `C/D`, `low_confidence_reasons`, `set-valued` fit, abstencion y ranking robusto.
- Existe bridge clinico con schema, normalizacion, QC, device metadata, cycloplegia y ortho-k provenance.
- Existe pipeline sintetico y de acceptance de Paper 2 con thresholds bloqueados.

### Working Hypothesis

- El modelo reducido y la inferencia por cajas pueden seguir siendo utiles bajo datos escasos si la salida conserva baja confianza y no-identificabilidad de forma visible.
- El ranking robusto basado en el conjunto admisible puede ser una superficie mas fiel que un ranking puntual cuando el soporte de `q_eff` o `xi` es debil.

### Design Decision

- `A/B` clasifican pero no habilitan fit individual.
- `environment_context` se conserva como passthrough auditable, no como canal operativo del modelo.
- Legacy no se elimina todavia; se encapsula bajo `compat.legacy`.
- Los contratos JSON usan politica bilingue de dialectos (`draft/2020-12` y `draft-07`).

### Speculation

- Cualquier threshold numerico de acceptance, materialidad clinica o eficacia comparativa modal.
- Cualquier lectura causal de replay observacional o de ranking contrafactual.

## Que Esta Implementado Hoy

- `src/myopia_twin/model/minimal.py`: estado canonico `L/C/N`, paso determinista mensual, observacion de `AL` y `SE`, y cierre monotono de velocidad estructural.
- `src/myopia_twin/population/frozen.py` + `data/priors/frozen_population_v1*.json`: operating point congelado, caja fisiologica infantil y biblioteca de sensibilidad `beta_C`.
- `src/myopia_twin/inference/constrained_fit.py` + `src/myopia_twin/inference/confidence.py`: fit restringido `C/D`, Huber observacional, soporte por regimen, warnings e identifiabilidad visible.
- `src/myopia_twin/inference/set_valued.py` + `src/myopia_twin/inference/abstention.py` + `src/myopia_twin/analysis/robust_ranking.py`: conjunto admisible, intervalos de parametros, `abstain/gray_zone/evaluable` y orden parcial robusto.
- `src/myopia_twin/model/provenance_observation.py`: operador observacional determinista con suppression de canal refractivo cuando falla cicloplejia o washout.
- `src/myopia_twin/io/`: schema validation, loader, normalizacion, passthrough ambiental, QC, clasificacion por regimen y bloqueo por provenance observacional.
- `src/myopia_twin/report/fit_report.py` + `src/myopia_twin/report/counterfactual_report.py`: contratos JSON/Markdown con disclaimers, traceability y semantica compartida de `low_confidence_reasons`.
- `src/myopia_twin/cli/fit_patient.py` + `src/myopia_twin/cli/report_patient.py`: entrypoints reproducibles para pipeline clinico minimo.
- `src/myopia_twin/experiments/` + `src/myopia_twin/paper2/` + `src/myopia_twin/cli/run_paper2*.py`: matriz sintetica, acceptance, freezes, replay windows y ranking evidence package para Paper 2.
- `docs/clinical/`: protocolo clinico, washout ortho-k, SOP de armonizacion de dispositivos, CRF, privacy boundary y material operativo del piloto.
- `docs/adr/ADR-0010-*` + `tests/test_no_legacy_imports_in_v1_paths.py`: cuarentena legacy con auditoria de imports.

## Que Falta, Sigue Bloqueado O Es Ausencia Intencional

### Ausencia Intencional Por Diseno

- No hay fit individual canonico para regimenes `A/B`.
- No hay `u_ENV` operacionalizado en el runtime v1.
- No hay ruido de proceso libre, GP residual ni red residual.
- No hay thresholds numericos aprobados para acceptance de Paper 2.

### Bloqueos Correctos De Governance

- `experiments/acceptance.py` mantiene `blocked` cuando faltan thresholds; el estado correcto no es `pass` ni `fail`.
- La politica de ranking sigue siendo model-conditioned y no clinicamente asentada.

### Gaps Reales De Integracion

- La ruta principal `report_patient` sigue construyendo el reporte contrafactual desde `fit_constrained_eye`, no desde `fit_admissible_set` + `run_robust_counterfactual_ranking`.
- El repo no tiene un linter de estilo general configurado; hoy el gate mas cercano es contractual (`audit-v1-imports`, schemas y tests).
- Parte del boundary clinico fuerte vive en QC/clasificador y no enteramente en el schema bruto; eso es valido, pero exige disciplina para no confundir "schema valido" con "fit soportado".

## Riesgos De Inconsistencia Matematica

- **Dualidad v1 vs legacy.** El bootstrap legacy conserva otra semantica de estado/unidades. Si alguien lo interpreta como equivalente al canon v1, se rompe la correspondencia matematica del repo.
- **Tiempo continuo de entrada vs grilla mensual de inferencia.** El loader entra por fechas reales y el clasificador/fitter cierran intervalos via redondeo a meses enteros. Es una decision operativa razonable, pero puede introducir ambiguedad cerca de bordes submensuales.
- **Ranking puntual sobre soporte ancho.** El repo ya implementa set-valued + abstencion; mantener como salida principal un ranking puntual aumenta el riesgo de forzar un ganador unico cuando el conjunto admisible sigue siendo ancho.
- **Passthrough ambiental mal leido como variable operativa.** Si `environment_context` se consume como si ya alimentara `u_ENV`, aparece drift entre contrato y ecuaciones.
- **Lectura incorrecta de `beta_C` y `beta_N`.** Si la biblioteca `beta_C` se usa como magnitud clinica absoluta o `beta_N` se lee como freno estructural, la interpretacion matematica del modelo queda falseada.
- **Provenance observacional incompleta o mal serializada.** El operador observacional ya depende de cicloplejia, device bias y washout. Si esos metadatos se relajan aguas arriba, el fit puede parecer mejor soportado de lo que realmente esta.

## Riesgos De Overclaim

- Presentar ranking contrafactual o ranking de replay como eficacia clinica comparativa asentada.
- Hablar de causalidad cuando el pipeline actual es observacional, sintetico o model-conditioned.
- Tomar mejoras refractivas bajo ortho-k como si probaran enlentecimiento estructural.
- Comunicar `blocked` en Paper 2 como si fuera fallo del modelo en vez de threshold governance no cerrada.
- Usar un resultado puntual de fit o de contrafactual sin arrastrar `low_confidence_reasons`, `non_identifiability_causes` y soporte por regimen.
- Inventar thresholds, effect sizes o performance numbers no congelados por spec/pilot.
- Introducir o propagar PHI en ejemplos, CRFs, logs o docs clinicas.

## Plan De Ejecucion Recomendado En 8 Pasos

1. Hacer que la ruta user-facing de contrafactual ofrezca una salida robusta basada en `fit_admissible_set` y `run_robust_counterfactual_ranking`, con `evaluable/gray_zone/abstain` visible.
2. Extender schemas y reportes para que la semantica de abstencion y conjunto admisible quede expuesta del mismo modo que hoy se exponen `low_confidence_reasons`.
3. Congelar y testear mejor la politica de discretizacion temporal clinica: como se redondean meses, cuando una visita cuenta y como se tratan bordes submensuales.
4. Mantener la cuarentena legacy como gate duro: `make audit-v1-imports` debe seguir siendo obligatorio cada vez que se toque superficie v1.
5. Revisar el cruce `docs/clinical -> data/schemas -> io/qc_rules` para que ninguna regla clinica fuerte dependa solo de convencion humana si puede declararse machine-readable.
6. Mantener `environment_context` explicitamente como passthrough hasta nueva ADR/spec; si se quisiera operacionalizar, abrir primero cambio cientifico y no solo cambio de runtime.
7. Mantener acceptance de Paper 2 en estado bloqueado hasta freeze/pilot suficientes; mejorar el lenguaje de CLI/report para que `blocked != fail`.
8. Tras cerrar los puntos anteriores, ejecutar una pasada de certificacion v1 y actualizar `README.md`, `docs/implementation/CONSISTENCY_AUDIT.md` y los golden reports para reflejar la superficie real del repo.

## Bottom Line

- Estado actual: repo util y razonablemente coherente para investigacion mecanistica v1, con fuerte boundary de no-causalidad y no-claims clinicos.
- Principal tension tecnica restante: la ruta por defecto de reporte contrafactual sigue siendo puntual aunque el repo ya dispone de infraestructura set-valued y de abstencion.
- Principal tension cientifica restante: no cerrar numericamente umbrales o eficacia clinica antes de soporte empirico congelado.
