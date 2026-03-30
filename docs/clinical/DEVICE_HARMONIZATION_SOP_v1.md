# Device Harmonization SOP v1

## Objetivo

Definir cuándo una visita debe marcarse como:

- `mixed_device_session`
- `software_changed_since_previous_visit`
- `device_harmonization_required`

sin tocar el motor matemático.

## Datos mínimos por dispositivo

Toda visita debe registrar, por modalidad usada:

- `manufacturer`
- `model`
- `software_version`
- `site_device_id`
- `operator_code`
- `measurement_order`
- `time_of_day_local`
- `harmonization_status`

## Regla de mixed-device

Usar `device_session_context.mixed_device_with_previous_visits = true` cuando, respecto a la serie previa del mismo sujeto o del mismo flujo operativo del sitio, cambie el stack de dispositivo para una modalidad relevante.

Lectura correcta:

- no significa que la visita sea inválida;
- sí significa que la visita requiere revisión de harmonización antes de mezclarla ciegamente con visitas previas.

### Harmonization status por dispositivo

- `canonical_same_stack`: mismo stack operativo aceptado.
- `harmonized_cross_stack`: stack distinto pero reconocido y trazado.
- `mixed_unharmonized`: stack distinto sin cierre operativo suficiente.
- `unknown`: provenance insuficiente.

## Regla de software-changed

Usar `device_session_context.software_changed_since_previous_visit = true` cuando cambie la versión de software o firmware operativo relevante para una modalidad.

Regla:

- si el software cambia, la versión exacta debe quedar capturada en `software_version`;
- si el software cambió y no hay versionado explícito, la visita queda bloqueada para uso model-conditioned.

## QC operativo

### Bloqueante

- falta `software_version`;
- falta `measurement_order`;
- falta `time_of_day_local`;
- falta `operator_code`;
- `mixed_unharmonized`.

### No bloqueante por sí solo

- `mixed_device_with_previous_visits = true` con `harmonized_cross_stack`;
- `software_changed_since_previous_visit = true` con versionado completo y revisión disponible.

## Consecuencia para el modelo

Estas reglas no cambian el fitter ni las ecuaciones.

Su único efecto es decidir:

- si una visita puede entrar como input clínico canónico;
- o si debe quedar etiquetada como warning / block por provenance instrumental.
