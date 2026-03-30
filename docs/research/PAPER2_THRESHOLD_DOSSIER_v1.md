# PAPER2 Threshold Dossier v1

## Scope

Este dossier fija la gobernanza científica de thresholds para el harness de aceptación de Paper 2 sin introducir números no soportados.

Artefactos vinculados:

- `config/paper2_acceptance_v1.json`
- `docs/research/PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv`
- `docs/implementation/PAPER2_THRESHOLD_GOVERNANCE_v1.md`
- `docs/implementation/PAPER2_ACCEPTANCE_v1.md`
- `docs/research/PAPER_2_IDENTIFIABILITY.md`

## Governing Rule

Mientras no exista soporte suficiente, todos los thresholds cuantitativos permanecen `null` y el harness debe seguir devolviendo `blocked` bajo la política:

- `missing_threshold_is_blocking`

Esto es una decisión de gobernanza científica, no una carencia accidental del runtime.

## Why This Is Blocked

El repositorio ya tiene:

- métricas bien definidas;
- un harness reproducible;
- snapshots de regresión;
- criterios estructurales de bloqueo por ausencia de threshold.

Lo que no tiene todavía es cierre científico suficiente para convertir esas métricas en gates numéricos aceptados para claims de Paper 2.

## Metric Dossiers

### `parameter_recovery_error`

`established_evidence`

- La recuperación paramétrica es relevante para claims de identificabilidad práctica.
- El error agregado ya está operacionalizado por el harness.

`working_hypothesis`

- Debe existir un máximo admisible, pero su magnitud no puede fijarse de forma defendible antes de contrastar el operating point con datos del piloto real y con la calidad de observación del sitio.

`design_choice`

- El harness usa comparador `max`.
- El threshold sigue `null`.
- La ausencia de threshold bloquea aceptación científica.

`speculation`

- Cualquier cota numérica universal definida ahora sería especulación no soportada.

`why_blocked`

- No existe todavía evidencia del piloto que cierre qué error agregado seguiría siendo compatible con un claim de identificabilidad útil bajo datos clínicos reales.

`what_pilot_data_would_unlock`

- Cohorte piloto con visitas protocolizadas y AL/SE ciclopléjico por ojo.
- Provenance observacional cerrada por dispositivo, software, operador y washout de orto-k.
- Seguimiento suficiente para confrontar estabilidad de ajuste y error de forecast contra trayectorias reales del sitio.
- Revisión científica de si el error observado sigue siendo compatible con inferencia útil por régimen.

### `AL_forecast_MAE_mm`

`established_evidence`

- AL es el endpoint estructural primario del proyecto.
- El harness ya calcula `AL forecast MAE`.

`working_hypothesis`

- Debe fijarse un máximo admisible, pero solo después de ver error out-of-sample en seguimiento real con protocolo consistente.

`design_choice`

- El harness usa comparador `max`.
- El threshold sigue `null`.

`speculation`

- Cualquier corte en milímetros fijado ahora sería un número inventado.

`why_blocked`

- Falta calibración externa con trayectorias reales del piloto para decidir qué error sigue siendo científicamente aceptable para forecast estructural.

`what_pilot_data_would_unlock`

- AL longitudinal real con visitas de seguimiento protocolizadas.
- Harmonización de dispositivo suficientemente cerrada.
- Cohortes por régimen y clase terapéutica con retención usable para validación out-of-sample.

### `SE_forecast_MAE_D`

`established_evidence`

- SE es salida clínica secundaria obligatoria.
- SE puede contaminarse por cicloplejía incompleta y por canal óptico directo en orto-k.

`working_hypothesis`

- El threshold de SE probablemente necesitará lectura condicionada por calidad de protocolo y presencia de orto-k; no está cerrado todavía si debe ser global o estratificado.

`design_choice`

- El harness usa comparador `max`.
- El threshold sigue `null`.

`speculation`

- Un único corte global en dioptrías antes del piloto sería especulación.

`why_blocked`

- Falta evidencia real del piloto para decidir cuánto error refractivo sigue siendo aceptable sin confundir fallo estructural con artefacto observacional.

`what_pilot_data_would_unlock`

- SE ciclopléjico protocolizado con metadatos explícitos de cicloplejía.
- Registro explícito de washout y contaminación óptica de orto-k.
- AL co-medido en las mismas visitas para separar error refractivo de deriva estructural.

### `ranking_stability`

`established_evidence`

- El ranking contrafactual es una salida central de Paper 2.
- El ranking es model-conditioned y estructural, no un claim clínico definitivo.

`working_hypothesis`

- Debe existir un mínimo admisible de estabilidad para que la comparación de escenarios sea defendible, pero ese mínimo no puede congelarse sin observar comportamiento del ranking frente a datos reales y protocolos reales.

`design_choice`

- El harness usa comparador `min`.
- El threshold sigue `null`.

`speculation`

- Fijar ahora una estabilidad mínima universal sería especulación.

`why_blocked`

- Falta contraste con casos reales del piloto donde el ranking se evalúe bajo cambios terapéuticos y seguimiento real, no solo datos sintéticos.

`what_pilot_data_would_unlock`

- Casos piloto con historia terapéutica documentada, incluyendo estabilidad y switches.
- Seguimiento suficiente para evaluar consistencia estructural de escenarios frente a evolución observada.
- Revisión científica de qué nivel de inestabilidad vuelve no publicable la comparación contrafactual.

### `low_confidence_rate`

`established_evidence`

- Las low-confidence flags forman parte del resultado, no metadato opcional.
- La tasa de low confidence depende de observabilidad, régimen y calidad de protocolo.

`working_hypothesis`

- Debe existir una tasa máxima admisible para un paquete experimental publicable, pero su valor probablemente deba leerse por mezcla de regímenes y por calidad de captura clínica.

`design_choice`

- El harness usa comparador `max`.
- El threshold sigue `null`.

`speculation`

- Un máximo global antes del piloto sería especulación.

`why_blocked`

- Falta distribución real de flags bajo la mezcla de regímenes y protocolos que tendrá el piloto.

`what_pilot_data_would_unlock`

- Serie piloto con clasificación por régimen A/B/C/D y provenance observacional explícita.
- Conteo real de warnings y low-confidence en datos del sitio.
- Revisión científica de qué tasa sigue siendo compatible con un paquete publicable sin sobreclaim.

## Open Governance Question

Sigue abierto si los thresholds deberán ser:

- globales;
- estratificados por régimen;
- o parcialmente condicionados por protocolo observacional.

Eso debe cerrarse con datos del piloto real, no por intuición.

## Non-goal

Este dossier no autoriza:

- inventar thresholds provisionales;
- reinterpretar snapshots como aceptación científica;
- tratar el bloqueo actual como fallo del modelo.
