# Prior Provenance Schema v1

## Objetivo

`data/priors/frozen_population_v1.provenance.json` cierra la trazabilidad machine-readable de la capa poblacional congelada v1 sin cambiar:

- ecuaciones;
- valores numéricos del JSON congelado;
- separación entre evidencia, hipótesis y decisiones de diseño.

El archivo no reemplaza a `spec/` ni a los ADR. Su función es:

- declarar para cada prior o familia congelada su rol y unidades;
- fijar la base temporal operativa;
- enlazar cada entrada con una fuente interna canónica;
- marcar explícitamente TODOs de provenance cuando falte una fuente solicitada.

## Top-Level Contract

Campos obligatorios:

- `schema_version`
- `prior_file`
- `prior_version`
- `model_time_base`
- `citation_registry`
- `open_todos`
- `entries`

### `model_time_base`

Contrato mínimo:

- `label`
- `delta_t_months`
- `delta_t_years`
- `notes`

Uso:

- cierra el `Delta t` operativo del modelo;
- evita inferencias implícitas sobre si un coeficiente discreto es por visita o por mes;
- deja explícito cuándo un parámetro permanece en `1/year` porque la edad se expresa en años.

### `citation_registry`

Mapa `citation_key -> {path, kind, ...}`.

La clave debe apuntar a una fuente interna concreta o a una ausencia explícita. Ejemplos válidos:

- spec aceptado;
- ADR aceptado;
- JSON congelado;
- fuente solicitada pero ausente en repo.

### `open_todos`

Lista de huecos de provenance no cerrados todavía.

Cada TODO debe incluir como mínimo:

- `todo_key`
- `citation_key`
- `reason`

Regla:

- si una fuente solicitada por producto o investigación no existe en el repo, no se inventa;
- se registra aquí y se mantiene el resto de la trazabilidad enlazada a `spec/`, ADRs y JSON congelado.

## Entry Contract

Cada elemento de `entries` representa un prior concreto, una familia derivada o un alias de serialización.

Campos obligatorios por entrada:

- `parameter_name`
- `json_pointer`
- `role`
- `units`
- `model_time_base`
- `source_type`
- `citation_key`
- `evidence_strength`
- `rationale`
- `uncertainty`
- `why_frozen_now`
- `statement_class`

Campos opcionales:

- `value_snapshot`
- `source_json_pointers`
- `alias_of`

## Enums Operativos

### `statement_class`

Debe ser exactamente uno de:

- `established_evidence`
- `working_hypothesis`
- `design_choice`
- `speculation`

Lectura correcta:

- `design_choice` es la clase dominante en el JSON congelado v1;
- `working_hypothesis` se reserva para bibliotecas de sensibilidad o familias retenidas para robustez;
- `speculation` no debe usarse para claims operativos del MVP.

### `source_type`

Valores operativos usados en v1:

- `operating_point_freeze`
- `derived_family`
- `serialization_alias`
- `sensitivity_library`

Interpretación:

- `operating_point_freeze`: valor numérico congelado directamente en el operating point v1;
- `derived_family`: familia funcional cerrada a partir de parámetros congelados;
- `serialization_alias`: duplicado estructural en el JSON exportado, sin contenido científico nuevo;
- `sensitivity_library`: variante controlada para análisis de robustez Paper 2.

### `evidence_strength`

Valores usados en v1:

- `high`
- `moderate`
- `low`
- `todo`

Lectura correcta:

- `high` no significa validez clínica universal; solo que el cierre interno está fuerte y bien soportado por canon/ADR;
- `low` es la marca normal para un operating point v1 que sigue necesitando recalibración externa;
- `todo` debe usarse si la entrada depende de una fuente aún ausente o no cerrada.

## Coverage Policy

La cobertura mínima exigida es:

1. Todo leaf científico del JSON congelado, salvo metadatos generales (`version`, `scope`, `notes`), debe quedar cubierto por:
   - una entrada con `json_pointer` exacto; o
   - una entrada de `serialization_alias` o `derived_family` que lo cite en `source_json_pointers`.
2. Las familias derivadas no almacenadas como leaf numérico en el JSON, pero usadas por el modelo, deben aparecer como entradas explícitas:
   - `L_em(a)`
   - `g_em(a)`
   - `SE_em(a)`
   - `n_ref(a,K)`
3. Debe quedar explícito que:
   - `beta_C` es relativa y adimensional;
   - `beta_C` no es eficacia clínica absoluta;
   - `beta_N` es una firma óptica/corneal directa, adimensional;
   - `rho_C` y `rho_N` son persistencias discretas adimensionales sobre la malla mensual.

## JSON Pointer Policy

- `json_pointer` apunta al campo principal que la entrada representa.
- `source_json_pointers` se usa cuando:
  - una familia se deriva de varios parámetros;
  - existe un alias de serialización;
  - la semántica relevante no cabe en un único leaf.

## Research Note Closure in v1

La nota humana citada por el contrato ya está materializada en:

- `docs/research/FROZEN_PRIOR_PROVENANCE_v1.md`

La trazabilidad queda cerrada en dos capas:

- narrativa humana en la nota de research;
- provenance machine-readable en `data/priors/frozen_population_v1.provenance.json`.
