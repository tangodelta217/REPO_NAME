# Release Checklist v0.1.0-rc1

## Scope

Release candidate interno de investigación.

Este corte:

- cierra el circuito `patient_longitudinal -> fit report -> counterfactual report`;
- fija goldens reproducibles para la tubería clínica;
- mantiene el núcleo matemático, priors numéricos y política de inferencia sin cambios.

No autoriza:

- recomendaciones clínicas automatizadas;
- ranking terapéutico clínicamente asentado;
- claims fuera de uso interno de investigación.

## Release Gates

### Código y tests

- [ ] `pytest` en verde.
- [ ] `make test-v1` en verde.
- [ ] `make test-legacy` en verde.
- [ ] `tests/test_e2e_patient_to_fit_report.py` en verde.
- [ ] `tests/test_e2e_patient_to_counterfactual_report.py` en verde.
- [ ] goldens clínicos reproducibles sin drift inesperado.

### Smokes operativos

- [ ] `make smoke-fit`
- [ ] `make smoke-report`
- [ ] `make smoke-paper2`

### Contratos y documentación

- [ ] `AGENTS.md` sigue alineado con el estado del repo.
- [ ] `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md` revisado.
- [ ] `CHANGELOG.md` actualizado.
- [ ] schemas clínicos y de reporte presentes en `data/schemas/`.

### Riesgos científicos que deben quedar explícitos

- [ ] regímenes A/B siguen `unsupported_for_individual_fit`.
- [ ] flags de baja confianza se consideran parte del resultado y no metadato opcional.
- [ ] bibliotecas alternativas de `beta_C` y sensibilidad Paper 2 se consideran experimentales y off by default.
- [ ] no existe automatización de recomendación clínica ni triage terapéutico automático.

## Manual Release Walkthrough

1. Ejecutar `make test`.
2. Ejecutar `make test-v1`.
3. Ejecutar `make test-legacy`.
4. Ejecutar `make test-e2e`.
5. Ejecutar `make smoke-fit`.
6. Ejecutar `make smoke-report`.
7. Ejecutar `make smoke-paper2`.
8. Revisar drift de:
   - `tests/golden/clinical_pipeline_fit_v1.json`
   - `tests/golden/clinical_pipeline_counterfactual_v1.json`
9. Confirmar que cualquier cambio pendiente sea documental o de packaging, no científico.

## Tag Readiness Notes

`v0.1.0-rc1` es apto solo para:

- uso interno de investigación;
- pruebas de integración;
- validación operativa del pipeline.

No es apto para:

- despliegue clínico;
- automatización de recomendaciones;
- claims de eficacia comparativa.
