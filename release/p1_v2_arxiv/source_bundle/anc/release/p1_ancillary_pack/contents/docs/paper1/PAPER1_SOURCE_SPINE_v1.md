# Paper 1 Source Spine v1

## Regla de uso

Este `source spine` define el pack mínimo de fuentes externas que pueden usarse para framing conservador de Paper 1.

Estas fuentes:

- sí sirven para acotar wording, intended use, intended non-use y overclaim;
- no sirven para validar el modelo específico del repositorio;
- no autorizan causalidad, readiness clínica, performance externa ni eficacia terapéutica absoluta.

## 1. IMI Clinical Myopia Control Trials and Instrumentation

### Qué soporta

- priorizar AL y refracción como outcomes primarios de ensayos de control de miopía;
- exigir protocolización estricta de medición;
- justificar cautela instrumental y de acquisition semantics.

### Qué no soporta

- validar clínicamente el gemelo digital del repo;
- convertir el operating point v1 en norma clínica externa;
- justificar ranking terapéutico definitivo del repositorio.

### Wording permitido

- "Consistente con IMI, Paper 1 prioriza AL como endpoint estructural primario y exige cautela de medición para AL y SE."

### Wording prohibido

- "IMI valida clínicamente el modelo del repo."
- "IMI demuestra readiness clínica del gemelo digital."

## 2. IMI Experimental Models of Emmetropization and Myopia

### Qué soporta

- framing mecanístico general sobre emetropización y feedback visual;
- plausibilidad biológica de discutir control óptico/farmacológico sin recurrir a black-box prediction;
- racional general para un paper fundacional de inspiración mecanística.

### Qué no soporta

- la forma exacta del estado `x_t = [L_t, C_t, N_t]^T`;
- los parámetros concretos congelados en el repo;
- claims de identificabilidad individual humana del modelo v1.

### Wording permitido

- "La literatura experimental de emetropización aporta un trasfondo mecanístico general compatible con el framing de Paper 1."

### Wording prohibido

- "Los modelos experimentales confirman las ecuaciones concretas del repo."
- "La literatura experimental valida `mu_t`, `beta_C` o `beta_N` tal como están parametrizados en v1."

## 3. IMI Interventions for Controlling Myopia Onset and Progression

### Qué soporta

- cautela al comparar cambios refractivos frente a cambios en AL;
- mayor peso interpretativo de la elongación axial frente al error refractivo;
- reconocimiento de que ortho-k tiene un componente corneal/óptico que complica la lectura puramente estructural;
- framing prudente sobre diferencias entre modalidades y sobre rebound.

### Qué no soporta

- fijar la biblioteca `beta_C` del repo como eficacia clínica verdadera;
- convertir resultados de intervención en ranking terapéutico definitivo del manuscrito;
- justificar contrafactuales del repo como efectos causales.

### Wording permitido

- "La literatura IMI de intervenciones refuerza que AL debe pesar más que SE en la lectura de respuesta y que los cambios refractivos y axiales no siempre coinciden."

### Wording prohibido

- "IMI demuestra que `beta_C` captura la eficacia absoluta por modalidad."
- "IMI demuestra que los contrafactuales del repo son clínicamente válidos."

## 4. IMI Pathologic Myopia

### Qué soporta

- mantener fuera de scope la miopía patológica;
- distinguir miopía patológica de alta miopía o de miopía axial pediátrica típica;
- justificar un boundary clínico conservador para Paper 1.

### Qué no soporta

- extender Paper 1 a patología retiniana o a miopía patológica;
- presentar el repo como herramienta para diagnóstico o manejo de complicaciones de miopía patológica.

### Wording permitido

- "Paper 1 se restringe a miopía axial pediátrica típica y deja explícitamente fuera de alcance la miopía patológica."

### Wording prohibido

- "Paper 1 cubre o valida manejo de miopía patológica."

## 5. TRIPOD

### Qué soporta

- transparencia en reporting;
- intended use e intended non-use explícitos;
- especificación clara de outcome, observaciones, limitaciones y boundary de claims;
- disciplina de no confundir desarrollo conceptual con validación no reportada.

### Qué no soporta

- afirmar que Paper 1 es un estudio empírico de validación;
- afirmar cumplimiento formal completo de un checklist de validación si tal exercise no se hizo.

### Wording permitido

- "Paper 1 toma de TRIPOD un estándar de transparencia y delimitación de uso, no un sello de validación clínica."

### Wording prohibido

- "Paper 1 es TRIPOD-compliant en sentido de study report validado."

## 6. TRIPOD+AI

### Qué soporta

- un lente parcial sobre intended use, reporting transparente y control de overclaim;
- una disciplina útil para reviewers acostumbrados a prediction-model papers.

### Qué no soporta

- tratar Paper 1 como paper AI/ML;
- reclamar cumplimiento completo TRIPOD+AI;
- convertir el manuscrito en estudio de desarrollo/validación con performance estimada.

### Wording permitido

- "TRIPOD+AI solo se usa como lente parcial de claridad y control de sobreinterpretación."

### Wording prohibido

- "Paper 1 cumple TRIPOD+AI de forma completa."
- "Paper 1 es un estudio AI de validación clínica."

## 7. PROBAST+AI

### Qué soporta

- cautela sobre aplicabilidad;
- cautela sobre riesgo de sobreclaim;
- distinción entre calidad del framing del modelo y evidencia empírica de performance.

### Qué no soporta

- afirmar evaluación formal completa de riesgo de sesgo de Paper 1;
- inferir validez clínica por el mero hecho de pasar una revisión editorial conservadora.

### Wording permitido

- "PROBAST+AI se usa solo como lente limitada para aplicabilidad y control de claims."

### Wording prohibido

- "Paper 1 pasa PROBAST+AI."
- "PROBAST+AI demuestra utilidad clínica del gemelo digital."

## 8. Prediction versus causality methodology

### Fuentes mínimas sugeridas

- "Prediction versus aetiology: common pitfalls and how to avoid them"
- "Predictive models aren't for causal inference"

### Qué soporta

- separar predicción de causalidad;
- afirmar que resultados de predicción no deben interpretarse etiológicamente;
- mantener que los contrafactuales del repo son model-conditioned y no equivalen a efectos causales identificados.

### Qué no soporta

- presentar un contrafactual del modelo como efecto terapéutico individual;
- usar un modelo predictivo o mecanístico restringido como sustituto de diseño causal.

### Wording permitido

- "Los contrafactuales de Paper 1 son condicionados al modelo y no deben traducirse a causalidad terapéutica."

### Wording prohibido

- "El modelo estima efectos causales individuales."
- "La simulación contrafactual equivale a recomendación terapéutica."

## Cierre operativo

Si una frase no puede mapearse limpiamente a alguno de los bloques anteriores como framing conservador, esa frase no debe entrar en Paper 1.
