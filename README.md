# Myopia Digital Twin v1 Runtime / Research Repo

Gemelo digital determinista del crecimiento ocular pediátrico para miopía, con motor contrafactual de tratamiento.

## Fuente maestra

La especificación canónica está en:

- `spec/MASTER_SPEC_v0.md`
- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `spec/POPULATION_LAYER_v1.md`

## Estado actual

Este repo ya no es solo una base fundacional. Hoy contiene:

- runtime público `v1` para modelo canónico de 3 estados;
- cuarentena explícita del runtime legacy bajo `myopia_twin.compat.legacy`;
- bridge clínico con provenance observacional, schemas y reportes JSON/Markdown;
- inferencia restringida `C/D`, resumen set-valued y abstención robusta en contrafactuales;
- pipeline sintético y de release para Paper 2.

Boundary explícito:

- research-use only;
- no recomendación clínica automatizada;
- no causalidad identificada por el replay observacional o por el motor contrafactual;
- no ranking clínico definitivo entre tratamientos.

## Objetivo del runtime v1

Construir un núcleo reproducible que permita:

1. ajustar un gemelo individual a historia longitudinal escasa;
2. simular trayectorias axiales y refractivas;
3. comparar escenarios contrafactuales de tratamiento;
4. preparar Paper 1, Paper 2 y piloto clínico.

## Principios v1

- Endpoint primario: **longitud axial**
- Núcleo matemático: **modelo determinista de espacio de estados**
- Unidad computacional: **ojo**, con parámetros compartidos a nivel niño
- Sin nuevos estados latentes en v1
- Sin ruido de proceso libre
- Observación con provenance
- Inference set-valued y abstención cuando el soporte es insuficiente

## Estructura principal

- `spec/`: documento maestro
- `docs/adr/`: decisiones congeladas
- `docs/research/`: plan de papers y piloto
- `docs/clinical/CLINICAL_RULE_MANIFEST_v1.json`: manifiesto machine-readable de reglas clínicas fuertes
- `data/schemas/`: contrato de datos
- `data/schemas/generated/clinical_rule_fragments_v1.json`: fragmentos de schema generados desde el manifiesto clínico
- `data/priors/`: capa poblacional congelada versionada
- `src/myopia_twin/`: implementación del núcleo
- `tests/`: pruebas unitarias mínimas

La formulación recomendada para Paper 1 / Paper 2 sigue estando en `src/myopia_twin/model/minimal.py` y en `spec/MATH_MODEL_v1.md`, `spec/INFERENCE_SPEC_v1.md` y `spec/POPULATION_LAYER_v1.md`.

Legacy:

- la ruta histórica sigue presente;
- no es la API pública recomendada;
- queda aislada y auditada por `docs/adr/ADR-0010-legacy-quarantine-and-public-api.md`.

## Puesta en marcha

```bash
python -m pip install -e .
pytest
```

Targets útiles:

```bash
make test
make test-v1
make audit-v1-imports
make smoke-fit
make smoke-report
make smoke-paper2
```

## Licencia

Este repositorio incluye una licencia explícita `MIT` en [`LICENSE`](LICENSE).

Lectura correcta:

- la licencia del software ya está congelada como `MIT`;
- esto no fija todavía una URL pública canónica del repositorio;
- esto no implica DOI, archive completion ni public software release completion.

## Pipeline clínico mínimo

Fit individual:

```bash
python -m myopia_twin.cli.fit_patient \
  examples/patient_longitudinal_minimal.json \
  --output /tmp/fit_patient.json \
  --coarse-grid-points 5 \
  --refine-grid-points 5
```

Reportes fit + contrafactual:

```bash
python -m myopia_twin.cli.report_patient \
  examples/patient_longitudinal_minimal.json \
  --output-dir /tmp/report_patient \
  --coarse-grid-points 5 \
  --refine-grid-points 5 \
  --counterfactual-horizon-months 6
```

La salida contrafactual expone:

- una referencia puntual reproducible del mejor miembro admisible;
- un resumen `set-valued`;
- una decisión robusta `evaluable` / `gray_zone` / `abstain`.
- un CSV `admissible_set_audit_<EYE>.csv` con el conjunto admisible expandido por miembro y horizonte `0/12/24/36`.

Smoke tests de estados robustos:

```bash
python -m myopia_twin.cli.report_patient \
  examples/patient_longitudinal_smoke_evaluable.json \
  --output-dir /tmp/report_patient_evaluable \
  --beta-c-library weak_ranked_structural \
  --counterfactual-horizon-months 6

python -m myopia_twin.cli.report_patient \
  examples/patient_longitudinal_minimal.json \
  --output-dir /tmp/report_patient_gray_zone

python -m myopia_twin.cli.report_patient \
  examples/patient_longitudinal_smoke_abstain.json \
  --output-dir /tmp/report_patient_abstain
```

Lectura esperada:

- `patient_longitudinal_smoke_evaluable.json` con `weak_ranked_structural` produce `robust_counterfactual_decision.status = evaluable`.
- `patient_longitudinal_minimal.json` produce `robust_counterfactual_decision.status = gray_zone`.
- `patient_longitudinal_smoke_abstain.json` produce `robust_counterfactual_decision.status = abstain`.

## Simulaciones Paper 2

El paquete sintético de Paper 2 vive en:

- `src/myopia_twin/synthetic/cohort.py`
- `src/myopia_twin/experiments/identifiability.py`
- `src/myopia_twin/experiments/counterfactual.py`
- `src/myopia_twin/cli/run_paper2.py`

### Principios implementados

- núcleo determinista solamente;
- modelo canónico de 3 estados `L, C, N`;
- sin ruido de proceso libre;
- `beta_C` tratada como firma relativa, no como eficacia clínica absoluta;
- canal óptico directo de orto-k preservado en `beta_N`.

### Governance de aceptación Paper 2

El harness de acceptance de Paper 2 existe y es reproducible, pero sus thresholds científicos siguen bloqueados.
Eso significa:

- el paquete puede correr;
- el estado correcto hoy puede ser `blocked`;
- `blocked` no equivale automáticamente a `fail`.

### Correr la matriz de identifiabilidad

```bash
python -m myopia_twin.cli.run_paper2 identifiability \
  --output-dir artifacts/paper2/identifiability \
  --cohort-size 8 \
  --seed 7 \
  --forecast-visits 2 \
  --visit-interval-months 1 \
  --beta-c-library class_agnostic_default
```

Esto genera:

- `identifiability_results.json`
- `identifiability_results.csv`

Cada fila resume una celda de la matriz Paper 2:

- regímenes `A/B/C/D`
- `1/2/3/4` visitas observadas
- tratamiento `stable` vs `switch`
- adherencia `known` vs `unknown`

### Correr un experimento contrafactual detallado

```bash
python -m myopia_twin.cli.run_paper2 counterfactual \
  --output-dir artifacts/paper2/counterfactual \
  --regime D \
  --observed-visits 4 \
  --treatment-pattern switch \
  --adherence-known \
  --cohort-size 4 \
  --seed 11 \
  --horizon-months 12
```

Esto genera:

- `counterfactual_results.json`
- `counterfactual_results.csv`

El JSON incluye:

- configuración del experimento;
- parámetros congelados declarados;
- parámetros estimados por régimen;
- errores de recuperación paramétrica;
- `AL forecast MAE`;
- `SE forecast MAE`;
- `ranking stability`;
- banderas de baja confianza.

### Bibliotecas `beta_C`

El CLI permite seleccionar la firma estructural congelada usada en la simulación:

- `class_agnostic_default`
- `weak_ranked_structural`
- `no_environment_effect`

Estas bibliotecas son para análisis de sensibilidad del operating point v1.  
No deben interpretarse como ranking clínico definitivo entre modalidades.
