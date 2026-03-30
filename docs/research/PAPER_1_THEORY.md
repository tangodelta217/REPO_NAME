# Paper 1 — Theory Note / Freezeable Manuscript Backbone

## Status and function

Este documento reemplaza el outline previo de Paper 1 por una note editorialmente congelable y alineada con el canon v1 del repositorio.

Paper 1 debe leerse como un manuscrito fundacional, teórico y de especificación científica del gemelo digital determinista de miopía pediátrica axial. No es un paper de validación clínica prospectiva, no es un paper de readiness clínica y no debe leerse como un comparador terapéutico definitivo.

## 1. Propósito exacto de Paper 1

El propósito exacto de Paper 1 es fijar, de forma reproducible y auditable:

- el problema clínico exacto que el proyecto formaliza;
- el alcance y las exclusiones del sistema v1;
- la elección de AL como endpoint estructural primario y de SE como salida clínica secundaria requerida;
- el núcleo canónico del modelo `x_t = [L_t, C_t, N_t]^T`;
- la semántica de observaciones, controles, parámetros y contrafactuales;
- el boundary de inferencia por régimen de datos;
- la lectura correcta de la capa poblacional congelada;
- los claims permitidos y no permitidos para el manuscrito.

La pregunta central de Paper 1 no es si el sistema ya está validado clínicamente. La pregunta central es si existe una formulación mecanística, parsimoniosa e interpretable capaz de sostener simulaciones individuales auditables a partir de visitas longitudinales escasas sin abandonar el anclaje fisiológico y la disciplina de especificación.

## 2. Alcance y exclusiones

### Alcance

Paper 1 cubre:

- miopía axial pediátrica típica dentro del dominio operativo congelado de 6.0 a 15.0 años;
- una formulación determinista, discreta, mensual y a nivel de ojo;
- parámetros latentes compartidos a nivel niño y estados iniciales específicos por ojo;
- observaciones clínicas mínimas basadas en AL y SE, con queratometría y metadatos de medición cuando existan;
- contrafactuales condicionados al modelo para investigación mecanística y planificación científica del repositorio.

### Exclusiones

Paper 1 no debe reclamar ni sugerir:

- validación clínica cerrada;
- performance prospectiva en cohortes reales;
- readiness clínica o despliegue asistencial;
- inferencia causal fuerte;
- ranking terapéutico definitivo;
- norma clínica externa o percentiles poblacionales;
- nuevos estados latentes, ruido de proceso libre, GP residual o redes neuronales residuales.

El bootstrap legacy de 4 estados permanece fuera del canon científico de Paper 1. Puede sobrevivir como compatibilidad o exploración histórica del repositorio, pero no como base de claims científicos del manuscrito.

## 3. Problema clínico exacto que el modelo formaliza

El problema clínico exacto que el modelo formaliza es el siguiente: en la práctica clínica, ante un niño con miopía en progresión, se intenta estimar una trayectoria estructural esperable en los próximos 12 a 36 meses, evaluar cómo podría desviarse bajo intervenciones razonables y valorar si la respuesta observada tras 6 a 12 meses sería consistente, dentro del modelo, con mantener, escalar o cambiar tratamiento.

El proyecto no intenta resolver "toda la miopía". Formaliza una tarea más estrecha y científicamente auditable:

> estimación personalizada de trayectoria axial y refractiva, junto con comparación contrafactual condicionada al modelo de estrategias de control, en miopía pediátrica axial típica y bajo datos longitudinales escasos.

La relevancia clínica de esa tarea viene de que la progresión estructural se expresa primariamente como elongación axial. Por eso el manuscrito debe mantener explícita la diferencia entre cambio refractivo observado y cambio estructural subyacente, especialmente en contextos como ortho-k donde la vía óptica/corneal puede modificar SE sin equivaler automáticamente a freno axial.

## 4. Núcleo canónico del modelo

### 4.1 Endpoint primario, salida secundaria, unidad y base temporal

- AL es el endpoint estructural primario del proyecto.
- SE es una salida clínica secundaria requerida.
- La unidad computacional es el ojo.
- La malla interna es discreta y mensual, con `Delta t = 1 mes`.
- Las visitas externas pueden ser irregulares, pero la dinámica interna y las persistencias discretas se interpretan siempre sobre esa malla mensual.

### 4.2 Estado canónico

El estado científico canónico del sistema es:

\[
x_t =
\begin{bmatrix}
L_t \\
C_t \\
N_t
\end{bmatrix}
\]

donde:

- `L_t` es la longitud axial en `mm`;
- `C_t` es la señal inhibitoria rápida efectiva sobre el crecimiento en `mm/month`;
- `N_t` es el componente refractivo no axial en `D`.

Paper 1 debe tratar esta elección como una decisión canónica ya cerrada para claims científicos. No debe presentar como abierta la dimensionalidad del estado latente.

### 4.3 Drive lento paramétrico

La propensión estructural excesiva no entra como estado libre adicional. En v1 se representa como un drive lento paramétrico:

\[
\mu_t = \mu_0 \exp\big(-\lambda_\mu(a_t-a_0)\big)
\]

Esta construcción debe describirse como una decisión de cierre de modelo y no como una variable fisiológica directamente observada.

### 4.4 Controles y semántica de exposición

Los controles se representan como:

\[
u_t =
\begin{bmatrix}
u_t^{AT} \\
u_t^{SP} \\
u_t^{SCL} \\
u_t^{OK} \\
u_t^{ENV}
\end{bmatrix}
\in [0,1]^5
\]

Cada componente representa exposición efectiva ya ponderada por adherencia. Paper 1 debe preservar esta lectura: el control no es un nombre comercial ni una promesa causal, sino una entrada operacional del modelo.

### 4.5 Observaciones

La salida clínica ideal del sistema es:

\[
h(x_t,w_t)=
\begin{bmatrix}
L_t \\
-\gamma_L L_t + N_t
\end{bmatrix}
\]

donde los metadatos exógenos `w_t` incluyen edad, queratometría y contexto de medición. La observación real en visita se escribe como:

\[
y_t = M_t h(x_t,w_t) + \varepsilon_t
\]

con `M_t` como matriz de selección que codifica qué variables fueron efectivamente medidas. Esto obliga al manuscrito a distinguir entre:

- estado interno;
- salida clínica ideal;
- observación visit-level realmente disponible;
- semántica de adquisición dependiente del protocolo.

### 4.6 Parámetros y cierre basal

La separación canónica de parámetros es:

- parámetros poblacionales congelados;
- parámetros compartidos por niño;
- estados iniciales por ojo.

En v1:

- los términos poblacionales congelados incluyen `gamma_L`, `rho_C`, `rho_N`, `lambda_mu`, `kappa_N`, `L_em(a)`, `g_em(a)`, `SE_em(a)`, `n_ref(a,K)`, `beta_C` y `beta_N`;
- los parámetros estimables a nivel niño quedan restringidos, según régimen, a `mu_0`, `q_eff` y `xi`;
- los estados iniciales por ojo son `L_0` y `N_0`.

`C_0` no se estima libremente en el MVP. Se fija canónicamente por cierre cuasi-equilibrado en baseline:

\[
C_0 = q_{\mathrm{eff}}\big(L_0-L_{em}(a_0)\big)+\xi\,\beta_C^\top u_0
\]

### 4.7 Dinámica discreta mensual

La dinámica canónica v1 queda:

\[
L_{t+1} = L_t + \Delta\big(g_{em}(a_t)+\mu_t-C_t\big)
\]

\[
C_{t+1} = \rho_C C_t + (1-\rho_C)\Big(q_{\mathrm{eff}}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t\Big)
\]

\[
N_{t+1} = \rho_N N_t + (1-\rho_N)n_{ref}(a_t,K_t) + \kappa_N\,\beta_N^\top u_t
\]

El rollout estructural usado para ajuste debe respetar la restricción dura:

\[
g_{em}(a_t)+\mu_t-C_t \ge 0
\]

La base del modelo sigue siendo determinista. La incertidumbre se expresa por escenarios, cajas fisiológicas y diagnósticos de identificabilidad, no por ruido de proceso libre dentro de la dinámica base.

## 5. Política de inferencia por regímenes A/B/C/D

La política A/B/C/D debe aparecer en Paper 1 como boundary de inferencia admisible, no como claim de validación clínica.

- Régimen A: `SE` cicloplejico solo. Permite offset refractivo compuesto y forecast degradado. No permite presentar AL individual precisa, `q_eff`, `mu_0` ni `xi` como inferidos con pretensión estructural fuerte.
- Régimen B: `SE + K`. Mejora la desambiguación del componente no axial, pero no autoriza claims equivalentes a disponer de AL medida.
- Régimen C: `SE + AL`. Permite inferir `L_0`, `N_0`, drive neto y `q_eff` cuando existen al menos tres visitas informativas.
- Régimen D: `SE + AL + tratamientos`. Añade la posibilidad de inferir `xi` cuando existe variación terapéutica informativa y adherencia razonablemente trazable.

El manuscrito debe dejar claro que esta estratificación:

- limita qué puede afirmarse con cada conjunto de datos;
- evita sobreinterpretar visitas escasas;
- no equivale a una validación empírica cerrada de cada régimen;
- no implica que todas las implementaciones runtime tengan el mismo grado de madurez operativa.

## 6. Capa poblacional congelada como operating point

La capa poblacional v1 debe describirse como un operating point versionado para simulación, inferencia restringida, sensibilidad e investigación mecanística. No debe presentarse como norma clínica universal.

Esto implica que:

- `L_em(a)`, `g_em(a)`, `SE_em(a)` y `n_ref(a,K)` fijan una referencia operativa del sistema;
- `gamma_L`, `rho_C`, `rho_N`, `lambda_mu` y `kappa_N` son parámetros congelados del operating point;
- la caja fisiológica de `mu_0`, `q_eff` y `xi` es una restricción de inferencia del repositorio, no un atlas clínico universal;
- la provenance congelada de la capa poblacional debe leerse desde `data/priors/frozen_population_v1.json` y `data/priors/frozen_population_v1.provenance.json`.

Paper 1 puede usar esta capa como soporte de consistencia matemática y reproducibilidad, pero no para reclamar transportabilidad clínica externa, percentiles normativos o jerarquías terapéuticas definitivas.

## 7. Semántica de `beta_C` y `beta_N`

### 7.1 `beta_C`

`beta_C` es una firma estructural relativa y adimensional. Su función es codificar la forma relativa del canal estructural de control dentro del operating point v1.

Paper 1 debe preservar dos afirmaciones simultáneas:

- la población congela solo la firma relativa;
- la magnitud estructural absoluta de respuesta vive en el parámetro infantil `xi`.

Por tanto, `beta_C` no debe promocionarse a eficacia clínica absoluta por modalidad.

### 7.2 `beta_N`

`beta_N` es una firma adimensional del canal óptico/corneal directo en la vía refractiva. Su magnitud observacional la fija `kappa_N` en dioptrías. En v1 solo ortho-k activa este canal.

La consecuencia editorial obligatoria es que Paper 1 no puede equiparar automáticamente una mejora refractiva observada bajo ortho-k con enlentecimiento estructural. Esa separación es parte del canon, no una nota opcional.

## 8. Contrafactuales model-conditioned

Los contrafactuales de Paper 1 deben presentarse explícitamente como model-conditioned. En la especificación de inferencia v1 se generan alterando `u_t` y manteniendo fijo `theta_child`, salvo que se declare un escenario explícito de no adherencia u otra perturbación también condicionada al modelo.

Esto significa que un contrafactual del repositorio:

- es una simulación mecanística auditada bajo las ecuaciones y congelamientos del modelo;
- no es inferencia causal fuerte;
- no es recomendación terapéutica individual;
- no liquida confusión de indicación ni sesgos de selección clínicos;
- requiere cautela adicional cuando el régimen observacional no soporta separación estructural suficiente.

## 9. Limitaciones y falsificadores

Paper 1 debe mantener lenguaje de research-only en los puntos donde el soporte es de hipótesis de trabajo o de consistencia interna del repositorio.

### Limitaciones estructurales

- La utilidad de una formulación mecanística de baja dimensión bajo datos longitudinales escasos sigue siendo una hipótesis de trabajo, no un hecho clínicamente validado.
- La identificabilidad individual depende del régimen de datos, de la informatividad de las visitas y de la calidad del protocolo de medición.
- Los cierres algebraicos, la consistencia interna del repositorio y la evidencia sintética propia no sustituyen validación clínica externa.
- La semántica observacional depende de cicloplejía, washout de ortho-k y provenance del dispositivo; cuando esos gates fallan, el valor interpretativo del régimen activo se degrada.
- La capa poblacional v1 requiere futura recalibración cuando exista cohorte real suficientemente trazable.
- El manuscrito no debe extrapolar fuera del dominio operativo de 6.0 a 15.0 años ni a miopía sindrómica, patológica o de inicio muy precoz.

### Falsificadores relevantes del programa

Paper 1 debe retener como falsificadores o señales de revisión de modelo, entre otros:

- estimaciones recurrentes de `q_eff <= 0`;
- necesidad sistemática de acortamiento axial para ajustar cohortes reales;
- ausencia de señal estructural en AL pese a cambios terapéuticos informativos con adherencia razonablemente conocida;
- dependencia extrema del componente `N_t` para explicar progresión estructural fuera del contexto óptico esperado.

## 10. Claims permitidos y no permitidos

### Evidencia establecida

- AL es el endpoint estructural primario del proyecto y SE es una salida clínica secundaria requerida.
- La señal refractiva no debe interpretarse automáticamente como señal estructural, especialmente con ortho-k.
- La semántica observacional requiere protocolización explícita de medición, cicloplejía, washout y provenance del dispositivo.

### Hipótesis de trabajo

- Una formulación mecanística, parsimoniosa e interpretable puede sostener simulaciones individualizadas interpretables y potencialmente informativas para investigación bajo datos longitudinales escasos.
- El régimen reducido y la estratificación por datos pueden ser suficientes para preservar identificabilidad práctica en una fracción relevante de casos.

### Decisiones de diseño

- El motor base es determinista, discreto, mensual y a nivel de ojo.
- El núcleo canónico para claims científicos es `x_t = [L_t, C_t, N_t]^T`.
- `mu_t` entra como drive lento paramétrico y no como estado libre.
- La inferencia se limita por regímenes A/B/C/D.
- La capa poblacional v1 es un operating point congelado.
- `beta_C` es relativa y adimensional; `beta_N` preserva un canal óptico/corneal directo para ortho-k.

### Especulación y claims no permitidos

Paper 1 no debe afirmar ni insinuar que:

- el gemelo digital ya está clínicamente validado;
- existe readiness clínica para uso asistencial;
- los contrafactuales equivalen a causalidad terapéutica;
- `beta_C` cuantifica eficacia clínica absoluta;
- la capa poblacional v1 equivale a una norma clínica externa;
- el ranking entre modalidades terapéuticas está cerrado;
- el régimen refraction-only permite inferencia estructural equivalente al uso con AL.

Para control editorial adicional, los claims manuscript-facing deben mantenerse consistentes con `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`.

## 11. Inventario mínimo esperado de figuras y tablas

### Figuras

- Figura 1. Problema clínico formalizado y boundary de uso de Paper 1.
- Figura 2. Arquitectura canónica del modelo con estado `x_t = [L_t, C_t, N_t]^T`, controles `u_t`, observaciones `y_t` y parámetros congelados vs estimables.
- Figura 3. Geometría conceptual del canal estructural y del canal óptico directo, destacando la separación de ortho-k.
- Figura 4. Política de inferencia por regímenes A/B/C/D como boundary de claims, no como ranking de validación.

### Tablas

- Tabla 1. Variables, unidades y semántica del estado, observaciones y controles.
- Tabla 2. Qué se congela y qué se estima en v1.
- Tabla 3. Claims permitidos, claims no permitidos y truth status del manuscrito.
- Tabla 4. Limitaciones, falsificadores y no-go claims.

## 12. Referencias canónicas y trazabilidad obligatoria

El backbone de Paper 1 debe referenciar explícitamente, como mínimo, los siguientes artefactos del repositorio:

### Especificaciones científicas

- `spec/MASTER_SPEC_v0.md`
- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `spec/POPULATION_LAYER_v1.md`

### ADRs científicos y de cierre operativo

- `docs/adr/ADR-0001-primary-endpoint-axial-length.md`
- `docs/adr/ADR-0002-deterministic-state-space-core.md`
- `docs/adr/ADR-0003-eye-as-unit-monthly-grid.md`
- `docs/adr/ADR-0004-minimal-publicable-dynamics.md`
- `docs/adr/ADR-0005-inference-tiering-by-data-regime.md`
- `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md`
- `docs/adr/ADR-0007-time-base-and-units-closure.md`
- `docs/adr/ADR-0010-legacy-quarantine-and-public-api.md` para dejar explícito que el bootstrap legacy no es el canon científico v1 de Paper 1.

### Priors congelados y provenance

- `data/priors/frozen_population_v1.json`
- `data/priors/frozen_population_v1.provenance.json`
- `docs/research/FROZEN_PRIOR_PROVENANCE_v1.md`
- `docs/research/PRIOR_PROVENANCE_SCHEMA_v1.md`

### Protocolos de observación y medición

- `docs/clinical/CLINICAL_PROTOCOL_v1.md`
- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`

### Fuentes externas de encuadre conservador

- IMI Clinical Myopia Control Trials and Instrumentation Report, como apoyo al framing conservador de AL/SE y a la cautela sobre protocolización de medición.
- IMI terminology editorial on myopia correction/control/management, como apoyo al uso prudente del lenguaje sobre control y manejo.
- TRIPOD+AI statement, solo como lente parcial para intended use, transparencia y control de overclaim; no como checklist completo de validación para Paper 1.
- PROBAST+AI, solo como lente parcial para aplicabilidad y control de sobreinterpretación; no como evaluación formal completa de riesgo de sesgo para Paper 1.

Estas referencias externas sirven como anclaje editorial conservador. No constituyen validación externa del modelo del repositorio ni cambian el canon científico interno.

## 13. Cierres canónicos de cuestiones antes abiertas

Las preguntas bloqueantes del outline previo ya no deben presentarse como abiertas en Paper 1.

- La dimensionalidad final del estado latente canónico queda cerrada en tres estados: `L`, `C` y `N`.
- El rebound no entra como estado canónico de v1. Cualquier formulación con estado adicional de rebound debe tratarse, si alguna vez se explora, como trabajo futuro no canónico y fuera del claim central de Paper 1.
- El bootstrap legacy de 4 estados queda explícitamente fuera del backbone científico recomendado para el manuscrito.

Por tanto, este documento no mantiene blocking questions abiertas. Mantiene límites, hipótesis de trabajo y no-go claims, que es distinto.
