# Changelog

## v0.1.0-rc1

### Added

- Tubería clínica reproducible desde `patient_longitudinal.schema.json` hasta:
  - fit restringido C/D;
  - reportes JSON/Markdown;
  - comparador contrafactual model-conditioned.
- Contratos canónicos de salida:
  - `fit-result-v1`
  - `counterfactual-report-v1`
- Harness Paper 2 reproducible con acceptance config y regression snapshot.
- Capa de provenance machine-readable para la población congelada v1.
- Paquete operativo del piloto clínico:
  - schemas de visita, eventos adversos y metadata de dispositivo;
  - reglas QC auditables;
  - CRF y SOPs clínicos.
- Goldens reproducibles del pipeline clínico:
  - `tests/golden/clinical_pipeline_fit_v1.json`
  - `tests/golden/clinical_pipeline_counterfactual_v1.json`
- `Makefile` con targets de test y smoke para integración interna.

### Clarified

- `beta_C` permanece relativa/adimensional y no representa eficacia clínica absoluta.
- `beta_N` conserva el canal óptico directo de orto-k.
- La base temporal operativa del core es mensual.
- Los warnings y flags de baja confianza forman parte integral del output.

### Not Included

- No nuevas capacidades científicas.
- No cambios al núcleo matemático.
- No cambios a ecuaciones.
- No cambios a priors numéricos congelados.
- No automatización de recomendación clínica.
