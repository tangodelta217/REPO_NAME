# Multimodal Initialization Layer v1

## Purpose

Esta capa define cómo usar inputs multimodales para **inicialización**, **ponderación observacional** y **flags de calidad/provenance** sin alterar:

- el estado canónico `x_t = [L_t, C_t, N_t]^T`;
- la dinámica mensual determinista;
- la jerarquía `AL` primaria / `SE` secundaria;
- el canal óptico directo separado de ortho-k;
- la política de no causalidad y no ranking terapéutico por sí sola.

La capa multimodal es auxiliar. No reemplaza el gemelo digital.

## Inputs Allowed

- fondo de ojo
- OCT
- topografía o tomografía corneal
- texto clínico estructurado o semi-estructurado

## Outputs Allowed

La capa multimodal solo puede:

- inicializar `mu0`
- inicializar `q_eff`
- inicializar `xi`
- inicializar `N0`
- ajustar pesos del operador de observación
- generar `quality_flags` y `provenance_flags`

No puede:

- reemplazar `x_t`
- reemplazar la dinámica mensual
- producir ranking terapéutico por sí sola
- introducir causalidad
- convertir `beta_C` en eficacia clínica absoluta

## Truth Hierarchy

### Evidence Established

- El núcleo del gemelo digital es determinista y mensual.
- `AL` es endpoint estructural primario.
- `SE` es salida clínica secundaria y no es estructuralmente intercambiable con `AL`.
- Ortho-k requiere canal óptico/corneal directo separado.
- La provenance de medición y de exposición afecta interpretabilidad.

### Working Hypothesis

- Inputs multimodales pueden reducir ambigüedad de inicialización y mejorar gating observacional sin necesidad de entrar en la dinámica.
- El valor principal de la multimodalidad temprana es restringir `Theta_i`, no añadir nuevos estados.
- Señales corneales y de protocolo ayudan sobre todo a `N0` y al operador de observación.

### Design Decision

- La multimodalidad entra antes del fit o como restricción del operador observacional.
- La salida principal de la capa es una propuesta de inicialización con intervalos, pesos y flags.
- La fusión puede ser incompleta; modalidades faltantes deben degradar soporte, no inventar certeza.

### Speculation

- Ganancia clínica neta de cada modalidad en cohortes reales.
- Transporte entre sitios, dispositivos o protocolos.
- Relación estable entre biomarcadores retinianos/coroideos y `mu0`, `q_eff` o `xi`.
- Utilidad adicional de modelos fundus/OCT más complejos fuera del piloto local.

## 1. Conceptual Spec

## 1.1 Position In The Pipeline

La capa multimodal se ubica entre el `clinical input bridge` y el fitter restringido:

1. validar y normalizar fuentes multimodales;
2. derivar resúmenes auditables por modalidad;
3. fusionar esos resúmenes en:
   - inicializaciones de `mu0`, `q_eff`, `xi`, `N0`;
   - pesos o máscaras del operador observacional;
   - flags de calidad y provenance;
4. pasar el resultado al fitter canónico o al fitter `set-valued`.

No produce rollout. No produce forecast por sí sola.

## 1.2 Modal Roles

### Fundus

Uso permitido:

- generar flags de calidad de adquisición;
- contribuir a una inicialización conservadora de `mu0` o `q_eff` solo como prior o intervalo;
- generar flags estructurales de exclusión o revisión humana.

Lectura correcta:

- fondo de ojo no mide directamente `AL`, `C_t` ni `N_t`;
- su rol es contextual o de soporte para inicialización, no de sustitución del estado.

### OCT

Uso permitido:

- generar flags de calidad y segmentación;
- contribuir a la inicialización de `mu0` o `q_eff` como prior o intervalo;
- generar flags de interpretación estructural o de exclusión.

Lectura correcta:

- OCT no reemplaza biometría axial;
- puede apoyar una hipótesis de riesgo estructural o de observabilidad, pero no redefine la dinámica.

### Corneal Topography / Tomography

Uso permitido:

- inicializar o restringir `N0`;
- ajustar pesos del operador observacional refractivo;
- marcar condiciones de washout, contaminación óptica o no comparabilidad;
- reforzar la separación del canal directo de ortho-k.

Lectura correcta:

- esta modalidad es la más directamente útil para el componente no axial y para la lectura refractiva, no para inferir slowing estructural por sí sola.

### Structured / Semi-Structured Clinical Text

Uso permitido:

- extraer historial de tratamiento, adherencia, device lineage, cycloplegia, washout y protocolo;
- inicializar `xi` solo como prior o rango cuando el texto aporte historia de exposición interpretable;
- generar flags de provenance, missingness y revisión humana.

Lectura correcta:

- el texto no demuestra efecto terapéutico;
- su valor principal es cerrar provenance, exposure history y comparabilidad observacional.

## 1.3 Fused Output Semantics

La salida fusionada debe ser una de estas tres clases:

- `supported_initializer`
- `gray_zone_initializer`
- `unsupported_initializer`

Y debe incluir:

- inicializaciones puntuales o intervalares para `mu0`, `q_eff`, `xi`, `N0`;
- pesos por canal observacional;
- `quality_flags`;
- `provenance_flags`;
- `human_review_required`.

Si la evidencia multimodal es conflictiva o incompleta, la salida correcta es ampliar intervalos, bajar pesos, o marcar `gray_zone`, no inventar precisión.

## 2. Software Interfaces

## 2.1 Core Request

```python
@dataclass(frozen=True)
class MultimodalInitializationRequest:
    patient_id: str
    eye: Literal["OD", "OS"]
    age_years: float
    baseline_context: BaselineClinicalContext
    fundus: FundusPayload | None = None
    oct: OctPayload | None = None
    corneal: CornealPayload | None = None
    clinical_text: ClinicalTextPayload | None = None
```

## 2.2 Per-Modality Summaries

```python
@dataclass(frozen=True)
class FundusSummary:
    quality_score: float | None
    structural_risk_flags: tuple[str, ...]
    provenance_flags: tuple[str, ...]
    initializer_hints: InitializerHints
```

```python
@dataclass(frozen=True)
class OctSummary:
    quality_score: float | None
    retinal_or_choroidal_flags: tuple[str, ...]
    provenance_flags: tuple[str, ...]
    initializer_hints: InitializerHints
```

```python
@dataclass(frozen=True)
class CornealSummary:
    quality_score: float | None
    ortho_k_relevant_flags: tuple[str, ...]
    refractive_operator_adjustments: ObservationWeightAdjustments
    initializer_hints: InitializerHints
```

```python
@dataclass(frozen=True)
class ClinicalTextSummary:
    extracted_treatment_history: TreatmentHistorySummary
    extracted_protocol_flags: tuple[str, ...]
    provenance_flags: tuple[str, ...]
    initializer_hints: InitializerHints
```

## 2.3 Fused Output

```python
@dataclass(frozen=True)
class MultimodalInitializationResult:
    status: Literal["supported_initializer", "gray_zone_initializer", "unsupported_initializer"]
    mu0_init_mm_per_month: float | None
    q_eff_init_per_month: float | None
    xi_init_mm_per_month: float | None
    N0_init_D: float | None
    mu0_interval_mm_per_month: tuple[float, float] | None
    q_eff_interval_per_month: tuple[float, float] | None
    xi_interval_mm_per_month: tuple[float, float] | None
    N0_interval_D: tuple[float, float] | None
    observation_weight_overrides: ObservationWeightAdjustments
    quality_flags: tuple[str, ...]
    provenance_flags: tuple[str, ...]
    human_review_required: bool
    traceability: MultimodalTraceability
```

## 2.4 Suggested API Surface

```python
def summarize_fundus(payload: FundusPayload) -> FundusSummary: ...
def summarize_oct(payload: OctPayload) -> OctSummary: ...
def summarize_corneal(payload: CornealPayload) -> CornealSummary: ...
def summarize_clinical_text(payload: ClinicalTextPayload) -> ClinicalTextSummary: ...
def build_multimodal_initializer(request: MultimodalInitializationRequest) -> MultimodalInitializationResult: ...
```

## 2.5 Interaction With Existing Runtime

La integración esperada es con:

- `src/myopia_twin/io/patient_loader.py`
- `src/myopia_twin/model/provenance_observation.py`
- `src/myopia_twin/inference/set_valued.py`
- `src/myopia_twin/inference/exposure_memory.py`

Lectura correcta:

- la capa multimodal alimenta inicialización y observación;
- el rollout posterior sigue ocurriendo en `canonical_step`.

## 3. Input / Output Contract

## 3.1 Input Contract

Cada payload multimodal debe cerrar:

- `modality`
- `source_file_id` o `study_uid`
- `device_manufacturer`
- `device_model`
- `software_version`
- `acquisition_datetime`
- `laterality`
- `operator_or_reader_id` si aplica
- `site_id` si aplica
- `quality_status`
- `protocol_status`
- `derived_features`
- `extraction_method`
- `traceability_hash` o fingerprint

## 3.2 Output Contract

La salida debe cerrar:

- `status`
- inicialización puntual o intervalar de `mu0`, `q_eff`, `xi`, `N0`
- `observation_weight_overrides`
- `quality_flags`
- `provenance_flags`
- `human_review_required`
- `unsupported_reasons`
- `modalities_used`
- `modalities_missing`
- `traceability`

## 3.3 Observation Weight Contract

`observation_weight_overrides` solo puede actuar sobre:

- peso de `AL`
- peso de `SE`
- máscara de `SE`
- corrección declarativa del operador por contexto corneal o de protocolo

No puede:

- cambiar la ecuación dinámica;
- reinterpretar el canal directo de ortho-k como slowing estructural;
- inventar una observación de `AL` donde no existe.

## 4. Claims Permitted And Not Permitted

## 4.1 Claims Permitted

- La multimodalidad puede mejorar inicialización o restricción de parámetros.
- La multimodalidad puede mejorar weighting o gating del operador de observación.
- La multimodalidad puede aumentar visibilidad de provenance, comparabilidad y `gray zone`.
- La multimodalidad puede reducir el conjunto admisible en algunos casos.
- La multimodalidad puede dejar casos en abstención o revisión humana en vez de forzar una lectura limpia.

## 4.2 Claims Not Permitted

- “La multimodalidad reemplaza el estado latente.”
- “La multimodalidad reemplaza la dinámica mensual.”
- “La multimodalidad identifica causalmente el mejor tratamiento.”
- “La multimodalidad produce ranking terapéutico por sí sola.”
- “Un biomarcador corneal o de imagen demuestra slowing estructural sin `AL`.”
- “La capa multimodal valida clínicamente el gemelo.”
- “Los hints multimodales convierten `beta_C` en eficacia clínica absoluta.”

## 4.3 Boundary Language

Usar:

- `initialization support`
- `observation weighting`
- `provenance-aware gating`
- `gray-zone escalation`
- `model-conditioned`

Evitar:

- `best treatment`
- `causal effect`
- `validated multimodal predictor`
- `clinical-grade ranking`

## 5. What Can Be Proven Without Data Vs What Requires Pilot Real

## 5.1 Provable Without Real Data

- compatibilidad algebraica con el núcleo canónico;
- que la capa no añade estados latentes ni altera `canonical_step`;
- que `AL` sigue siendo endpoint estructural primario;
- que ortho-k mantiene canal óptico directo separado;
- que el contrato de I/O es auditable y deterministicamente serializable;
- que modalidades faltantes degradan soporte en vez de generar certeza falsa;
- que la capa puede emitir `gray_zone` o `unsupported_initializer`;
- que el ranking terapéutico no sale de esta capa por diseño.

Esto puede probarse con:

- tests de interfaz;
- tests de invariantes;
- tests sintéticos de missingness y provenance conflict;
- tests de no-override de la dinámica.

## 5.2 Requires Pilot Real

- calibración real de mapas multimodales hacia `mu0`, `q_eff`, `xi`, `N0`;
- utilidad incremental frente a inicialización clínica estándar;
- reproducibilidad inter-device e inter-reader;
- estabilidad de flags derivados desde fondo de ojo, OCT o texto;
- robustez de la extracción de provenance desde texto semi-estructurado;
- valor real de topografía/tomografía para ajustar pesos de `SE`;
- valor clínico de usar multimodalidad para estrechar `Theta_i`.

## 5.3 Human Evidence Still Needed

- definición operativa de features fundus/OCT aceptables por protocolo;
- harmonización por dispositivo;
- política de lectura humana y adjudicación en `gray_zone`;
- documentación de sesgo y drift entre sitios;
- trazabilidad de extracción para texto clínico libre.

## Suggested Development Order

1. texto clínico y corneal como primeras modalidades de utilidad práctica;
2. hooks de quality/provenance antes que regresores de inicialización agresivos;
3. salida intervalar antes que point estimate fuerte;
4. integración con `set-valued` y `provenance-aware observation` antes de cualquier ambición predictiva.

## Boundary Reminder

La multimodalidad en v1.1 debe leerse como:

- ayuda de inicialización;
- ayuda de observabilidad;
- ayuda de provenance y control de calidad.

No debe leerse como:

- motor dinámico alternativo;
- modelo causal;
- ranking terapéutico;
- sustituto de biometría axial.
