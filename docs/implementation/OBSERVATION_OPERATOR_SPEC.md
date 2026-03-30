# Observation Operator Spec

## Purpose

Esta capa hace explícita la separación:

- estado interno `x_t` != observación
- lectura clínica ideal `\tilde y_t`
- operador observacional provenance-aware `O_{m_t}(\tilde y_t, w_t)`

El canon operativo queda:

`y_t = O_{m_t}(\tilde y_t, w_t) + eps_t`

La dinámica base sigue siendo determinista y no introduce ruido de proceso libre.

## Scope

La capa `myopia_twin.observation`:

- clasifica observaciones por provenance;
- decide si una lectura es `supported`, `low_confidence` o `blocked`;
- separa observación cruda de valor admisible para ajuste canónico;
- fija tolerancias residuales por clase observacional;
- deja hooks explícitos para heteroscedasticidad auditable.

No:

- cambia el estado canónico `[L, C, N]`;
- agrega estados latentes;
- convierte decisiones de software en evidencia clínica.

## First-Level Objects

- `src/myopia_twin/observation/provenance.py`
- `src/myopia_twin/observation/operator.py`
- `src/myopia_twin/observation/residuals.py`

Compatibilidad:

- `src/myopia_twin/model/provenance_observation.py` reexporta la nueva capa.

## Canonical Observation Classes

### Axial length

- `AL_CANONICAL_SAME_DEVICE`
  - canónica para ajuste estructural
  - requiere lineage y sesión completas
  - mismo stack / sin mixed-device no armonizado

- `AL_MIXED_DEVICE`
  - explícitamente marcada como mixed-device
  - puede quedar `low_confidence` si el cruce está armonizado
  - puede quedar `blocked` si el cruce es `mixed_unharmonized`

### Spherical equivalent refraction

- `SER_CYCLO_CANONICAL`
  - la única clase SER canónica para ajuste estructural
  - requiere cicloplejía completa y protocolo canónico

- `SER_NONCYCLO`
  - no puede pasar como canonical SER
  - queda fuera del residual estructural canónico
  - puede conservarse como lectura observacional parcial / audit trail
  - bloquea claims estructurales

- `SER_ORTHO_K_CONTAMINATED`
  - ortho-k actual/reciente con washout no completo o contaminación óptica
  - no puede entrar como SE estructural canónica
  - bloquea claims estructurales

### Keratometry

- `K_CANONICAL`
  - queratometría exógena canónica para soportar `n_ref(a_t, K_t)`

- `K_ORTHO_K_ON_TREATMENT`
  - queratometría bajo modificación corneal de ortho-k
  - no se trata como referencia corneal estable
  - queda como soporte parcial / low-confidence

### Fallback

- `UNKNOWN_PROVENANCE`
  - provenance insuficiente o device lineage no resoluble
  - no debe colarse como observación canónica

## Support Status Semantics

- `supported`
  - la lectura es canónica para el uso previsto del canal

- `low_confidence`
  - la lectura existe y puede restringir parcialmente, pero no debe leerse como canónica

- `blocked`
  - la lectura no soporta el claim estructural previsto
  - el operador conserva `observed_value` si existe, pero `fit_value` queda `null`

## Provenance Inputs

La provenance de primer nivel guarda:

- `device_metadata`
  - `manufacturer`
  - `model`
  - `software_version`
  - `site_device_id`
  - `operator_code`
  - `measurement_order`
  - `time_of_day_local`
  - `harmonization_status`

- `session_metadata`
  - `mixed_device_with_previous_visits`
  - `software_changed_since_previous_visit`

- `protocol_id`
- `refraction_class`
- `cycloplegia_status`
- `orthokeratology_current_or_recent`
- `washout_status`
- `optical_contamination_status`

## Residual Tolerances

Las tolerancias residuales son design-level y no claims clínicos:

- `AL_CANONICAL_SAME_DEVICE`: `0.05 mm`
- `AL_MIXED_DEVICE`: `0.08 mm`
- `SER_CYCLO_CANONICAL`: `0.50 D`
- `SER_NONCYCLO`: `0.75 D`
- `SER_ORTHO_K_CONTAMINATED`: `1.00 D`
- `K_CANONICAL`: `0.25 D`
- `K_ORTHO_K_ON_TREATMENT`: `0.50 D`

El contrato deja hooks para heteroscedasticidad por:

- stack de dispositivo
- armonización
- cycloplegia
- operator/session
- washout / contaminación ortho-k

Eso no introduce ruido de proceso libre.

## Runtime Consequences

- el fitter y la inferencia set-valued consumen `fit_value`, no la observación cruda;
- `SER_NONCYCLO` y `SER_ORTHO_K_CONTAMINATED` no entran como SE estructural canónica;
- `AL_MIXED_DEVICE` queda marcada explícitamente;
- `K` post-ortho-k no estabilizada puede seguir visible para auditoría, pero no entra como input nativo estructural;
- el runtime expone `supported / low_confidence / blocked` por provenance.
