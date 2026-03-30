
# Paper 2 Source Pack

## Why provenance and exposure history matter

### key claims

* established evidence: Los efectos tras cese difieren por modalidad, duración, edad y concentración; por eso la historia de exposición modifica la interpretación de trayectorias observadas. ([PubMed][6])
* established evidence: En orthokeratology, la interpretación de mediciones requiere provenance temporal porque existen efectos corneales/refractivos residuales y cambios axiales transitorios durante y tras el uso. ([PubMed][14])
* established evidence: En soft multifocal lenses, los estudios de cese más recientes muestran retorno a tasas de crecimiento más rápidas pero compatibles con la edad esperada y retención de las ganancias acumuladas, lo que indica que “stop” no puede modelarse igual para todas las terapias. ([PubMed][13])
* design choice: P2 debe representar episodes con, como mínimo, modalidad, concentración/diseño, fecha de inicio, fecha de cese, switch, washout status, family/device y cycloplegia status.
* working hypothesis: Un modelo explícito de provenance mejorará la interpretabilidad del replay observacional, pero este paper no debe reclamar superioridad demostrada frente a modelos sin provenance.

### support level

* established evidence: strong
* design choice: strong
* working hypothesis: moderate

### best sources

* Meta-analysis de rebote post-atropina 2024 (PMID 38318144). ([PubMed][6])
* LAMP phase 3 (PMID 34627809). ([PubMed][42])
* MiSight cessation 2025, BLINK2 2025 y Weng 2022. ([PubMed][13])
* Wu 2009, Lau 2019, Wan 2019, Batres 2024. ([PubMed][14])

### allowed wording

* “Treatment provenance matters for interpreting longitudinal trajectories.”
* “Exposure history is encoded because stop, switch y washout no son ignorable.”
* “Replay is conditioned on recorded exposure history.”

### forbidden wording

* “Un simple treated/untreated label es suficiente.”
* “Todas las mediciones post-treatment son directamente comparables a las untreated.”
* “Switching o cese pueden ignorarse sin sesgo.”

### notes for editor

* Justificar provenance no como embellishment computacional, sino como requisito empírico derivado de discontinuation/rebound/washout literature.
* Si hay presión editorial por simplificar, preservar al menos `treatment class`, `start/stop`, `device`, `cycloplegia`, `washout`, `adherence if known`.

## Rebound and discontinuation evidence

### key claims

* established evidence: Atropine presenta rebound claro tras suspensión; en el meta-análisis 2024 el rebote fue mayor a 6 meses que a 12 meses, tanto en SER como en AL, y fue más pronunciado con menor edad, menor duración de tratamiento y mayor baseline SE. ([PubMed][6])
* established evidence: En LAMP, los subgrupos washout progresaron más rápido que los de tratamiento continuo en todas las concentraciones; 0.05% siguió siendo la concentración óptima a 3 años y las diferencias de rebound entre concentraciones fueron clínicamente pequeñas. ([PubMed][42])
* established evidence: En soft multifocal contact lenses, MiSight y BLINK2 no encontraron pérdida del beneficio acumulado tras el cese; el crecimiento volvió a tasas más rápidas pero esperadas para la edad. ([PubMed][13])
* established evidence: Para spectacles y soft contact lenses, Bullimore 2025 no encontró evidencia de rebound en términos agregados, mientras Chiu et al. 2023 describieron rebound óptico menos pronunciado y variable; el desacuerdo debe declararse. ([PubMed][43])
* established evidence: En orthokeratology existe señal de rebound o rebound-like behavior en varias revisiones y estudios de washout, pero la literatura no es completamente uniforme; por eso el manuscrito debe hablar de evidencia heterogénea y modality-specific. ([PubMed][43])
* working hypothesis: RLRL puede mostrar rebound clínicamente relevante tras cese, pero la base sigue limitada y está empañada por concerns de seguridad y generalización. ([PMC][12])

### support level

* established evidence: strong for atropine
* established evidence: mixed for orthokeratology and optical cessation overall
* working hypothesis: moderate for RLRL

### best sources

* Lee et al. 2024 atropine cessation meta-analysis. ([PubMed][6])
* LAMP phase 3. ([PubMed][42])
* MiSight cessation 2025 y BLINK2 2025. ([PubMed][13])
* Bullimore 2025 y Chiu et al. 2023. ([PubMed][43])

### allowed wording

* “Rebound is modality-specific and time-dependent.”
* “Atropine cessation shows the clearest rebound signal.”
* “Optical cessation effects are weaker, absent in some direct studies, or heterogeneous depending on modality and follow-up.”

### forbidden wording

* “All treatments rebound strongly after cessation.”
* “No optical treatment can ever show rebound.”
* “RLRL rebound is already fully characterized.”

### notes for editor

* En tablas, separar `direct cessation studies` de `review-level synthesis`.
* No usar una escala única de rebound sin aclarar modalidad, tiempo post-cese y endpoint.

## Washout and residual treatment effects

### key claims

* established evidence: Tras orthokeratology prolongada, puede persistir flattening corneal residual aproximadamente a las dos semanas o más después de la suspensión; Wu et al. lo observaron en niños tras una media de 50 meses de uso. ([PubMed][14])
* established evidence: Tras 1 mes de orthokeratology seguido de 3 semanas de washout, Wan et al. todavía encontraron diferencias significativas en myopia, K y apical power frente a baseline. ([PubMed][44])
* established evidence: Tras 1 año de orthokeratology, Batres et al. no encontraron diferencias significativas entre baseline y un mes post-cese para SE en su cohorte, lo que apoya que el washout es study-specific y no universal. ([PubMed][45])
* established evidence: Lau et al. observaron acortamiento axial inicial transitorio durante orthokeratology y rebound significativo de AL durante la cesación; parte importante del acortamiento inicial se explicó por cambios corneales y coroideos. ([PubMed][29])
* design choice: P2 debe modelar washout como metadata observada o regla study-specific, no como constante universal aplicada retrospectivamente a todos los sujetos.
* speculation: insufficient support.

### support level

* established evidence: moderate
* design choice: strong
* speculation: insufficient support

### best sources

* Wu et al. 2009. ([PubMed][14])
* Wan et al. 2019. ([PubMed][44])
* Lau et al. 2019. ([PubMed][29])
* Batres et al. 2024. ([PubMed][45])

### allowed wording

* “Washout is treatment- and study-specific.”
* “Residual refractive and corneal effects after orthokeratology must be acknowledged.”
* “Post-ortho-k measurements are provenance-sensitive.”

### forbidden wording

* “A 2-week washout is always complete.”
* “A 1-month washout universally normalizes all orthokeratology effects.”
* “Washout can be ignored once the lens is stopped.”

### notes for editor

* Recomendar sensitivity analyses con exclusión o flag de visitas cercanas al cese de orthokeratology.
* Si se reporta washout, indicar si es refractive washout, corneal washout o structural washout; no son equivalentes.

## Measurement comparability and device stratification

### key claims

* established evidence: Los optical biometers muestran agreement generalmente bueno, pero Mattern et al. concluyeron que para monitorizar progresión en niños conviene dejar al menos 6 meses entre mediciones de AL para detectar desviaciones fiables del crecimiento normal. ([PubMed][15])
* established evidence: Chow et al. encontraron repeatability en niños de 0.005 a 0.021 mm entre dispositivos, ICC 0.999 y algunos 95% LoA ≥ 0.1 mm, por lo que las mediciones de AL entre instrumentos son comparables pero con cautela. ([PubMed][46])
* established evidence: McConnell et al. mostraron acuerdo aceptable para AL entre Myopia Master e IOLMaster 700, pero no para SER entre Myopia Master y NVisionK-5001. ([PubMed][47])
* established evidence: La cicloplejía afecta materialmente a SER y mejora su repeatability; en cambio, AL cambia poco y sin diferencias clínicamente significativas. ([PubMed][26])
* design choice: P2 debe estratificar o armonizar por device family y por cycloplegia status; idealmente, el seguimiento within-subject debe mantener el mismo dispositivo.

### support level

* established evidence: strong
* design choice: strong

### best sources

* Mattern et al. 2023. ([PubMed][15])
* Chow et al. 2024. ([PubMed][46])
* McConnell et al. 2025. ([PubMed][47])
* Peñaranda et al. 2024. ([PubMed][26])

### allowed wording

* “Measurement comparability is high but not identical across devices.”
* “Cycloplegia status and device family are part of measurement provenance.”
* “Cross-device switching was handled explicitly or stratified.”

### forbidden wording

* “All biometers are interchangeable without adjustment.”
* “Cycloplegia status can be ignored for SER.”
* “Device switching has negligible impact at myopia-control scale.”

### notes for editor

* Añadir tabla suplementaria con dispositivo, software/version si disponible y protocolo de cicloplejía.
* Si hubo switching de dispositivo, declararlo como source of measurement heterogeneity.

## Why observational replay is not causal inference

### key claims

* established evidence: Ramspek et al. recordaron que etiological/causal research y prediction research tienen objetivos distintos y suelen conflarse al reportarse e interpretarse. ([PubMed][16])
* established evidence: Dahabreh et al. propusieron que el lenguaje causal en estudios observacionales exige, como mínimo, pregunta causal explícita, estimand, diseño, supuestos, puente entre datos observados y quantity causal, y evaluación de la tenabilidad de esos supuestos. ([PubMed][48])
* design choice: En P2, replay debe describirse como reconstrucción descriptiva o forecast model-conditioned bajo exposiciones registradas, no como estimación de treatment effect.
* speculation: insufficient support.

### support level

* established evidence: strong
* design choice: strong
* speculation: insufficient support

### best sources

* Ramspek et al. 2021. ([PubMed][16])
* Dahabreh et al. 2024. ([PubMed][48])
* Mutti 2021, distinción predictor versus risk factor, como apoyo conceptual adicional. ([PubMed][38])

### allowed wording

* “observational replay”
* “descriptive or model-conditioned reconstruction”
* “forecast under recorded exposures”
* “no causal claim”

### forbidden wording

* “causal effect”
* “counterfactual efficacy”
* “treatment superiority”
* “comparative-effectiveness result”

### notes for editor

* Revisar título, abstract, highlights, captions y discussion para mantener la misma disciplina de lenguaje.
* No convertir ranking de trayectorias observadas o replay accuracy en causal inference.

## How TRIPOD+AI and PROBAST+AI can be used partially

### key claims

* established evidence: TRIPOD+AI es guía de transparent reporting para estudios que desarrollan o evalúan prediction models; busca reporting completo, exacto y transparente. ([PubMed][7])
* established evidence: PROBAST+AI es una herramienta de quality/risk of bias/applicability assessment para prediction models, organizada en dominios de participants and data sources, predictors, outcome y analysis. ([PubMed][49])
* design choice: En P2, TRIPOD+AI y PROBAST+AI pueden usarse parcialmente para estructurar reporting de cohort definition, predictors/observables, outcomes, missingness, analysis y applicability, pero no como badge global de cumplimiento.
* speculation: insufficient support.

### support level

* established evidence: strong
* design choice: strong
* speculation: insufficient support

### best sources

* TRIPOD+AI statement 2024. ([PubMed][7])
* PROBAST+AI 2025. ([PubMed][49])
* PROBAST 2019. ([PubMed][50])

### allowed wording

* “used as a partial reporting lens”
* “used to structure transparency and applicability reporting”
* “not a full compliance badge”

### forbidden wording

* “fully TRIPOD+AI compliant”
* “PROBAST+AI certified”
* “TRIPOD+AI proves study quality”
* “PROBAST+AI substitutes causal-inference guidance”

### notes for editor

* Paper 2 encaja mejor que Paper 1 con estas guías, pero aun así de forma parcial.
* Si el manuscrito no hace model development/evaluation clásica, dejarlo explícito en Methods o Limitations.

## Frozen cohorts, applicability and reporting implications

### key claims

* design choice: P2 debe reportar cohort freeze date, ventanas de inclusión/exclusión, centros, device strata, protocolo de cicloplejía, historia de exposición y reglas de switching/washout.
* established evidence: La aplicabilidad de herramientas predictivas varía por población y contexto; BHVI requirió cautela en Hong Kong y PreMO mostró especificidad distinta entre UK y Hong Kong. ([PubMed][39])
* working hypothesis: Una descripción más rica de provenance y freezing puede reducir misclassification y mejorar interpretabilidad, pero este paper no debe reclamar transportability demostrada.
* design choice: Missingness, cross-device measurement y treatment episodes deben quedar visibles en flow diagram y tablas de baseline/analysis set.

### support level

* established evidence: moderate
* working hypothesis: moderate
* design choice: strong

### best sources

* TRIPOD+AI. ([PubMed][7])
* PROBAST+AI. ([PubMed][49])
* BHVI validation in Hong Kong. ([PubMed][39])
* PreMO cross-population validation. ([PubMed][40])

### allowed wording

* “frozen observational cohort”
* “applicability limited to the observed data-generating setting”
* “transportability not established”
* “exposure-history completeness varied across participants”

### forbidden wording

* “generalizable to all pediatric myopia patients”
* “externally validated across populations”
* “applicable irrespective of device or treatment history”

### notes for editor

* Si el journal pide generalizability, responder en términos de applicability/transportability, no de causal transportability.
* Considerar una subsection breve de `data provenance and applicability limits`.

## Figure and table implications for Paper 2

### key claims

* design choice: Una figura longitudinal debe codificar tratamiento, switches, stop dates, washout windows, device family y cycloplegia status por episodio.
* design choice: Una tabla de resultados debe separar métricas de replay descriptivo/model-conditioned de la literatura externa de eficacia terapéutica.
* design choice: Una nota metodológica visible debe afirmar que el estudio es observacional, research-only, model-conditioned y no comparative-effectiveness.
* speculation: insufficient support.

### support level

* design choice: strong
* speculation: insufficient support

### best sources

* Ramspek 2021 y Dahabreh 2024 para lenguaje no causal. ([PubMed][16])
* Rebound, washout y provenance sources. ([PubMed][6])
* Measurement/device sources. ([PubMed][15])

### allowed wording

* “episode timeline”
* “observed exposure history”
* “model-conditioned replay”
* “descriptive longitudinal reconstruction”

### forbidden wording

* “optimal treatment policy”
* “treatment-effect map”
* “causal response simulation”
* “comparative-effectiveness figure”

### notes for editor

* Mantener las figuras alineadas con el estatus del paper: observacional, research-only, no causal.
* No usar flechas, colores o iconografía que sugieran beneficio contrafactual validado individualmente.

