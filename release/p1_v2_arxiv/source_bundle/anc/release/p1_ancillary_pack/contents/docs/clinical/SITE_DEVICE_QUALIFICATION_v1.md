# Site/Device Qualification v1

## Purpose

Definir una política canónica y auditable para cualificación de sitio/dispositivo y harmonización observacional de:

- `AL`
- `SER`
- `K`

sin introducir correcciones numéricas no respaldadas y sin cambiar la dinámica del core.

## Evidence Established

- El runtime canónico sigue usando tiempo discreto mensual y `AL` como endpoint estructural primario.
- La provenance observacional debe registrar `manufacturer`, `model`, `software_version`, `site_device_id`, `operator_code`, `measurement_order`, `time_of_day_local` y `harmonization_status`.
- Un cambio de stack o de software no se corrige numéricamente en ausencia de calibración local explícita.
- Cuando falta cierre documental de harmonización, el comportamiento correcto es clasificar y degradar o bloquear la canonicidad, no “corregir” la lectura.

## Working Hypothesis

- Un sitio puede documentar transiciones `harmonized_cross_stack` suficientes para mantener una lectura como `low_confidence` en vez de `blocked`.
- Un cambio de orden de medición (`AL -> SER -> K` no respetado) puede afectar comparabilidad operativa aunque no invalide automáticamente la lectura cruda.

## Design Decision

- El contrato machine-readable canónico es `data/contracts/device_harmonization_policy_v1.json`.
- La política distingue exactamente estos estados:
  - `same_device_same_software`
  - `same_device_software_changed`
  - `mixed_device_harmonized`
  - `mixed_device_unharmonized`
  - `measurement_order_shift`
  - `site_protocol_incomplete`
- `same_device_same_software` mantiene `AL/SER/K` como `supported`.
- `same_device_software_changed`, `mixed_device_harmonized` y `measurement_order_shift` degradan `AL/SER/K` a `low_confidence`.
- `mixed_device_unharmonized` bloquea `AL` y deja `SER/K` como `low_confidence` observacional; la visita sigue bloqueada para uso canónico.
- `site_protocol_incomplete` bloquea `AL/SER/K`.

## Speculation

- No existe todavía soporte en el repo para offsets de corrección por fabricante, modelo, firmware, software o secuencia de medición.
- No existe todavía un claim de equivalencia cuantitativa entre stacks heterogéneos fuera de evidencia local auditada.

## Canonical Measurement Sequence

La secuencia operativa canónica para visitas piloto queda:

1. `axial_length`
2. `refraction`
3. `keratometry`

Si la secuencia cambia y el resto de metadata está completo, la lectura queda `measurement_order_shift` y por tanto `low_confidence`, no corregida.

## What The Policy Corrects

- corrige semántica de clasificación;
- corrige interpretación de canonicidad;
- corrige gating `supported / low_confidence / blocked`.

## What The Policy Does Not Correct

- no aplica offsets;
- no recalibra entre dispositivos;
- no armoniza software por inferencia;
- no convierte mixed-device en equivalencia estructural demostrada;
- no eleva soporte clínico ni readiness de decisión clínica.

## Runtime Surfaces

- `src/myopia_twin/io/device_harmonization.py`
- `src/myopia_twin/io/qc_rules.py`
- `src/myopia_twin/observation/provenance.py`
- `src/myopia_twin/observation/operator.py`

## Qualification Artifact

El artefacto sintético mínimo de cualificación de sitio/dispositivo queda tipado por:

- `data/schemas/site_device_qualification.schema.json`
- `examples/site_device_qualification_example.json`

Este artefacto declara dispositivos cualificados, secuencia canónica y cualquier transición `harmonized_cross_stack` o `mixed_unharmonized`, pero no transporta correcciones numéricas.
