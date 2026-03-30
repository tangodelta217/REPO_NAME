# Ortho-K Washout And Stabilization Rule v1

## Objetivo

Cerrar de forma operativa dos conceptos que el protocolo del piloto debe registrar sin alterar el núcleo matemático:

- `ortho_k_optical_contamination`
- `washout_incomplete`

## Regla de captura

Toda visita debe declarar en `treatment_context.ortho_k_status`:

- `current_or_recent_use`
- `washout_status`
- `washout_hours`
- `optical_contamination_status`

## Interpretación operativa

### `washout_status`

- `not_applicable`: no aplica orto-k reciente.
- `complete`: el sitio declara cierre operativo suficiente para lectura canónica.
- `incomplete`: el sitio declara que el washout no está cerrado.
- `unknown`: no hay cierre operativo suficiente.

No se fija aquí un umbral horario universal nuevo. El paquete operativo solo exige que el sitio capture el estado categórico y las horas observadas cuando existan.

### `optical_contamination_status`

- `none`: no se sospecha contaminación óptica directa.
- `possible`: existe sospecha razonable.
- `present`: la visita debe leerse como ópticamente contaminada.
- `unknown`: no se puede cerrar la clasificación.

## Reglas QC

### Bloqueante para uso model-conditioned canónico

- `washout_status = incomplete`
- `optical_contamination_status = possible`
- `optical_contamination_status = present`
- `current_or_recent_use = true` con `refraction_class = canonical` y `washout_status != complete`

### Serialización obligatoria

Cuando aplique, `quality_flags` debe incluir:

- `washout_incomplete`
- `ortho_k_optical_contamination`

## Lectura correcta

- estas reglas no afirman un nuevo mecanismo biológico;
- solo protegen la separación ya congelada entre cambio refractivo directo y cambio estructural;
- cualquier visita bloqueada por estas reglas puede seguir almacenándose para auditoría, pero no debe presentarse como input canónico para fitting o comparación contrafactual canónica.
