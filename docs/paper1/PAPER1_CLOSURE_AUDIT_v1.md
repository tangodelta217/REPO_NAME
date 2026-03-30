# Paper 1 Closure Audit v1

## Scope

Esta auditoría evalúa si Paper 1 está listo para freeze interno de manuscrito.

Se limita a:

- canon científico del repo;
- trazabilidad documental mínima;
- boundary de claims;
- freeze-readiness de un paper fundacional.

No cambia:

- `model/`
- `inference/`
- `population/`
- matemática
- priors
- thresholds
- semántica clínica

## Executive Summary

Paper 1 no debe leerse como paper de validación clínica prospectiva.

Hoy, Paper 1 es una mezcla de:

- paper fundacional / teórico;
- paper de especificación matemática del modelo;
- paper de arquitectura científica del gemelo digital.

El canon científico necesario para ese paper existe y está razonablemente cerrado en `spec/`, ADRs, capa poblacional congelada, provenance de priors, protocolo de medición y tests v1.

Lo que no está cerrado al mismo nivel es el artefacto específico de manuscrito de Paper 1:

- `docs/research/PAPER_1_THEORY.md` sigue siendo un outline corto;
- mantiene preguntas “bloqueantes” que el canon ya resolvió;
- no funciona todavía como backbone freezeable de manuscrito.

## Qué Es Paper 1 Hoy

Paper 1 hoy es, en términos del repo, un paper fundacional de teoría y especificación científica del modelo.

Su función no es demostrar:

- validación clínica;
- performance prospectiva;
- utilidad clínica operativa;
- comparación terapéutica definitiva.

Su función sí es fijar:

- el problema clínico exacto y su alcance;
- por qué AL es el endpoint estructural primario;
- por qué el motor es determinista;
- por qué el núcleo canónico es `x_t = [L_t, C_t, N_t]^T`;
- por qué `mu_t` se trata como drive lento y no como estado libre;
- cómo se definen observaciones, controles y parámetros;
- qué significa “contrafactual” dentro del modelo;
- qué está explícitamente fuera del alcance.

## Claims Centrales Que Sí Encajan En Paper 1

1. AL es el endpoint estructural primario; SE es salida clínica secundaria necesaria.
2. El núcleo base es un modelo determinista discreto mensual de espacio de estados.
3. La formulación canónica para claims científicos es el sistema de 3 estados `L, C, N`, no el bootstrap legacy de 4 estados.
4. `mu_t` es un drive estructural lento paramétrico, no un estado libre del canon v1.
5. La inferencia debe estratificarse por regímenes A/B/C/D para no sobre-interpretar datos escasos.
6. La capa poblacional v1 es un operating point congelado y versionado, no una norma clínica externa.
7. `beta_C` es una firma estructural relativa y adimensional; no es eficacia clínica absoluta.
8. `beta_N` preserva un canal óptico/corneal directo para orto-k y evita confundir cambio refractivo con enlentecimiento estructural.
9. Los contrafactuales son model-conditioned y no equivalen a inferencia causal fuerte ni a recomendación terapéutica.
10. La utilidad bajo datos longitudinales escasos sigue siendo una hipótesis de trabajo apoyada por formalización, reducción algebraica y evidencia sintética interna, no por validación clínica cerrada.

## Artefactos Del Repo Que Sostienen Paper 1

### Canon fuerte

- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `spec/POPULATION_LAYER_v1.md`
- `docs/adr/ADR-0001-primary-endpoint-axial-length.md`
- `docs/adr/ADR-0002-deterministic-state-space-core.md`
- `docs/adr/ADR-0003-eye-as-unit-monthly-grid.md`
- `docs/adr/ADR-0004-minimal-publicable-dynamics.md`
- `docs/adr/ADR-0005-inference-tiering-by-data-regime.md`
- `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md`
- `docs/adr/ADR-0007-time-base-and-units-closure.md`

### Runtime y artefactos científicos mínimos

- `src/myopia_twin/model/minimal.py`
- `src/myopia_twin/population/frozen.py`
- `data/priors/frozen_population_v1.json`
- `data/priors/frozen_population_v1.provenance.json`
- `docs/research/FROZEN_PRIOR_PROVENANCE_v1.md`
- `docs/research/PRIOR_PROVENANCE_SCHEMA_v1.md`

### Soporte observacional y acquisition semantics

- `docs/clinical/CLINICAL_PROTOCOL_v1.md`
- `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
- `docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`

### Consistencia / reproducibilidad interna

- `tests/test_minimal_model.py`
- `tests/test_observability_analysis.py`
- `tests/test_population_layer.py`
- `tests/test_constrained_fit.py`
- `docs/implementation/FITTER_NOTES.md`
- `docs/implementation/REPORT_CONTRACT_v1.md`
- `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md`

## Lectura Externa De Claims Fisiológicos Y Clínicos

### Evidence Established

- IMI sostiene que los outcomes primarios de ensayos de control de miopía deben incluir error refractivo y/o axial length, y que AL requiere protocolización estricta de medición.
- IMI separa corrección óptica de control de miopía y refuerza que control de miopía apunta a enlentecer progresión y elongación axial.

### Working Hypothesis

- una formulación mecanística de baja dimensión puede ser publicable y útil como base de simulación individual bajo datos escasos.

### Design Decision

- el repo promueve AL por encima de SE como endpoint estructural principal;
- el repo mantiene un canal óptico/corneal directo para orto-k;
- el repo congela una capa poblacional operativa en vez de presentar una norma clínica universal.

### Speculation

- cualquier claim de validación clínica, efectividad terapéutica prospectiva o deployment clínico.

Fuentes externas primarias usadas como lente:

1. IMI Clinical Myopia Control Trials and Instrumentation Report. IOVS 2019;60:M132-M160. PMID: 30817830. https://pubmed.ncbi.nlm.nih.gov/30817830/
2. IMI terminology editorial on correction/control/management. https://myopiainstitute.org/imi-release-special-editorial-on-myopia-correction-control-and-management-terminology/
3. TRIPOD+AI statement. BMJ 2024;385:e078378. PMID: 38626949. https://www.bmj.com/content/385/bmj-2023-078378
4. PROBAST+AI. BMJ 2025;388:e082505. https://www.bmj.com/content/388/bmj-2024-082505

## Frameworks Externos: Qué Aplica Y Qué No Aplica

### IMI y literatura primaria

Sí aplican para juzgar:

- primacía de AL;
- rol secundario de SE;
- necesidad de protocolización de medición;
- cautela al no equiparar cambio refractivo con cambio estructural.

No deben forzarse para:

- validar el modelo del repo como ya clínicamente demostrado;
- convertir el operating point v1 en norma clínica externa.

### TRIPOD / TRIPOD+AI

Aplican parcialmente si Paper 1 se presenta como un paper de prediction model en sentido amplio, sobre todo para exigir:

- intended use e intended non-use explícitos;
- outcome y observaciones bien definidos;
- especificación transparente del modelo;
- limitaciones y reproducibilidad;
- control de overclaim.

No aplican plenamente a:

- flujo de participantes;
- missing data clínico;
- sample size empírico;
- métricas de performance;
- calibración;
- validación interna/externa;
- impacto clínico.

Motivo:

- Paper 1 no es un estudio empírico de desarrollo/validación sobre cohortes reales;
- además, el modelo es mecanístico y determinista, no un modelo AI/ML, por lo que los ítems AI-specific son mayormente no aplicables.

### PROBAST / PROBAST+AI

Aplican sólo como lente limitada de:

- boundary de aplicabilidad;
- riesgo de sobreclaim;
- distinción entre calidad del proceso de modelado y evaluación empírica de performance.

No aplican como evaluación formal completa de riesgo de sesgo de un estudio predictivo, porque Paper 1 no es hoy un estudio de desarrollo/evaluación con participantes, outcome adjudicado y performance estimada.

## Blockers Reales De Freeze

### Blocker 1

`docs/research/PAPER_1_THEORY.md` no es un artefacto de manuscrito freezeable.

Problema exacto:

- es un outline mínimo;
- no integra el canon v1 ya aceptado;
- no contiene boundary de claims;
- no contiene mapping claim -> artifact;
- no contiene limitaciones ni sección de applicability cerradas.

### Blocker 2

`docs/research/PAPER_1_THEORY.md` sigue arrastrando preguntas “bloqueantes” que el repo ya resolvió.

Problema exacto:

- “Final dimensionality of the latent state” quedó resuelto por `ADR-0004` y por `spec/MATH_MODEL_v1.md`;
- la permanencia de esa pregunta en el documento nominal de Paper 1 introduce ambigüedad editorial innecesaria sobre si el canon científico está realmente cerrado.

## Non-Blockers

1. No existe un paquete tipo release para Paper 1 equivalente al de Paper 2.
   Motivo: Paper 1 es fundacional; necesita freeze documental fuerte, no necesariamente un governance release package propio.
2. El acquisition protocol es clínico/pilot-oriented y no Paper-1-specific.
   Motivo: basta como soporte de semántica observacional; Paper 1 no es un trial report.
3. La provenance line-by-line de priors es mayoritariamente interna y de tipo `design_choice`.
   Motivo: eso es compatible con un paper fundacional si el texto evita presentarla como evidencia clínica externa.
4. No hay validación clínica prospectiva en el repo para Paper 1.
   Motivo: no es blocker si el manuscrito no cruza esa frontera.
5. TRIPOD / PROBAST no aplican plenamente.
   Motivo: eso no bloquea; sólo obliga a explicitar que Paper 1 no es un estudio empírico de validación.

## Veredicto Final

`cerrar con cambios`

Justificación:

- el canon científico, matemático y documental necesario para un paper fundacional sí existe;
- los claims centrales del modelo ya tienen soporte suficiente en `spec/`, ADRs, provenance de priors, protocolos y tests;
- pero el artefacto nominal de Paper 1 dentro del repo todavía no está al nivel del canon que pretende resumir.

La distancia restante es editorial y documental, no matemática ni de nuevos datos.

Minimalmente, antes del freeze interno de manuscrito, debe corregirse o reemplazarse `docs/research/PAPER_1_THEORY.md` para que deje de ser un outline y pase a ser un backbone freezeable alineado con el canon v1.
