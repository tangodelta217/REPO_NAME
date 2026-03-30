# Canonical Pilot Freeze Policy v1

## Purpose

Definir qué significa, dentro del repo, un `canonical pilot freeze` adjudicado como objeto **mock** y reproducible.

Esta capa existe para:

- reducir interpretación humana dispersa sobre `COU_PILOT_DATA_INGESTION`;
- dar un objeto de referencia más limpio al boundary del raw translator research-only;
- mantener explícita la diferencia entre:
  - packet/site opening;
  - candidate freeze;
  - mock adjudicated freeze;
  - pilot real.

No hace ninguna de estas cosas:

- no valida un sitio real;
- no convierte un mock en freeze clínico;
- no cambia la dinámica, los priors, ni la inferencia;
- no levanta `COU_PILOT_DATA_INGESTION` fuera de `partial`.

El contrato machine-readable compañero es:

- `data/contracts/pilot_freeze_adjudication_v1.json`

## Evidence Established

- El par clínico canónico sigue siendo `AL + cycloplegic refraction`.
- Site-opening, device qualification, harmonization y starter packet ya existen como superficies gobernadas y deidentificadas.
- Un `site_opening_pass` no equivale todavía a freeze adjudicado.
- Un stack mixed-device o software-review-only puede seguir siendo útil para rehearsal, pero no es una base limpia para un mock freeze adjudicado.
- El raw translator research-only sigue siendo non-causal, bounded, y no debe depender de inferencia humana dispersa sobre qué sidecars cuelgan de un freeze “limpio”.

## Working Hypothesis

- Un objeto `adjudicated_mock_freeze` es suficiente para ensayar:
  - pilot ingestion semantics;
  - bounded research reporting;
  - multimodal translator attachment semantics;
  sin fingir cohortes reales ni cierre clínico.

## Design Decision

- El repo distingue exactamente cuatro estados:
  - `no_freeze`
  - `freeze_candidate`
  - `adjudicated_mock_freeze`
  - `blocked`
- `adjudicated_mock_freeze` exige:
  - `site_opening_pass`;
  - packet válido;
  - baseline y follow-up con contexto longitudinal mínimo;
  - cierre canónico de cicloplejía;
  - no unresolved ortho-k washout / contamination;
  - QC/provenance sin bloqueos visit-level.
- `freeze_candidate` se usa cuando la freeze surface es coherente pero todavía review-only o partial:
  - `site_opening_partial`;
  - harmonized_cross_stack;
  - qualified_after_software_review;
  - otras parcialidades operativas que no justifican bloqueo duro.
- `blocked` se usa cuando falta un cierre crítico.
- `no_freeze` se usa cuando la payload no pide entrar a revisión de freeze.

## Speculation

- Un mock freeze adjudicado no implica:
  - transportabilidad;
  - validación externa;
  - canonical freeze real ya adjudicado;
  - clinical intake certification;
  - clinical readiness.

## Adjudication Criteria

El adjudicator mock debe comprobar como mínimo:

1. `site_opening_status`
   - `site_opening_blocked` => `blocked`
   - `site_opening_partial` => como máximo `freeze_candidate`
   - `site_opening_pass` => puede seguir a revisión

2. `device_qualification_and_harmonization_sufficient`
   - same-stack qualified => compatible con `adjudicated_mock_freeze`
   - harmonized/review-only => `freeze_candidate`
   - mixed_unharmonized => `blocked`

3. `measurement_context_minimum`
   - baseline y follow-up presentes
   - mismo `site_id`
   - mismo `study_subject_id`
   - orden longitudinal coherente
   - par clínico canónico observable

4. `cycloplegia_canonicality_minimum`
   - baseline y follow-up con:
     - `refraction_class = canonical`
     - `cycloplegia_status = complete`

5. `ortho_k_recovery_washout_minimum`
   - si hay uso actual/reciente de ortho-k:
     - washout debe estar resuelto;
     - no puede quedar contaminación óptica activa;
   - si no, el freeze queda `blocked`

6. `packet_completeness`
   - starter packet válido
   - sidecars mínimos presentes para:
     - cycloplegia exception
     - ortho-k washout
     - AE linkage

7. `provenance_sufficiency`
   - las visitas no deben conservar bloqueos QC/provenance
   - los flags deben quedar serializados, no inferidos silenciosamente

## Suitability Semantics

El reporte mock debe responder suitability para:

- `pilot_ingestion`
- `bounded_research_reporting`
- `multimodal_translator_research_only_attachment`

Vocabulario congelado:

- `not_applicable`
- `blocked`
- `candidate_only`
- `mock_adjudicated_only`

Lectura correcta:

- `mock_adjudicated_only` no significa “validated”;
- significa únicamente “suficiente para el objeto mock que este repo congela”.

## Status Meaning

### `no_freeze`

No se pidió revisión de freeze.
El repo no debe sobreinterpretar ese payload como candidato ni como bloqueo.

### `freeze_candidate`

La surface es coherente y puede entrar en revisión mock, pero todavía no es un freeze limpio.
Ejemplo típico:

- site opening `partial`
- cross-stack harmonized
- software review pendiente

### `adjudicated_mock_freeze`

La surface ya es lo bastante limpia para actuar como freeze mock de referencia en el repo.

Lectura correcta:

- sirve para semántica de ingestión/reporte/traductor bounded;
- no sirve como claim de freeze clínico real.

### `blocked`

Falta un cierre crítico.
La salida correcta es bloquear, no promover a candidate ni adjudicated.

## Relationship To COU And Multimodal Gate

- `COU_PILOT_DATA_INGESTION` permanece `partial`.
- Esta policy no contradice el gate multimodal `authorized_research_only`.
- Sí le da un objeto más limpio de referencia:
  - un translator bounded puede colgar de `adjudicated_mock_freeze`;
  - no debería colgar automáticamente de `freeze_candidate`.

## Examples

El repo incluye ejemplos de:

- `freeze_candidate_example.json`
- `adjudicated_mock_freeze_example.json`
- `blocked_freeze_example.json`

Todos son sintéticos y deidentificados.
