# AGENTS.md

## Proposito Del Repo

`Myopia Digital Twin` implementa un gemelo digital determinista para progresion axial pediatrica de miopia.
El objetivo del repo es simulacion mecanistica, ajuste restringido bajo datos longitudinales escasos,
analisis de identifiabilidad, replay sintetico y contrafactuales model-conditioned auditables.
El objetivo cientifico es interpretabilidad y trazabilidad, no black-box prediction ni automatizacion clinica.

## Canon Obligatorio Antes De Editar

Lee primero y usa como canon, en este orden:

1. `spec/MASTER_SPEC_v0.md`
2. `spec/MATH_MODEL_v1.md`
3. `spec/INFERENCE_SPEC_v1.md`
4. `spec/POPULATION_LAYER_v1.md`
5. `docs/adr/*.md`
6. `docs/research/*`
7. `README.md`

Lee tambien estos documentos cuando apliquen:

- `docs/clinical/*.md` si tocas `io/`, `report/`, `data/schemas/`, gating observacional, QC o entradas clinicas.
- `docs/implementation/*.md` si tocas detalles operativos ya implementados.

Regla de precedencia:

- `spec/` > `docs/adr/` > `docs/research/` > `README.md` > `docs/clinical/` > `docs/implementation/`
- `docs/implementation/` nunca sobreescribe el canon cientifico.

## Protocolo De Ejecucion De Prompts

Antes de cada tarea, leer:

- `AGENTS.md`
- `PLANS.md`
- `docs/implementation/CODEX_EXECUTION_LEDGER.md`

Workflow operativo:

- seguir `docs/implementation/CODEX_EXECUTION_PROTOCOL_v1.md`;
- usar la skill local `.agents/skills/myopia_step_gate/SKILL.md` cuando aplique;
- registrar items fuera de scope como `deferred`;
- cerrar cada prompt con exactamente un `terminal_state` y un `next_prompt_id`.

## Jerarquia De Verdad

Toda nota, auditoria, PR o comentario tecnico debe separar explicitamente:

### Evidence Established

- Restricciones apoyadas por spec, ADR y canon congelado.

### Working Hypothesis

- Supuestos cientificos utiles pero aun falsables.

### Design Decision

- Elecciones de arquitectura o implementacion congeladas para esta version.

### Speculation

- Lo no cerrado por spec/ADR/runtime.
- Nunca se debe shippear como si fuera canon.

## Layout Del Repo

Directorios principales y su funcion real en este repo:

- `spec/`: fuente de verdad cientifica.
- `docs/adr/`: decisiones aceptadas y no-go claims.
- `docs/research/`: backbone de papers, governance y freeze policies.
- `docs/clinical/`: boundary clinico-operativo, SOPs, QC, washout, CRFs y privacidad.
- `docs/implementation/`: notas operativas y auditorias locales.
- `config/`: configuracion versionada de acceptance, aliases y release helpers.
- `data/priors/`: capa poblacional congelada y provenance machine-readable.
- `data/schemas/`: contratos JSON de entrada y salida.
- `data/synthetic/`: notas de datos sinteticos.
- `examples/`: ejemplos minimos reproducibles para CLI/reportes.
- `src/myopia_twin/model/`: runtime canonico v1 y operatorio observacional.
- `src/myopia_twin/population/`: capa poblacional congelada.
- `src/myopia_twin/inference/`: fit restringido, confianza, set-valued y abstencion.
- `src/myopia_twin/io/`: schema validation, loader, normalizacion, QC y clasificacion por regimen.
- `src/myopia_twin/report/`: contratos y reportes JSON/Markdown.
- `src/myopia_twin/analysis/`: ranking robusto, perfiles y analisis auxiliares.
- `src/myopia_twin/experiments/`: runners sinteticos y acceptance.
- `src/myopia_twin/paper2/`: bundles, manifests, freeze builders y replay package.
- `src/myopia_twin/compat/legacy/`: cuarentena explicita del runtime legacy.
- `src/myopia_twin/cli/`: entrypoints reproducibles del repo.
- `tests/`: cobertura v1, legacy quarantine, contratos y smokes end-to-end.
- `papers/`, `preprints/`: material editorial; no es runtime canonico.

No son fuente normativa:

- `_codex_import_tmp/`
- `.smoke/`
- `__pycache__/`
- artefactos temporales de release o smoke

## Como Correr El Proyecto

Build/setup soportado hoy:

```bash
python -m pip install -e .
```

Flujo minimo de uso:

```bash
pytest
```

CLI principal para ajuste individual:

```bash
python -m myopia_twin.cli.fit_patient \
  examples/patient_longitudinal_minimal.json \
  --output /tmp/fit_patient.json \
  --coarse-grid-points 5 \
  --refine-grid-points 5
```

CLI principal para reportes:

```bash
python -m myopia_twin.cli.report_patient \
  examples/patient_longitudinal_minimal.json \
  --output-dir /tmp/report_patient \
  --coarse-grid-points 5 \
  --refine-grid-points 5 \
  --counterfactual-horizon-months 6
```

CLI principal para Paper 2:

```bash
python -m myopia_twin.cli.run_paper2 identifiability \
  --output-dir /tmp/myopia_identifiability \
  --cohort-size 1 \
  --seed 1 \
  --grid-points 3 \
  --horizon-months 3

python -m myopia_twin.cli.run_paper2 counterfactual \
  --output-dir /tmp/myopia_counterfactual \
  --regime D \
  --observed-visits 3 \
  --treatment-pattern switch \
  --adherence-known \
  --cohort-size 1 \
  --seed 1 \
  --grid-points 3 \
  --horizon-months 3
```

## Build, Test Y Lint

No hay hoy un linter de estilo general tipo `ruff`, `black` o `mypy` configurado como gate oficial.
No inventes un stack nuevo de lint sin tarea explicita.

Comandos reales disponibles en el repo:

```bash
python -m pip install -e .
pytest
make test
make test-v1
make test-legacy
make test-e2e
make certify-v1
make audit-v1-imports
make smoke-fit
make smoke-report
make smoke-paper2
```

Checks utiles por superficie:

- Si tocas `src/myopia_twin/model/`, `population/`, `inference/` o cualquier ruta v1: `make audit-v1-imports`
- Si tocas schemas: `pytest tests/test_schema_dialect_policy.py tests/test_patient_schema_validation.py`
- Si tocas reporting: `pytest tests/test_fit_result_schema.py tests/test_counterfactual_report_schema.py tests/test_report_low_confidence_semantics.py`
- Si tocas fitter/confianza: `pytest tests/test_constrained_fit.py tests/test_low_confidence_flags.py tests/test_set_valued_inference.py tests/test_robust_ranking.py`
- Si tocas CLI/Paper 2: `make smoke-paper2`

## Convenciones De Ingenieria

- API publica por defecto = v1. Legacy solo via `myopia_twin.compat.legacy` o tareas explicitamente legacy.
- No introduzcas imports legacy en rutas certificables v1. Ejecuta `make audit-v1-imports` cuando toques rutas v1.
- Mantener determinismo, unidades explicitas en nombres y contratos tipados.
- Mantener nombres canonicos en contratos visibles; los aliases solo son compatibilidad, no una segunda ontologia.
- Preservar `low_confidence_reasons`, `unsupported_reason`, provenance y disclaimers end-to-end.
- `environment_context` se captura y devuelve para auditoria, pero no operacionaliza `u_ENV` en v1 actual.
- Si cambias un contrato visible, actualiza schema, loader/report, tests y documentacion relevante en la misma pasada.
- Si cambias comportamiento cientifico, no basta con tocar codigo: hace falta update de spec/ADR o la tarea debe quedar bloqueada.
- No uses `docs/implementation/` para justificar desalineacion con `spec/` o `docs/adr/`.
- Mantener fixtures y ejemplos deidentificados; preferir sinteticos.

## Restricciones Cientificas Duras

Estas restricciones no se negocian sin ADR y cambio de spec:

- Separar siempre `Evidence Established`, `Working Hypothesis`, `Design Decision` y `Speculation`.
- Respetar el estado canonico `x_t = [L_t, C_t, N_t]^T`.
- Respetar tiempo discreto mensual con `Delta = 1` mes.
- `AL` es el endpoint estructural primario.
- `SER/SE` es salida clinica secundaria requerida.
- No introducir nuevos estados latentes en v1.
- No introducir ruido de proceso libre, GP residuals ni neural residuals en el core.
- `C0` es derivado canonico; no se libera como parametro independiente en MVP inference.
- `gamma_L`, `rho_C`, `rho_N`, `lambda_mu`, `kappa_N`, `L_em(a)`, `g_em(a)`, `SE_em(a)`, `n_ref(a,K)`, `beta_C` y `beta_N` siguen congelados a nivel poblacional.
- `beta_C` es relativa y adimensional; la magnitud absoluta de respuesta estructural vive en `xi`.
- `beta_N` representa el canal optico/corneal directo de ortho-k; un cambio refractivo no equivale automaticamente a enlentecimiento estructural.
- La observacion debe conservar provenance, cicloplejia, device metadata y washout/contaminacion de ortho-k.
- La inferencia debe permanecer set-valued cuando el soporte es ancho y debe abstenerse o quedar en `gray_zone` cuando no hay soporte para forzar ranking.
- El rollout estructural usado para fit debe respetar la monotonicidad dura `g_em(a_t) + mu_t - C_t >= 0`.
- No inventar thresholds, performance numbers, effect sizes ni eficacia clinica absoluta.
- No convertir bibliotecas `beta_C` o ranking outputs en claims clinicos asentados.
- No presentar replay observacional ni contrafactuales model-conditioned como causalidad identificada.

## Seguridad, Privacidad Y Boundary Clinico

- No PHI. No escribir, copiar ni serializar nombres, MRN, direcciones, telefonos, emails, fechas completas de nacimiento reales ni texto libre identificable.
- Los `patient_id`, `study_subject_id`, `operator_code` y `site_device_id` deben permanecer deidentificados o sinteticos.
- No claims clinicos de eficacia comparativa, no ranking terapeutico como verdad asentada, no recomendacion automatizada para cuidado.
- Si una visita falla gating observacional, la salida correcta es bloquear, degradar o marcar descriptive-only; nunca aprobar silenciosamente.
- Si aparece dato clinico real no deidentificado, detener el trabajo y escalarlo antes de seguir.

## Que Significa Done

Una tarea queda `done` solo si:

- se leyo el canon relevante antes de editar;
- el cambio es explicitamente science-preserving o se deja claro que requiere ADR/spec;
- se actualizaron tests, schemas, docs y reportes afectados por el cambio;
- se ejecutaron los comandos de validacion proporcionales al alcance, o se declara explicitamente por que no se ejecutaron;
- no se introdujo PHI ni lenguaje clinico/causal no soportado;
- no se ocultaron warnings, bloqueos, `low_confidence_reasons` o tensiones legacy;
- el cierre explicita si algo sigue siendo tension conocida o ausencia intencional.

Formato de cierre esperado:

- `diff resumido`
- `archivos tocados`
- `tests ejecutados`
- `riesgos`
- `supuestos de diseno`

## Tensiones Conocidas

No las "arregles" en silencio salvo que la tarea lo pida:

- El runtime legacy sigue presente pero en cuarentena; no equivale al canon v1.
- Los regimenes `A/B` existen para clasificacion y reporting, no para fit individual canonico.
- `environment_context` es passthrough auditable; no es un canal estructural activo del modelo v1 actual.
- Los thresholds de Paper 2 siguen correctamente bloqueados o nulos hasta soporte de freeze/pilot.
- La inferencia set-valued y la abstencion existen, pero no toda ruta user-facing usa ranking robusto por defecto; evita lenguaje de ganador unico cuando el soporte es debil.
- El runtime sigue siendo eye-level aunque parte de la interpretacion cientifica es child-shared.
