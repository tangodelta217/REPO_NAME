# VVUQ And Release Gates v1

## Purpose

Este documento describe qué parte de la trazabilidad científica y de los criterios de acceptance ya pasó de texto a artefacto ejecutable en el repo.

Artefactos machine-readable nuevos:

- `data/priors/frozen_population_v1_provenance.json`
- `data/contracts/release_gate_registry_v1.json`
- `src/myopia_twin/governance/prior_traceability.py`
- `src/myopia_twin/governance/release_gates.py`

El objetivo no es introducir validación clínica ni recalibración poblacional. El objetivo es que el runtime pueda consultar:

- de dónde sale cada prior congelado;
- bajo qué clase epistemológica debe leerse;
- qué estados públicos permiten o bloquean reporting y ranking individual;
- qué condiciones mínimas hacen liberable un artefacto de Paper 2.

## Truth Hierarchy

### Evidence Established

- El core v1 permanece determinista y no recibe ruido de proceso libre.
- `AL` es el endpoint estructural primario y `SER/SE` la salida clínica secundaria.
- La observación necesita provenance y puede bloquear uso estructural canónico.
- La inferencia correcta bajo no unicidad puede ser set-valued y con abstención.

### Working Hypothesis

- Las bibliotecas de sensibilidad y parte del freeze poblacional son scaffolding útil para replay sintético, falsificación y benchmarking.
- La capa de release de Paper 2 puede gobernarse con contracts y manifests congelados antes de cualquier threshold clínico validado.

### Design Decision

- El repo expone una manifestación machine-readable separada para provenance de priors y otra para release gates.
- Los estados públicos `supported / low_confidence / unsupported_for_individual_fit / data_quality_blocked` quedan gobernados por `data/contracts/release_gate_registry_v1.json`.
- La elegibilidad de ranking individual sigue una política estricta de soporte, no un threshold clínico de eficacia.
- `legacy_flat_fallback` queda explícitamente no elegible para release de Paper 2.

### Speculation

- Transporte clínico externo de estos gates fuera del repo.
- Uso de estos artefactos como sustituto de validación externa o clínica.
- Congelar thresholds cuantitativos de release como si ya fueran universales.

## Prior Traceability Runtime

`src/myopia_twin/governance/prior_traceability.py` expone helpers para:

- resolver el manifiesto canónico de provenance;
- cargar entradas tipadas por parámetro;
- consultar `units`, `truth_status`, `why_frozen_now`, `uncertainty_note` y su fuente.

La fuente canónica nueva es:

- `data/priors/frozen_population_v1_provenance.json`

Compatibilidad explícita:

- `data/priors/frozen_population_v1.provenance.json`

La versión con underscore es la verdad canónica nueva para runtime. El archivo legacy con punto sigue presente solo como alias de compatibilidad para tests y referencias anteriores.

## Release Gate Runtime

`src/myopia_twin/governance/release_gates.py` expone helpers para:

- decidir si un motivo bloqueado es `data_quality_blocked`;
- decidir si un régimen soporta ranking individual;
- decidir el estado público final del fit y del output contrafactual;
- consultar campos obligatorios de provenance por scope;
- consultar requisitos de release de artefactos de Paper 2.

El registry canónico es:

- `data/contracts/release_gate_registry_v1.json`

## Governed Public Statuses

Los estados públicos gobernados son:

- `supported`
- `low_confidence`
- `unsupported_for_individual_fit`
- `data_quality_blocked`

Interpretación operativa:

- `supported`: el caso tiene soporte suficiente para exponerse sin bypass de set-valued support ni robust decision.
- `low_confidence`: el output puede existir, pero no debe interpretarse como ranking individual plenamente soportado.
- `unsupported_for_individual_fit`: el régimen o la estructura observacional no soportan fit estructural individual.
- `data_quality_blocked`: la provenance o la calidad observacional bloquean uso estructural canónico.

## Individual Ranking Gate

El ranking individual sigue siendo una decisión de governance del repo, no evidencia clínica.

Requisitos machine-readable actuales:

- `final_status == supported`
- `fit_support_status == supported`
- `set_valued_support_status == supported`
- `robust_counterfactual_status == evaluable`
- `ranking_basis == axial_length_primary`
- régimen no perteneciente a `A/B`

No se congela aquí ningún threshold clínico de superioridad. Esa ausencia es intencional.

## Paper 2 Artifact Release Gate

El registry ahora congela como reglas ejecutables:

- `release_contract_version = paper2-release-v1`
- `required_acceptance_snapshot_contract_version = paper2-acceptance-snapshot-v1`
- warning obligatorio `research_use_only_unapproved_pending_governance_not_validated_for_care`
- bundle slots requeridos `analysis_bundle`, `ranking_bundle`, `synthetic_recovery_bundle`
- `legacy_flat_fallback_release_eligible = false`

`src/myopia_twin/paper2/release_builder.py` consulta estas reglas en runtime para validar:

- snapshot de acceptance;
- threshold note;
- elegibilidad del collection layout para release.

## Mandatory Provenance Fields

El registry también define campos mínimos obligatorios para:

- `prior_traceability_entry`
- `fit_output`
- `counterfactual_output`
- `paper2_release`

Estos campos no vuelven clínico al artefacto. Solo impiden liberar outputs sin trazabilidad mínima.

## Design Choices That Remain Explicitly Provisional

- El gate de ranking individual es una `design_choice`, no validación clínica.
- El estado de thresholds de Paper 2 sigue siendo `provisional_design_decision_until_governance_freeze`.
- La taxonomía actual de blockers de data quality es operativa y versionada por repo.

## Boundary

Esta capa no autoriza:

- reinterpretar `beta_C` como eficacia clínica absoluta;
- tratar `supported` como validación clínica;
- liberar Paper 2 como evidencia para cuidado;
- reemplazar validación externa con synthetic QA o con governance interna.
