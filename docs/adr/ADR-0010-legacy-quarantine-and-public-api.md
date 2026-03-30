# ADR-0010 - cuarentena de legacy y API publica v1

**Estado:** aceptado  
**Fecha:** 2026-03-23

## Contexto

Tras la certificacion `v1-only` para `v0.1.0-rc1` interno, el repositorio seguia conservando una tension arquitectonica reconocida:

- el bootstrap legacy seguia presente;
- seguia siendo importable por rutas historicas;
- seguia teniendo tests propios;
- su mera presencia podia inducir imports accidentales en flujos v1 y pre-pilot.

`docs/implementation/CONSISTENCY_AUDIT.md` identifico esa convivencia como el principal riesgo arquitectonico residual.

## Decision

Se adopta una cuarentena explicita con cuatro reglas:

1. **API publica por defecto = v1**  
   `src/myopia_twin/__init__.py` expone solo namespaces v1 como superficie publica por defecto.

2. **Legacy vive bajo compatibilidad explicita**  
   El namespace sancionado para compatibilidad bootstrap pasa a ser `myopia_twin.compat.legacy`.

3. **Imports directos legacy quedan deprecados**  
   Las rutas historicas:
   `myopia_twin.model.state`,
   `myopia_twin.model.dynamics`,
   `myopia_twin.model.observation`,
   `myopia_twin.inference.fit_individual` y
   `myopia_twin.simulation.simulate`
   siguen funcionando, pero emiten `DeprecationWarning`.

4. **La certificacion v1 audita aislamiento, no eliminacion**  
   Legacy no se elimina del repo. Se mantiene fuera del sello v1 y se audita con un chequeo dedicado de imports.

## Consequences

### Positivas

- reduce imports accidentales desde bootstrap en rutas canonicas;
- hace explicita la frontera entre runtime cientifico v1 y compatibilidad historica;
- mantiene compatibilidad sin permitir que legacy se confunda con API publica recomendada;
- deja evidencia mecanica de aislamiento en tests y en `make audit-v1-imports`.

### Costes

- la deuda legacy no desaparece; solo queda encapsulada;
- el repo sigue conteniendo dos dialectos operativos de runtime;
- algunos consumidores internos tendran que migrar imports hacia `myopia_twin.compat.legacy`.

## No-go claims derivados

Esta ADR no autoriza:

- reinterpretar bootstrap legacy como canon cientifico v1;
- volver a usar imports legacy dentro de rutas certificables v1;
- presentar la capa `compat.legacy` como superficie publica recomendada;
- usar la cuarentena como sustituto de una futura retirada de legacy.

## Archivos afectados

- `src/myopia_twin/__init__.py`
- `src/myopia_twin/model/__init__.py`
- `src/myopia_twin/inference/__init__.py`
- `src/myopia_twin/compat/`
- `src/myopia_twin/model/state.py`
- `src/myopia_twin/model/dynamics.py`
- `src/myopia_twin/model/observation.py`
- `src/myopia_twin/inference/fit_individual.py`
- `src/myopia_twin/simulation/simulate.py`
- `tests/test_no_legacy_imports_in_v1_paths.py`
- `tests/test_legacy_compat_imports.py`
- `docs/implementation/LEGACY_QUARANTINE_PLAN_v1.md`
