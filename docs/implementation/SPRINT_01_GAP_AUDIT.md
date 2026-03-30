# Sprint 01 Gap Audit

## Alcance

Auditoría implementación-vs-spec del repositorio actual, usando como canon:

- `spec/MASTER_SPEC_v0.md`
- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `spec/POPULATION_LAYER_v1.md`
- `docs/adr/*.md`
- `docs/research/PAPER_1_THEORY.md`
- `docs/research/PAPER_2_IDENTIFIABILITY.md`
- `data/schemas/patient_longitudinal.schema.json`
- `README.md`

Restricción explícita de esta pasada:

- no cambiar ecuaciones;
- no cambiar parámetros congelados;
- no cambiar semántica científica;
- no proponer claims clínicos no soportados.

## Marco de lectura

Para evitar mezclar niveles de verdad:

- **Evidencia establecida**: restricciones duras ya congeladas por spec/ADR.
- **Hipótesis de trabajo**: apuestas del programa Paper 1 / Paper 2 todavía sujetas a falsificación.
- **Decisiones de diseño**: elecciones de arquitectura/software congeladas para v0/v1 aunque no sean “verdad del dominio”.

## Resumen ejecutivo

El repositorio ya contiene una **capa canónica v1 usable para Paper 2**: modelo mínimo de 3 estados, capa poblacional congelada, reducción algebraica para identificabilidad y tests que cubren varios criterios de aceptación matemáticos.

El gap principal no es científico sino de **integración de arquitectura**: el flujo operativo todavía corre sobre una capa bootstrap v0 de 4 estados y parámetros ad hoc en `state.py`, `dynamics.py`, `fit_individual.py` y `simulate.py`, mientras que la formulación aceptada para claims científicos vive en `model/minimal.py`, `population/frozen.py`, `inference/reduced_model.py` y `model/analysis.py`.

Conclusión operativa:

- el repo **sí implementa el núcleo matemático v1 en forma modular**;
- el repo **no implementa todavía el flujo completo canonizado** de ingestión clínica -> clasificación de régimen -> ajuste restringido -> simulación contrafactual -> reporte mínimo;
- Sprint 1 debe concentrarse en **alinear el stack operativo con el canon v1**, no en inventar nueva ciencia.

## 1. Qué partes del spec ya están implementadas

### 1.1 Evidencia establecida ya reflejada en código

- **AL como salida estructural primaria**: el estado mínimo usa `axial_length_mm` como variable primaria y la observación refractiva depende de `-gamma_L * L + N`.
- **Núcleo determinista discreto mensual**: `canonical_step()` implementa dinámica determinista sin ruido de proceso libre.
- **Canal óptico directo separado para orto-k**: `beta_N_signature` y `optical_nuisance_scale_D` están separados del canal estructural.
- **Curvas de referencia y operating point congelados**: `synthetic_reference_curves()`, `synthetic_population_params()` y `frozen_population_layer_v1()` reflejan la capa poblacional v1.
- **Consistencia algebraica en la variedad emetrópica**: existe test que verifica que `SE_pred(L_em, n_ref) = SE_em`.
- **Restricción de monotonicidad estructural práctica**: el rollout clampa la velocidad estructural a no negativa.

### 1.2 Hipótesis de trabajo ya representadas en código

- **Modelo mínimo publicable de 3 estados por ojo**: `MinimalState = [L, C, N]`.
- **Reducción cuasi-estacionaria para inferencia escasa**: `reduced_error_step()` y recuperaciones algebraicas de `q_eff` y drive neto.
- **Identificabilidad mínima con tres visitas sintéticas**: hay implementación exacta de recuperación de `q_eff` bajo el modelo reducido.
- **Observabilidad local con AL + SE**: existe análisis algebraico explícito y test unitario.

Estas piezas son coherentes con el canon, pero todavía no equivalen a un pipeline clínico o de Paper 2 completo.

### 1.3 Decisiones de diseño ya implementadas

- **Parámetros compartidos a nivel niño** y estados específicos por ojo: modelados en `ChildParams` vs `MinimalState`.
- **Firma estructural relativa `beta_C` y magnitud absoluta en `xi`**: respetado en `PopulationParams` y `ChildParams`.
- **Biblioteca de sensibilidad poblacional**: `class_agnostic_default`, `weak_ranked_structural`, `no_environment_effect`.
- **Capa JSON congelada**: `data/priors/frozen_population_v1.json` ya está materializada.

## 2. Inventario de módulos

| Módulo | Rol actual | Estado | Alineación con canon |
|---|---|---|---|
| `src/myopia_twin/model/minimal.py` | Núcleo canónico v1 de 3 estados, observación y priors sintéticos | Implementado | Alta |
| `src/myopia_twin/population/frozen.py` | Capa poblacional congelada v1 y biblioteca de sensibilidad | Implementado | Alta |
| `src/myopia_twin/inference/reduced_model.py` | Reducción algebraica para Paper 2 | Implementado parcial | Alta |
| `src/myopia_twin/model/analysis.py` | Observabilidad y estabilidad local | Implementado parcial | Alta |
| `src/myopia_twin/model/state.py` | Estado bootstrap v0 de 4 estados | Legacy activo | Baja |
| `src/myopia_twin/model/dynamics.py` | Dinámica bootstrap v0 con eficacias ad hoc por tratamiento | Legacy activo | Baja |
| `src/myopia_twin/model/observation.py` | Observación bootstrap v0 | Legacy activo | Baja |
| `src/myopia_twin/inference/fit_individual.py` | Solo inicialización heurística desde baseline | Esqueleto | Baja |
| `src/myopia_twin/simulation/simulate.py` | Simulación forward sobre la capa legacy | Implementado pero desalineado | Baja |
| `src/myopia_twin/domain/types.py` | Tipos clínicos básicos | Parcial | Media |
| `src/myopia_twin/treatment/ontology.py` | Ontología mínima de controles para la capa legacy | Parcial | Media-baja |
| `src/myopia_twin/evaluation/metrics.py` | Solo MAE | Muy incompleto | Baja |
| `tests/test_minimal_model.py` | Validación matemática mínima del núcleo v1 | Implementado | Alta |
| `tests/test_population_layer.py` | Verificación de capa poblacional y variedad emetrópica | Implementado | Alta |
| `tests/test_observability_analysis.py` | Criterios algebraicos de observabilidad/estabilidad | Implementado | Alta |
| `tests/test_simulation.py` | Pruebas del flujo legacy de simulación | Implementado pero desalineado | Baja |
| `tests/test_observation.py` | Pruebas de observación legacy | Implementado pero desalineado | Baja |

## 3. Gaps exactos priorizados

| Prioridad | Gap exacto | Riesgo | Acción propuesta |
|---|---|---|---|
| P0 | El flujo operativo principal sigue en la capa bootstrap v0 de 4 estados y no en el núcleo canónico v1 | Riesgo de drift científico: el repo ejecuta una semántica distinta de la aceptada para Paper 1 / Paper 2 | Reencaminar simulación, inicialización y ajuste hacia `model/minimal.py` y dejar la capa legacy como exploratoria/compatibilidad |
| P0 | No existe ajuste individual restringido según `INFERENCE_SPEC_v1` | No hay forma de afirmar personalización soportada por régimen ni recuperar `eta` con restricciones fisiológicas | Implementar fitter v1 con clasificación A/B/C/D, caja fisiológica, subconjunto estimable y residual robusto |
| P0 | No existe comparador contrafactual canonizado | El objetivo central del producto sigue sin una API auditable | Crear módulo de escenarios que altere solo `u_t` y mantenga fijo `theta_child`, con disclaimer explícito |
| P0 | No existe pipeline de ingestión desde `patient_longitudinal.schema.json` | El contrato de datos está congelado pero no conectado al motor | Implementar loader/validator/parser y mapeo de visitas a controles/observaciones mensuales |
| P1 | No existe harness reproducible de simulación sintética para la matriz de Paper 2 | No se puede ejecutar recuperación paramétrica, sensibilidad a missingness ni estabilidad de ranking contrafactual | Construir generador de cohortes sintéticas y matriz experimental estratificada por régimen |
| P1 | No existe etiquetado formal de confianza ni modo `refraction-only` degradado | El sistema no puede cumplir las restricciones de uso de ADR-0005 | Introducir `inference_regime`, `confidence_label` y guardrails de salida |
| P1 | No existe soporte bilateral niño-compartido en el ajuste | Se pierde una decisión de diseño clave del proyecto | Añadir API de paciente con parámetros compartidos y estados iniciales por ojo |
| P1 | Las correcciones deterministas del modelo residual no están implementadas | Riesgo de mezclar sesgos de protocolo con señal biológica | Definir capa residual auditable para cicloplejía, keratometría, orto-k washout y metadatos de sitio |
| P2 | Métricas de evaluación incompletas | No se puede cerrar DoD de ranking contrafactual ni calibración | Añadir métricas de ranking, recuperación paramétrica, cobertura y flags de baja confianza |
| P2 | Faltan ejemplos JSON sintéticos y scripts reproducibles | El repo no demuestra el flujo end-to-end | Crear fixtures sintéticos versionados y scripts mínimos de paper/demo |

## 4. Qué falta por objetivo

### 4.1 Simulación sintética Paper 2

**Ya existe**

- núcleo canónico v1;
- capa poblacional congelada;
- reducción algebraica;
- tests unitarios matemáticos base.

**Falta**

- generador de pacientes/ojos sintéticos reproducible con seed;
- generador de observaciones con regímenes A/B/C/D;
- inyección controlada de ruido de medida y missingness observacional;
- cambios de tratamiento y adherencia informativa;
- harness para la matriz experimental de Paper 2;
- métricas de recuperación paramétrica y estabilidad de ranking contrafactual;
- declaración formal de qué parámetros se congelan y cuáles se estiman en cada corrida.

**Juicio**

- **Evidencia establecida**: el modelo permite esta línea de trabajo.
- **Hipótesis de trabajo**: la recuperación será útil con 2–3 visitas y AL.
- **Decisión de diseño**: el sprint debe priorizar régimen C/D antes que intentar cubrir todo A/B con el mismo detalle.

### 4.2 Ajuste individual restringido

**Ya existe**

- inicialización canónica de estado mínimo;
- caja fisiológica infantil;
- fórmulas reducidas que sirven de warm start algebraico.

**Falta**

- clasificador formal de régimen A/B/C/D;
- definición de vector estimable `eta` por régimen;
- objetivo robusto con pesos AL/SE;
- optimización con restricciones duras;
- profile likelihood o al menos diagnóstico local para `q_eff` y `xi`;
- flags de no-identificabilidad;
- soporte de cambio terapéutico para habilitar inferencia de `xi`;
- integración con historial longitudinal real del esquema JSON.

**Juicio**

- **Evidencia establecida**: no deben liberarse `rho_C`, `rho_N` ni `C_0`.
- **Hipótesis de trabajo**: `q_eff` es recuperable con visitas informativas suficientes.
- **Decisión de diseño**: el fitter inicial debe ser explícitamente restringido y probablemente empezar por régimen C antes de D.

### 4.3 Comparador contrafactual

**Ya existe**

- dinámica forward determinista;
- controles mensuales en la capa mínima;
- separación estructural vs óptica para orto-k.

**Falta**

- builder de escenarios `baseline`, `no_treatment`, `current_treatment`, `alternative_treatment`;
- política de mantener `theta_child` fijo y alterar solo `u_t`;
- comparación de horizontes 12/24/36 meses;
- comparación AL y SE, no solo AL;
- guardrails por régimen para impedir claims fuertes en A/B;
- disclaimer textual congelado de simulación condicionada al modelo.

**Juicio**

- **Evidencia establecida**: la salida es contrafactual condicionada al modelo, no causal fuerte.
- **Hipótesis de trabajo**: la estabilidad del ranking contrafactual será uno de los outputs clave de Paper 2.
- **Decisión de diseño**: el comparador v1 debe montarse sobre el núcleo mínimo, no sobre `model/dynamics.py`.

### 4.4 Reporte mínimo

**Ya existe**

- nada equivalente a reporte clínico mínimo; solo componentes matemáticos sueltos.

**Falta**

- resumen textual del ajuste;
- régimen de inferencia visible;
- etiqueta de confianza / baja fiabilidad;
- tabla de inputs usados;
- AL/SE observado vs predicho;
- comparación de escenarios en texto estructurado;
- disclaimers de modo degradado y no-causalidad;
- serialización simple a Markdown/JSON para demo interna.

**Juicio**

- **Evidencia establecida**: la UI o reporte debe priorizar AL.
- **Hipótesis de trabajo**: un reporte sencillo puede ser suficiente para demo y Paper 2 interno.
- **Decisión de diseño**: en Sprint 1 basta un reporte serializable y auditable; no hace falta frontend sofisticado.

## 5. Desalineaciones concretas repo-vs-spec

### Desalineación 1: coexistencia de dos núcleos

El repo ya adoptó el canon v1 en documentación y en parte del código, pero el path ejecutable principal todavía usa:

- `EyeState = [L, N, G, C, age]`;
- eficacias absolutas por modalidad en `ModelParams`;
- dinámica ad hoc en `dynamics.py`;
- `fit_individual.py` como simple inicializador baseline;
- `simulate.py` conectado al stack legacy.

Esto contradice ADR-0004, que fijó el núcleo publicable en 3 estados con drive lento paramétrico.

### Desalineación 2: ontología terapéutica relativa vs ganancias absolutas legacy

El canon v1 congela:

- `beta_C` relativa y adimensional;
- magnitud absoluta en `xi`;
- `beta_N` óptica directa solo para orto-k.

La capa legacy introduce ganancias absolutas por modalidad en `ModelParams`, lo que vuelve a mezclar magnitud poblacional y efecto individual.

### Desalineación 3: inferencia declarada vs inferencia implementada

El spec de inferencia exige:

- tiering A/B/C/D;
- restricciones duras;
- ajuste robusto;
- diagnóstico de identificabilidad;
- etiquetado de confianza.

La implementación actual no pasa de:

- inicialización heurística;
- algunas identidades algebraicas sintéticas;
- ausencia de fitter longitudinal real.

### Desalineación 4: contrato de datos congelado pero no operacional

Existe schema JSON, pero no hay:

- validación programática;
- parser;
- mapeo de `adherence_band` a exposición efectiva;
- ensamblado mensual de visitas y controles;
- ejemplos JSON sintéticos validados.

## 6. Plan ejecutable para Sprint 1

1. **Congelar el boundary v1 de runtime**
   - Definir que toda nueva API de simulación, ajuste y contrafactual salga de `model/minimal.py` + `population/frozen.py`.
   - Mantener la capa legacy etiquetada como bootstrap/exploratoria, sin usarla para claims científicos.

2. **Implementar ingestión clínica auditable**
   - Añadir loader/validator para `patient_longitudinal.schema.json`.
   - Mapear visitas, tratamiento, adherencia y keratometría a observaciones y `ControlVector`.

3. **Implementar clasificador de régimen y flags de confianza**
   - Determinar A/B/C/D desde inputs reales.
   - Emitir `refraction-only` degradado cuando falte AL.
   - Bloquear comparaciones estructurales fuertes donde el canon las prohíbe.

4. **Construir fitter restringido v1**
   - Empezar por régimen C.
   - Usar inicialización canónica, caja fisiológica y residual AL/SE.
   - Incorporar warm start desde el modelo reducido.

5. **Extender a régimen D con tratamiento informativo**
   - Estimar `xi` solo cuando exista cambio terapéutico/exposición suficiente.
   - Registrar cuando `xi` no sea identificable y degradar la salida.

6. **Construir harness sintético de Paper 2**
   - Generar cohortes reproducibles.
   - Correr matriz por número de visitas, presencia de AL, historial terapéutico, ruido y missingness.
   - Medir recuperación paramétrica, MAE AL/SE y estabilidad de ranking contrafactual.

7. **Implementar comparador contrafactual mínimo**
   - Escenarios `baseline`, `no_treatment`, `current_treatment`, `alternative_treatment`.
   - Horizontes 12/24/36 meses.
   - Mantener `theta_child` fijo salvo escenarios explícitos de adherencia.

8. **Emitir reporte mínimo serializable**
   - Markdown o JSON auditable con régimen, confianza, ajuste observado-vs-predicho, escenarios y disclaimer.

## 7. Orden recomendado de ejecución

Si Sprint 1 debe ser corto y defensible, el orden correcto es:

1. `ingestión + régimen`;
2. `runtime v1 único`;
3. `fitter C`;
4. `harness sintético`;
5. `fitter D`;
6. `comparador`;
7. `reporte`.

No conviene empezar por UI/reporting antes de tener:

- régimen de inferencia;
- fitter restringido;
- runtime unificado.

## 8. Riesgos y guardrails del sprint

- No reintroducir eficacias absolutas por modalidad fuera de la capa congelada v1.
- No declarar comparaciones estructurales fuertes en régimen A o B.
- No estimar `xi` sin cambio terapéutico informativo.
- No degradar el núcleo v1 para acomodar el path legacy.
- No presentar la biblioteca `beta_C` como ranking clínico definitivo entre modalidades.

## 9. Decisión arquitectónica recomendada

Para Sprint 1, la decisión correcta es:

- **preservar** la capa legacy como material histórico y de compatibilidad si hace falta;
- **promover** la capa mínima v1 a runtime principal;
- **construir** encima de esa capa el fitter, el comparador y el reporte;
- **dejar explícito** en código y tests qué partes son canon científico, qué partes son hipótesis de Paper 2 y qué partes son decisiones de producto.

Ese cambio no altera ciencia congelada. Solo elimina ambigüedad de arquitectura.
