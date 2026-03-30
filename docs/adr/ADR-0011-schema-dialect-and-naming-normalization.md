# ADR-0011 - policy bilingue de dialectos schema y normalizacion de nombres

**Estado:** aceptado  
**Fecha:** 2026-03-23

## Contexto

Tras la cuarentena de legacy, quedaron tres tensiones contractuales menores pero reales:

- los schemas del repo usan una mezcla de `draft/2020-12` y `draft-07`;
- varios contratos visibles exponen nombres runtime que no coinciden con el canon matematico;
- `environment` estaba capturado solo como metadata parcial y no como passthrough auditable end-to-end.

El objetivo de esta ADR no es tocar el modelo, sino cerrar la consistencia pre-piloto del bundle contractual.

## Decision

Se adoptan cuatro reglas:

1. **Policy bilingue de dialectos**  
   No se fuerza una unificacion inmediata de dialectos.  
   `patient_longitudinal` permanece en `draft/2020-12`.  
   `pilot_visit`, `fit_result` y `counterfactual_report` permanecen en `draft-07` por compatibilidad del runtime y de los harnesses actuales.

2. **Dialecto explicitado dentro de cada schema**  
   Cada schema debe declarar una politica machine-readable de dialecto con version comun y rol esperado.

3. **Nombre canonico primario en contratos v1**  
   En reportes v1 se usa el nombre canonico cuando ya esta fijado por `spec/`, y los nombres legacy pasan a `deprecated_aliases`.

4. **Environment context como passthrough auditado**  
   `environment_context` se captura, normaliza y devuelve en salida sin operacionalizar `u_ENV` ni alterar el modelo.

## Consequences

### Positivas

- evita confundir compatibilidad tecnica con drift cientifico;
- reduce deuda de nomenclatura en la superficie publica;
- hace auditable el canal ambiente sin sobreprometer efecto modelado;
- deja una politica machine-readable que puede testearse.

### Costes

- el repo sigue conviviendo con dos dialectos JSON Schema;
- algunos nombres internos Python permanecen legacy por estabilidad de runtime;
- los consumidores de reportes deben aceptar nombres canonicos con aliases de compatibilidad.

## No-go claims derivados

Esta ADR no autoriza:

- reinterpretar `environment_context` como variable ya operacionalizada en `u_ENV`;
- introducir efectos estructurales nuevos por metadata ambiental;
- deducir que `draft/2020-12` y `draft-07` son semanticamente equivalentes fuera de la politica documentada;
- presentar aliases legacy como una segunda ontologia cientifica valida.

## Archivos afectados

- `docs/implementation/NAMING_AND_ALIAS_POLICY_v1.md`
- `config/field_aliases_v1.json`
- `data/schemas/patient_longitudinal.schema.json`
- `data/schemas/pilot_visit.schema.json`
- `data/schemas/fit_result.schema.json`
- `data/schemas/counterfactual_report.schema.json`
- `src/myopia_twin/io/patient_loader.py`
- `src/myopia_twin/report/fit_report.py`
- `src/myopia_twin/report/counterfactual_report.py`
