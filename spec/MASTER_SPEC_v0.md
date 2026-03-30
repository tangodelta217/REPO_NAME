# Myopia Digital Twin — Especificación Maestra v0

**Estado:** fundacional v0  
**Propósito del documento:** actuar como especificación maestra inicial del proyecto y como fuente canónica para arrancar un repositorio Git, un programa de investigación y un MVP software.

---
> **Nota de gobierno de parámetros poblacionales:** la capa poblacional congelada para Paper 2 / MVP quedó definida en `spec/POPULATION_LAYER_v1.md`. Las curvas y firmas poblacionales de tratamiento deben tomarse de ese archivo, no de valores ad hoc en notebooks o scripts.

> **Nota de gobierno del repositorio:** el núcleo matemático recomendado quedó refinado en `spec/MATH_MODEL_v1.md` y `spec/INFERENCE_SPEC_v1.md`. La formulación de 4 estados en este documento debe considerarse bootstrap histórico, no la capa canónica para claims científicos.

---

## 1. Tesis científica del proyecto

Proponemos desarrollar un **gemelo digital determinista del crecimiento ocular pediátrico para miopía** que represente, a nivel individual, la dinámica de elongación axial, su traducción refractiva y la modulación inducida por tratamiento. El núcleo será un **modelo dinámico de espacio de estados**, con longitud axial como variable estructural primaria, equivalente esférico ciclopléjico como observación secundaria y un conjunto pequeño de estados latentes que capturen propensión de crecimiento, compensación rápida y respuesta a intervención. El objetivo no es producir una caja negra predictiva, sino un motor **mecanístico, reproducible e interpretable** capaz de responder preguntas contrafactuales del tipo: *si este niño siguiera sin tratamiento, o si cambiáramos hoy a atropina / lente óptica / combinación, cómo se desviaría su trayectoria esperada en 12, 24 y 36 meses*.

La tesis central es que, para la **miopía axial pediátrica típica**, una representación determinista de baja dimensión, calibrada con fisiología mínima y restringida por biometría longitudinal escasa, puede ser clínicamente útil antes de disponer de una base de datos masiva. El programa se valida en tres escalones: formalización teórica, identifiabilidad por simulación con datos sintéticos y pilotaje clínico con trayectorias reales. La propuesta prioriza **longitud axial** sobre refracción aislada, porque refleja mejor el crecimiento estructural relevante para riesgo futuro y es menos vulnerable a artefactos de acomodación y a cambios corneales inducidos por orto-k.

---

## 2. Problema clínico exacto que resolvemos y por qué es relevante

### Problema clínico exacto

En la consulta, el clínico necesita decidir para un niño con miopía en progresión:

1. **Cuál es la trayectoria esperable sin tratamiento** en los próximos 12–36 meses.
2. **Cuánto podría desviarse esa trayectoria** bajo cada intervención razonable.
3. **Si la respuesta observada** tras 6–12 meses justifica continuar, escalar o cambiar de tratamiento.

Hoy esa decisión se toma, en gran medida, con promedios poblacionales, reglas heurísticas y lectura manual de visitas seriadas. Falta un motor individualizado que integre edad, biometría, refracción, factores de riesgo y tratamiento previo en una misma simulación coherente.

### Relevancia clínica

Esto importa porque la miopía pediátrica es un proceso de elongación axial y la carga futura de complicaciones aumenta con mayor miopía y mayor longitud axial final. Además, el inicio más temprano tiende a producir más años de progresión acumulada. Un sistema que cuantifique la trayectoria estructural y no solo el cambio de gafas puede mejorar selección terapéutica, monitorización de respuesta y comunicación con familias.

### Qué resuelve exactamente el proyecto

No resuelve “toda la miopía”. Resuelve una tarea concreta:

> **estimación personalizada de trayectoria axial/refractiva y comparación contrafactual de estrategias de control en miopía pediátrica axial típica, bajo datos longitudinales escasos.**

---

## 3. Wow statement

> **Un motor que diga, para este niño y este ojo, no solo cómo está creciendo, sino cuánto de ese crecimiento todavía podemos desviar si cambiamos hoy la intervención.**

---

## 4. Evidencia establecida

Esta sección recoge restricciones duras del dominio que el diseño debe respetar.

### 4.1 Miopía pediátrica y variable estructural principal

- La miopía pediátrica típica es, en esencia, un proceso de **elongación axial excesiva**.
- La **longitud axial** es el biomarcador estructural más importante para seguimiento del crecimiento ocular y para contextualizar riesgo futuro.
- El equivalente esférico es útil, pero puede estar sesgado por acomodación, protocolo de cicloplejía y, en orto-k, por cambios corneales que no equivalen directamente a freno estructural.

### 4.2 Fisiología relevante para el modelado

- El crecimiento ocular está regulado por señales visuales relacionadas con **desenfoque retiniano**.
- Parte del procesamiento es **local al ojo**, con participación de retina periférica.
- La **coroides** actúa como componente activo del control de crecimiento y puede mediar respuestas rápidas.
- La **esclera** expresa cambios de matriz extracelular y propiedades biomecánicas asociadas al crecimiento.
- Atropina afecta el crecimiento ocular por mecanismos que **no se reducen simplemente a acomodación**.

### 4.3 Riesgo y factores modificables

- Mayor tiempo al aire libre **retrasa el inicio** de la miopía; su efecto sobre progresión ya establecida es más heterogéneo.
- Educación / presión educativa y trabajo próximo están vinculados con mayor miopía; la relación específica con pantallas sigue siendo menos limpia que con exposición educativa total y trabajo próximo.
- Antecedente parental miope aumenta riesgo.

### 4.4 Intervenciones con evidencia razonable

- Atropina, orto-k, lentes de contacto multifocales/dual-focus y gafas específicas para control de miopía pueden **ralentizar progresión**.
- La magnitud del efecto, la durabilidad y la evidencia de largo plazo no son uniformes entre modalidades.
- La evidencia de más de 2 años, y especialmente sobre suspensión y rebote, sigue siendo incompleta.
- Terapias de luz roja han mostrado señales de eficacia a corto plazo, pero su seguridad y validez a largo plazo no están suficientemente cerradas para formar el núcleo del MVP.

### 4.5 Implicación directa para el proyecto

Estas observaciones obligan a que el gemelo digital:

1. trate la **longitud axial** como salida primaria;
2. permita combinar variables estructurales y refractivas;
3. represente un componente **rápido** y otro **estructural lento**;
4. no equipare “cambio refractivo” con “cambio anatómico”;
5. modele tratamientos como **controles sobre dinámica**, no como etiquetas estáticas.

---

## 5. Hipótesis de trabajo

Estas no son verdades cerradas; son las apuestas científicas mínimas para que el proyecto arranque.

1. **Hipótesis de dimensionalidad útil.**  
   La progresión de la miopía axial pediátrica típica puede capturarse, con utilidad clínica, mediante un sistema determinista de **4 estados** por ojo, más parámetros latentes compartidos a nivel niño.

2. **Hipótesis de separabilidad temporal.**  
   Existe una separación práctica entre:
   - un componente **estructural lento** (elongación axial),
   - un componente **óptico/refractivo** parcialmente desacoplable,
   - y un componente **rápido de compensación** que recoge respuesta visual/coroidea.

3. **Hipótesis de transportabilidad parcial.**  
   La propensión individual al crecimiento ocular es más estable y transportable entre escenarios contrafactuales que la trayectoria observada cruda bajo decisiones clínicas históricas.

4. **Hipótesis de personalización con pocos datos.**  
   Con 2–3 visitas longitudinales y priors fisiológicos/literarios fuertes, es posible ajustar parámetros individuales útiles para simulación de corto-medio plazo.

5. **Hipótesis de bilateralidad compartida.**  
   OD y OS comparten una parte importante de la susceptibilidad y la respuesta a tratamiento, aunque cada ojo mantenga condiciones iniciales propias.

6. **Hipótesis de utilidad antes de big data.**  
   Se puede construir una primera versión defendible del sistema con:
   - ecuaciones explícitas,
   - datos sintéticos,
   - y un piloto pequeño,
   antes de disponer de una cohorte grande y heterogénea.

---

## 6. Decisiones de diseño congeladas ahora

Estas decisiones conviene congelarlas en v0 para evitar deriva de arquitectura.

### 6.1 Alcance clínico

- **In scope v0:** miopía axial pediátrica típica, aproximadamente 6–15 años.
- **Fuera de scope v0:** miopía sindrómica, patológica o de inicio muy precoz (<5–6 años), adultos, cirugía refractiva, glaucoma, predicción de complicaciones retinianas agudas.

### 6.2 Núcleo matemático

- El motor v0 será **determinista**.
- La incertidumbre se representará como **envolvente de parámetros / escenarios**, no como ruido estocástico dentro de la dinámica base.
- La formulación canónica será un **modelo de espacio de estados en tiempo discreto mensual**.

### 6.3 Variable primaria y modos operativos

- **Output primario:** longitud axial.
- **Output secundario:** equivalente esférico ciclopléjico.
- Se admite un **modo degradado refraction-only** cuando no exista biometría, pero:
  - irá marcado como menor confianza,
  - no servirá para comparar orto-k frente a otras modalidades con la misma solidez.

### 6.4 Unidad computacional

- La unidad computacional será el **ojo**, con:
  - parámetros latentes compartidos por niño,
  - y estados iniciales específicos por ojo.

### 6.5 Ontología de intervención v0

Se congelan estas clases de control:

1. **Sin tratamiento / observación**
2. **Atropina** (concentración + adherencia)
3. **Gafas de control de miopía**
4. **Lentes de contacto blandas multifocales / dual-focus**
5. **Orto-k**
6. **Prescripción conductual** (tiempo al aire libre / higiene visual)
7. **Combinación** de las anteriores

### 6.6 Exclusiones deliberadas de v0

- No se integrará de inicio:
  - terapia de luz roja,
  - genética/poligenic risk,
  - OCT/fundus como requisito,
  - deep learning end-to-end.

### 6.7 Naturaleza de la salida contrafactual

- El motor producirá **contrafactuales condicionados al modelo**, no inferencias causales fuertes.
- La interfaz debe decir explícitamente:  
  **“esto es una simulación mecanística calibrada, no una garantía causal individual.”**

---

## 7. Preguntas abiertas críticas

1. ¿Cuánta heterogeneidad real puede absorber un modelo de 4 estados sin colapsar en sesgo sistemático?
2. ¿Debe el componente rápido modelarse explícitamente como “coroides/compensación”, o basta un término fenomenológico?
3. ¿Qué mínimo de visitas hace observables los parámetros individuales con estabilidad útil?
4. ¿Cómo codificar adherencia realista sin instrumentación continua?
5. ¿Qué curvas normativas de longitud axial son transportables a la población objetivo del piloto?
6. ¿Cuándo conviene introducir keratometría/corneal topography como parte del estado y no solo como covariable?
7. ¿Cómo modelar suspensión de tratamiento y posible rebote sin sobreajuste?
8. ¿Cuál debe ser el endpoint software primario del MVP: forecast, comparación contrafactual o monitorización de respuesta?

---

## 8. Casos de uso clínico prioritarios y no-prioritarios

### 8.1 Prioritarios

1. **Inicio de tratamiento en miopía reciente con riesgo de progresión**
   - Niño de 6–12 años.
   - Se desea comparar trayectoria esperada sin tratamiento vs atropina vs lente óptica vs orto-k.
   - Salida: curvas 12/24/36 meses, cambio axial esperado y semáforo de agresividad.

2. **Seguimiento de respuesta a 6–12 meses**
   - Niño ya tratado con 2 o más visitas.
   - Pregunta: ¿la respuesta observada está dentro de lo esperable para este perfil?
   - Salida: respuesta observada vs respuesta esperada vs recomendación de mantener/escalar.

3. **Escalada terapéutica**
   - Persistencia de elongación axial por encima del umbral esperado.
   - Salida: comparación contrafactual de continuar, cambiar modalidad o combinar.

4. **Comunicación con familia**
   - Explicar riesgo acumulado y beneficio esperado de actuar ahora.
   - Salida: visualización sencilla con escenario “actual”, “sin tratar” y “alternativa”.

5. **Sandbox de investigación**
   - Simular cohortes, criterios de inclusión y ventanas de seguimiento para estudios.

### 8.2 No-prioritarios

1. Miopía de inicio muy precoz y/o sospecha sindrómica.
2. Predicción de complicaciones degenerativas del polo posterior.
3. Optimización de terapias de luz roja o cromáticas.
4. Miopía adulta / young adult onset.
5. Cribado poblacional sin historia longitudinal.
6. Decisiones quirúrgicas o planificación refractiva.

---

## 9. Variables mínimas de entrada para un MVP sin base de datos grande

### 9.1 Mínimo duro para modo axial

Por paciente:

- `patient_id`
- `fecha_nacimiento` o `edad_en_visita`
- `sexo`
- `n_padres_miopes` = 0 / 1 / 2

Por visita y por ojo:

- `visit_date`
- `eye` = OD / OS
- `axial_length_mm`
- `spherical_equivalent_cycloplegic_D`
- `cycloplegia_flag`
- `current_treatment_class`
- `treatment_start_date` (si aplica)
- `adherence_band` = baja / media / alta / desconocida

Exposición resumida:

- `outdoor_hours_per_day_band`
- `nearwork_hours_per_day_band` (grosso modo)

### 9.2 Recomendación mínima operativa

- **Ideal:** al menos 2 visitas.
- **Aceptable para inicialización:** 1 visita, pero con mayor dependencia de priors.
- **No aceptable para benchmarking serio de orto-k:** ausencia de biometría axial.

### 9.3 Modo degradado refraction-only

Permitir:

- edad
- sexo
- SE ciclopléjico
- tratamiento
- padres miopes
- outdoor band

Pero el sistema debe advertir:

- menor fiabilidad estructural,
- imposibilidad de interpretar bien orto-k,
- mayor sensibilidad a protocolo refractivo.

---

## 10. Variables opcionales de alto valor si luego conseguimos instrumentación o piloto clínico

### 10.1 Muy alto valor para mejorar identificabilidad

- `keratometry_K1_K2`
- `corneal_topography_summary`
- `anterior_chamber_depth_mm`
- `lens_thickness_mm`
- `vitreous_chamber_depth_mm`
- `pupil_size_mm`
- `height_cm`
- `puberty_stage` o proxy madurativo

### 10.2 Alto valor para modos de tratamiento específicos

- `orthok_lens_design_summary`
- `optic_zone_diameter`
- `contact_lens_wear_time`
- `atropine_concentration`
- `atropine_dosing_frequency`

### 10.3 Alto valor para enriquecer el componente ambiental

- `wearable_light_exposure`
- `working_distance_objective`
- `continuous_nearwork_bouts`
- `sleep_regularidad`

### 10.4 Alto valor exploratorio / research-only en fases posteriores

- `choroidal_thickness_OCT`
- `fundus_posterior_pole_markers`
- `polygenic_risk_score`
- `ethnicity_detail`
- `device_manufacturer_and_protocol`

---

## 11. Definición del estado del sistema dinámico

## 11.1 Convención general

- Tiempo interno: **1 mes**
- Unidad primaria de simulación: **un ojo**
- Parámetros compartidos: a nivel **niño**
- Estados iniciales: a nivel **ojo**

## 11.2 Estados

Definimos el estado del ojo en el mes `t` como:

\[
x_t = [L_t, N_t, G_t, C_t]
\]

donde:

- `L_t` = **longitud axial** (mm)  
  Estado estructural lento y principal.

- `N_t` = **componente refractivo no axial** (D)  
  Resume contribuciones no explicadas directamente por longitud axial: óptica interna, cornea, lente cristalino y, en ciertos contextos, efecto residual de modalidad terapéutica.

- `G_t` = **drive latente de crecimiento axial** (mm/mes)  
  Propensión neta del ojo a elongarse en ausencia de freno suficiente.

- `C_t` = **estado rápido de compensación visual** (adimensional o señal latente)  
  Variable fenomenológica que representa la parte rápida/reversible del sistema visual-coroideo relevante para la regulación del crecimiento.

## 11.3 Controles

Definimos el vector de control:

\[
u_t = [u^{atro}_t, u^{opt}_t, u^{env}_t, u^{adh}_t]
\]

con:

- `u_atro_t`: concentración y régimen de atropina
- `u_opt_t`: clase de intervención óptica
- `u_env_t`: intervención conductual / exposición ambiental
- `u_adh_t`: adherencia efectiva

## 11.4 Salidas

Las salidas del sistema son:

\[
y_t = [AL_t, SE^{cyc}_t, SE^{noncyc}_t, RISK_t, RESP_t]
\]

donde:

- `AL_t` = longitud axial predicha
- `SE_cyc_t` = equivalente esférico ciclopléjico predicho
- `SE_noncyc_t` = equivalente esférico no ciclopléjico estimado si se necesita
- `RISK_t` = índice interno de riesgo/progresión
- `RESP_t` = índice interno de respuesta relativa al tratamiento

## 11.5 Parámetros latentes

A nivel niño:

\[
\theta_p = [\alpha_{base}, \alpha_{age}, \alpha_{outdoor}, \alpha_{near}, \alpha_{atro}, \alpha_{opt}, \alpha_{reb}, \alpha_{bilat}]
\]

Interpretación:

- `α_base`: susceptibilidad basal al crecimiento
- `α_age`: desaceleración ligada a edad/maduración
- `α_outdoor`: sensibilidad a tiempo al aire libre
- `α_near`: sensibilidad a carga próxima
- `α_atro`: respuesta a atropina
- `α_opt`: respuesta a intervención óptica
- `α_reb`: propensión a rebote tras cambios/suspensión
- `α_bilat`: acoplamiento entre ojos

A nivel ojo:

- `L_0^e`
- `N_0^e`
- `G_0^e`
- `C_0^e`

## 11.6 Dinámica propuesta v0

Forma general:

\[
G_{t+1} = \rho_G G_t + f_{age}(a_t;\theta_p) + f_{risk}(z_p;\theta_p) + f_{env}(u_t;\theta_p) - f_{treat}(u_t;\theta_p)
\]

\[
C_{t+1} = \rho_C C_t + g_{defocus}(u_t) + g_{env}(u_t)
\]

\[
L_{t+1} = L_t + \max(0, G_{t+1} - \kappa_C C_{t+1})
\]

\[
N_{t+1} = \rho_N N_t + h_{age}(a_t) + h_{opt}(u_t)
\]

\[
SE^{cyc}_t = \psi_0(a_t, sexo) - \psi_L L_t + N_t + \psi_C C_t
\]

### Lectura clínica de estas ecuaciones

- `L_t` acumula el crecimiento estructural relevante.
- `G_t` recoge la “presión de elongación”.
- `C_t` permite modelar una respuesta rápida que no debe confundirse con crecimiento anatómico estable.
- `N_t` evita forzar que toda variación refractiva pase por AL, algo especialmente importante cuando existen cambios corneales o componentes ópticos.

## 11.7 Qué NO pretende modelar v0

- No pretende reconstruir toda la biomecánica ocular.
- No pretende predecir patología degenerativa de alto miopes.
- No pretende representar todos los biomarcadores retinianos/coroideos medibles.
- No pretende demostrar causalidad individual fuerte en datos observacionales.

---

## 12. Hipótesis fisiológicas mínimas que sostienen el modelo

1. **La progresión clínicamente relevante en la miopía pediátrica típica es, sobre todo, axial.**
2. **El ojo integra señales visuales que modulan crecimiento**, y parte de esa integración puede resumirse como un drive latente.
3. **Existe una capa de adaptación rápida** distinta del crecimiento estructural lento.
4. **La edad modula el sistema**, reduciendo la capacidad/velocidad de elongación con la maduración.
5. **Los tratamientos actúan como moduladores del sistema**, no solo como correctores ópticos de la salida observada.
6. **La propensión individual es parcialmente estable** a lo largo de varios escenarios contrafactuales de corto-medio plazo.
7. **OD y OS comparten biología del niño**, aunque no necesariamente la misma condición inicial ni idéntica respuesta.

---

## 13. Qué partes del proyecto pueden arrancar sin datos, con datos sintéticos y con piloto real

### 13.1 Puede arrancar sin datos reales

- ontología clínica del problema
- formulación matemática del modelo
- contrato de datos
- repositorio y estructura de módulos
- motor determinista base
- visualizaciones del flujo de simulación
- documentación de decisiones
- tests unitarios
- especificación de protocolos de evaluación

### 13.2 Puede arrancar con datos sintéticos

- generador de cohortes sintéticas
- análisis de observabilidad / identifiabilidad
- recuperación de parámetros con visitas escasas
- benchmarking de forecast a 6/12/24 meses
- validación interna del motor contrafactual
- análisis de sensibilidad a adherencia, missingness y protocolos de medición

### 13.3 Requiere piloto clínico real

- calibración de priors a población objetivo
- evaluación externa del forecast individual
- comparación entre modalidades terapéuticas en contexto real
- cuantificación de sesgo por confusión de indicación
- ajuste de umbrales clínicamente interpretables
- test de usabilidad y utilidad en consulta

### 13.4 Qué NO debe afirmarse antes del piloto

- eficacia individual causal
- ranking definitivo entre tratamientos para todos los perfiles
- transportabilidad entre poblaciones no observadas
- validez clínica para decisiones fuera de scope

---

## 14. Arquitectura de investigación en fases

## 14.1 Paper 1 — Teórico / fundacional

**Título de trabajo:**  
*Deterministic state-space digital twin for pediatric axial myopia progression and treatment counterfactuals.*

**Objetivo:**  
Formalizar el problema, justificar la elección de estados, describir observaciones y controles, y fijar qué significa “contrafactual” dentro del marco del modelo.

**Entregables:**

- manuscrito conceptual
- ecuaciones del sistema
- definiciones de estado/observación/control
- discusión de alcance y exclusiones
- especificación reproducible del motor base

**Pregunta central:**  
¿Existe una formulación mecanística, parsimoniosa e interpretable que convierta visitas clínicas escasas en simulaciones individualizadas útiles?

## 14.2 Paper 2 — Simulación e identifiabilidad

**Título de trabajo:**  
*Identifiability and practical recovery of individual parameters in a deterministic digital twin of pediatric myopia.*

**Objetivo:**  
Comprobar cuándo el modelo es estructural y prácticamente identificable bajo distintos escenarios de visitas, ruido y disponibilidad de biometría.

**Experimentos mínimos:**

- 1 vs 2 vs 3 visitas
- con vs sin longitud axial
- con vs sin historial terapéutico
- adherencia conocida vs desconocida
- cambio de tratamiento en mitad de seguimiento

**Métricas:**

- recuperación de parámetros
- error de forecast
- estabilidad del ranking contrafactual
- sensibilidad a mala especificación

**Pregunta central:**  
¿Cuándo la personalización es genuina y cuándo el sistema solo está repitiendo el prior?

## 14.3 Paper 3 — Piloto clínico

**Título de trabajo:**  
*Pilot clinical validation of a deterministic digital twin for pediatric myopia management.*

**Diseño sugerido:**

- retrospectivo primero, prospectivo después
- niños 6–15 años con al menos 2–3 visitas
- AL + SE ciclopléjico + historial de tratamiento
- seguimiento mínimo operativo: 12 meses
- ideal: 18–24 meses

**Objetivos primarios:**

- MAE de forecast de AL a 6 y 12 meses
- calibración por estratos de edad y tratamiento
- capacidad de distinguir respuesta compatible vs no compatible con plan terapéutico

**Objetivos secundarios:**

- utilidad percibida por clínicos
- interpretabilidad para familias
- factibilidad de integración en flujo clínico

## 14.4 MVP software

**Producto:**  
Aplicación y SDK que permitan:

1. cargar historia longitudinal;
2. ajustar gemelo individual;
3. visualizar trayectoria observada;
4. comparar 2–4 escenarios contrafactuales;
5. exportar un informe legible.

**Módulos mínimos:**

- ingestión de datos
- ajuste individual
- motor de simulación
- comparador de escenarios
- visualización
- auditoría / versionado del modelo

---

## 15. Riesgos científicos que podrían invalidar el enfoque

### Riesgo 1 — El sistema real no cabe en una dimensionalidad baja

**Qué invalidaría el enfoque:**  
Que los residuales muestren estructura sistemática fuerte y no absorbible con 4 estados.

**Señal temprana:**  
Buenas curvas sintéticas pero fallo sistemático en pilotaje real por subgrupos.

**Mitigación:**  
Versión v1 con expansión controlada de estados o covariables instrumentales.

### Riesgo 2 — Los parámetros individuales no son identificables con datos clínicos escasos

**Qué invalidaría el enfoque:**  
Que distintos conjuntos de parámetros produzcan trayectorias prácticamente indistinguibles y contrafactuales incompatibles entre sí.

**Señal temprana:**  
Alta varianza de parámetros ajustados, ranking contrafactual inestable.

**Mitigación:**  
Reducir ambición del output, reforzar priors, exigir AL y más visitas para ciertos usos.

### Riesgo 3 — Confusión de indicación destruye la interpretación contrafactual

**Qué invalidaría el enfoque:**  
Que el histórico terapéutico no permita separar gravedad basal de efecto del tratamiento.

**Señal temprana:**  
Efectos estimados absurdos o dependientes del centro/clinico.

**Mitigación:**  
Separar claramente forecast vs causalidad; introducir diseño prospectivo.

### Riesgo 4 — El mapeo AL ↔ refracción es demasiado inestable para usos clínicos mixtos

**Qué invalidaría el enfoque:**  
Que el componente no axial domine demasiados casos, especialmente con orto-k y protocolos no homogéneos.

**Señal temprana:**  
Buen ajuste de AL con mal ajuste refractivo persistente.

**Mitigación:**  
Mantener AL como endpoint primario y exigir metadatos de protocolo.

### Riesgo 5 — La respuesta terapéutica real es no estacionaria o multimodal

**Qué invalidaría el enfoque:**  
Que la eficacia cambie con tiempo, edad, adherencia o secuencia terapéutica de forma no representable por coeficientes simples.

**Señal temprana:**  
Buen rendimiento a 6 meses, degradación fuerte a 24 meses.

**Mitigación:**  
Modelar respuesta dependiente de fase y suspensión/rebote como módulo separado.

### Riesgo 6 — Falta de transportabilidad

**Qué invalidaría el enfoque:**  
Que el modelo calibrado en una población no funcione fuera de ella.

**Señal temprana:**  
Deriva de calibración por etnia, protocolo, centro o dispositivo.

**Mitigación:**  
Versionar por dominio y no prometer universalidad en v0.

---

## 16. Estructura inicial del repositorio y archivos canónicos

```text
myopia-digital-twin-v0/
├── README.md
├── pyproject.toml
├── .gitignore
├── spec/
│   └── MASTER_SPEC_v0.md
├── docs/
│   ├── adr/
│   │   ├── ADR-0001-primary-endpoint-axial-length.md
│   │   ├── ADR-0002-deterministic-state-space-core.md
│   │   └── ADR-0003-eye-as-unit-monthly-grid.md
│   ├── research/
│   │   ├── PAPER_1_THEORY.md
│   │   ├── PAPER_2_IDENTIFIABILITY.md
│   │   └── PAPER_3_PILOT.md
│   └── backlog/
│       └── BACKLOG_30_DIAS.md
├── data/
│   ├── README.md
│   ├── synthetic/
│   │   └── README.md
│   └── schemas/
│       └── patient_longitudinal.schema.json
├── src/
│   └── myopia_twin/
│       ├── __init__.py
│       ├── config.py
│       ├── domain/
│       │   └── types.py
│       ├── model/
│       │   ├── state.py
│       │   ├── dynamics.py
│       │   └── observation.py
│       ├── treatment/
│       │   └── ontology.py
│       ├── inference/
│       │   └── fit_individual.py
│       ├── simulation/
│       │   └── simulate.py
│       └── evaluation/
│           └── metrics.py
└── tests/
    ├── test_observation.py
    └── test_simulation.py
```

### Archivos canónicos

- `spec/MASTER_SPEC_v0.md`  
  Fuente maestra de verdad de producto, ciencia y alcance.

- `docs/adr/*.md`  
  Registro de decisiones congeladas. Toda decisión importante nueva debe entrar aquí.

- `data/schemas/patient_longitudinal.schema.json`  
  Contrato de datos mínimo del proyecto.

- `src/myopia_twin/model/*.py`  
  Núcleo matemático explícito.

- `src/myopia_twin/inference/fit_individual.py`  
  Ajuste del gemelo a historia clínica individual.

- `src/myopia_twin/simulation/simulate.py`  
  Propagación y escenarios contrafactuales.

- `docs/research/*.md`  
  Roadmap de publicaciones.

---

## 17. Backlog priorizado para 30 días

## Semana 1 — Congelar lenguaje, contratos y motor mínimo

### P0

1. **Cerrar ontología clínica y de tratamiento**
   - DoD: catálogo `treatment_class`, convenciones de unidades y definiciones de visita.

2. **Congelar esquema de datos longitudinal**
   - DoD: `patient_longitudinal.schema.json` validado con 3 ejemplos.

3. **Escribir ADRs fundacionales**
   - DoD: endpoint axial, motor determinista, unidad ojo+parámetros compartidos.

4. **Implementar estado y observación**
   - DoD: clases `EyeState`, `ModelParams`, `observe()` con tests.

## Semana 2 — Simulación y datos sintéticos

### P0

5. **Implementar `step()` y `simulate_path()`**
   - DoD: simulación determinista reproducible con 1 mes de paso.

6. **Construir generador de pacientes sintéticos**
   - DoD: 1000 trayectorias reproducibles con seeds y perfiles de tratamiento.

7. **Definir métricas de evaluación**
   - DoD: MAE AL, MAE SE, error de ranking contrafactual, calibration bins.

### P1

8. **Crear notebooks / scripts de sanity check**
   - DoD: figuras de trayectorias plausibles por edad y tratamiento.

## Semana 3 — Ajuste individual e identifiabilidad

### P0

9. **Implementar ajuste MAP / least-squares regularizado**
   - DoD: recuperar parámetros sintéticos con error razonable en escenarios simples.

10. **Correr matriz de identifiabilidad**
   - DoD: tabla con 1/2/3 visitas, con/sin AL, con/sin historial terapéutico.

11. **Definir criterio de “simulación apta”**
   - DoD: reglas internas para marcar escenarios de baja fiabilidad.

### P1

12. **Implementar modo degradado refraction-only**
   - DoD: no rompe API y etiqueta adecuadamente baja confianza.

## Semana 4 — Contrafactuales, UX mínima y preparación científica

### P0

13. **Implementar comparador de escenarios**
   - DoD: `baseline`, `no_treatment`, `current_treatment`, `alternative_treatment`.

14. **Construir reporte clínico mínimo**
   - DoD: gráfico AL/SE observado vs predicho + resumen textual.

15. **Escribir outline de Paper 1 y Paper 2**
   - DoD: abstract, figura central y métodos.

16. **Diseñar protocolo de piloto**
   - DoD: criterios de inclusión, variables requeridas, endpoints y cronograma.

### P1

17. **Demo interna simple**
   - DoD: script o app mínima que cargue JSON y genere comparación contrafactual.

### Entregable al día 30

- repositorio funcional
- esquema de datos congelado
- motor determinista base
- simulador sintético
- ajuste individual inicial
- comparador contrafactual v0
- documentos Paper 1 / Paper 2 / piloto
- backlog para siguiente sprint

---

## 18. Criterio de éxito de v0

Consideraremos v0 exitoso si, al final del primer ciclo, el proyecto ya puede demostrar:

1. una **representación matemática estable** del problema;
2. un **contrato de datos claro**;
3. un **motor determinista ejecutable**;
4. un **flujo completo** de historia clínica → ajuste → simulación → comparación contrafactual;
5. una **base rigurosa** para paper teórico, paper de identifiabilidad y diseño de piloto.

---

## 19. Referencias base que motivan v0

No son una bibliografía exhaustiva; son las fuentes marco que justifican el arranque del proyecto.

1. International Myopia Institute — Clinical Myopia Management Guidelines.
2. International Myopia Institute — Experimental Models of Emmetropization and Myopia.
3. International Myopia Institute — Risk Factors for Myopia.
4. International Myopia Institute — 2023 Digest.
5. International Myopia Institute — Instrumentation for Myopia Management.
6. Cochrane — Interventions to slow the progression of short-sightedness in children.
7. Haarman et al. — The Complications of Myopia: A Review and Meta-Analysis.
