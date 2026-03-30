# Legacy Quarantine Plan v1

## Purpose

Este plan reduce la tension arquitectonica residual entre el runtime cientifico v1 y el bootstrap legacy todavia presente en el repositorio.

La meta no es borrar legacy ni reescribir su comportamiento. La meta es:

- dejar v1 como API publica por defecto;
- mover legacy a una zona de compatibilidad explicita;
- impedir imports accidentales de bootstrap en rutas certificables v1;
- preservar compatibilidad historica mientras legacy siga en repo.

## Scope

La cuarentena cubre solo superficie de API, imports y trazabilidad operativa.

No cambia:

- ecuaciones del modelo;
- priors numericos congelados;
- semantica del fitter v1;
- comportamiento funcional del bootstrap legacy.

## Canonical Namespace Split

### Public v1 by default

Los namespaces publicos por defecto para flujos v1 y pre-pilot son:

- `myopia_twin.model`
- `myopia_twin.inference`
- `myopia_twin.population`
- `myopia_twin.io`
- `myopia_twin.report`
- `myopia_twin.experiments`
- `myopia_twin.synthetic`
- `myopia_twin.cli`
- `myopia_twin.config`

Estos namespaces quedan declarados como `V1_PUBLIC_NAMESPACES` en `src/myopia_twin/__init__.py`.

### Compatibility only

Legacy queda explicitamente reubicado en:

- `myopia_twin.compat.legacy.model`
- `myopia_twin.compat.legacy.inference`
- `myopia_twin.compat.legacy.simulation`

Estos namespaces no forman parte del sello v1. Existen solo para compatibilidad historica controlada.

## Direct Legacy Imports

Los imports directos siguientes quedan deprecados:

- `myopia_twin.model.state`
- `myopia_twin.model.dynamics`
- `myopia_twin.model.observation`
- `myopia_twin.inference.fit_individual`
- `myopia_twin.simulation.simulate`

La politica es:

- siguen funcionando;
- emiten `DeprecationWarning`;
- apuntan al namespace `myopia_twin.compat.legacy.*`;
- no cuentan como evidencia de certificacion v1.

## Audit Harness

El aislamiento se audita con:

- `make audit-v1-imports`
- `tests/test_no_legacy_imports_in_v1_paths.py`
- `tests/test_legacy_compat_imports.py`

Regla operativa:

- rutas v1 no pueden importar bootstrap legacy ni `myopia_twin.compat.legacy`;
- solo los modulos legacy originales y la capa `compat.legacy` pueden referenciar bootstrap legacy.

## Relation To Existing Certification

Esta cuarentena complementa, pero no sustituye:

- `docs/implementation/V1_CERTIFICATION_MATRIX.md`
- `docs/implementation/TAG_DECISION_v0.1.0-rc1.md`
- `docs/implementation/CONSISTENCY_AUDIT.md`

La certificacion v1 sigue separada de:

- suite legacy;
- thresholds cuantitativos Paper 2 todavia `blocked`.

## Residual Known Tension

Incluso tras la cuarentena:

- legacy sigue presente en el arbol y sigue siendo importable de forma explicita;
- `myopia_twin.treatment.ontology` sigue sirviendo sobre todo al bootstrap legacy;
- pasar `pytest` completo no equivale a borrar la deuda legacy, solo a tenerla aislada y auditada.
