# Clinical Input Bridge

## Objetivo

El puente clínico conecta `data/schemas/patient_longitudinal.schema.json` con el fitter restringido de `src/myopia_twin/inference/constrained_fit.py` sin alterar:

- ecuaciones del núcleo v1;
- parámetros congelados de población;
- política de identificabilidad por régimen A/B/C/D.

## Flujo

1. `src/myopia_twin/io/patient_schema.py` valida el JSON contra el schema canónico.
2. `src/myopia_twin/io/patient_loader.py` normaliza visitas, ojos, fechas, edad, tratamiento y adherencia en un modelo interno auditable.
3. `src/myopia_twin/io/regime_classifier.py` clasifica por ojo el régimen A/B/C/D y marca flags de confianza.
4. `src/myopia_twin/cli/fit_patient.py` ejecuta el fitter solo en C/D y devuelve `unsupported_for_individual_fit` en A/B o cuando falta edad usable.

## Modelo interno

La representación normalizada preserva:

- `visit_index` normalizado y `source_visit_index` original;
- `source_eye_index` original;
- `visit_date`, `age_years` y `months_from_baseline`;
- medidas clínicas por ojo: `SE`, `AL`, `K`, cicloplejía;
- `environment_context` como passthrough auditable;
- `refraction_context`, `device_session_context`, `device_metadata` y `ortho_k_status`;
- flags de calidad observacional derivados de `src/myopia_twin/io/qc_rules.py`;
- tratamiento normalizado y flags de confianza.

Esto permite auditar reordenamientos de visitas, observación implícita cuando no hay bloque `treatment`, y disponibilidad real de AL/K por ojo.

## Decisiones de diseño explícitas

- `date_of_birth` faltante no invalida el schema, pero impide el fit individual porque el núcleo v1 depende de la edad.
- Si `treatment` falta en una visita, se normaliza como `observation` implícita y se marca `implicit_observation_for_missing_treatment`.
- Si `refraction_context` falta, el loader deriva un contexto auditable desde `cycloplegia_flag` y lo marca explícitamente.
- Si `ortho_k_status` falta, el loader deriva un estado conservador desde la clase terapéutica y lo marca explícitamente.
- Si falta `device_metadata`, la visita puede seguir cargándose, pero el clasificador la deja fuera del uso canónico C/D.
- Si `environment_context` llega por campos legacy de visita, el loader lo normaliza a un bloque canónico y deja flags de auditoría.
- `adherence_band` se mapea de forma auditable a exposición efectiva solo para el bridge operativo:
  - `low -> 0.33`
  - `medium -> 0.66`
  - `high -> 1.0`
- Ese mapeo no es evidencia clínica ni recalibra la semántica de `xi`; solo permite poblar el control efectivo que ya exige el modelo.
- `environment_context` no operacionaliza `u_ENV` en rc1; se conserva solo como passthrough auditable para bundle pre-piloto.

## Reglas de clasificación

- `A`: SE solo.
- `B`: SE + queratometría sin AL completo.
- `C`: SE + AL por ojo, sin historial terapéutico explícito completo.
- `D`: SE + AL por ojo + historial terapéutico explícito en todas las visitas de ese ojo.

La clasificación es por ojo. OD y OS pueden caer en regímenes distintos si la cobertura clínica es asimétrica.

## Gating observacional

Además del régimen A/B/C/D, el runtime v1 exige cierre observacional explícito para soportar fit individual:

- cicloplejía completa;
- provenance de dispositivo suficiente;
- cierre de washout/contaminación óptica en orto-k.

Si ese cierre falla, el ojo sigue clasificándose por régimen, pero devuelve `unsupported_for_individual_fit` con una razón explícita.

## Salidas

El CLI genera JSON determinista con:

- validación de schema;
- paciente normalizado;
- clasificación por régimen;
- resultado del fitter o estado `unsupported_for_individual_fit`.

No se introduce PHI en ejemplos ni en pruebas. El archivo de ejemplo del repositorio es desidentificado.
