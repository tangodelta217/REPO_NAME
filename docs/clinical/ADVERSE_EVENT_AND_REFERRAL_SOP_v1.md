# Adverse Event And Referral SOP v1

## Objetivo

Estandarizar la captura de eventos adversos del piloto sin PHI y con routing operativo auditable.

Contrato asociado:

- `data/schemas/pilot_adverse_event.schema.json`

## Identificadores permitidos

- `study_subject_id`
- `site_id`
- `event_id`
- `related_visit_id`

No registrar:

- nombre;
- fecha de nacimiento;
- dirección;
- teléfono;
- texto libre con PHI.

## Campos obligatorios

- `event_date`
- `event_type`
- `severity`
- `serious_event`
- `suspected_related_to`
- `action_taken`
- `referral_required`
- `outcome_status`
- `narrative_deidentified`

## Event types operativos

- `corneal_staining`
- `keratitis`
- `conjunctivitis`
- `allergic_reaction`
- `dry_eye`
- `pain`
- `reduced_vision`
- `photophobia`
- `headache`
- `dilation_reaction`
- `other`

## Referral rule

### `referral_required = true`

Usar cuando el flujo del sitio exige escalado clínico fuera del circuito rutinario de captura:

- `severity = severe`
- `serious_event = true`
- `action_taken = referred_site_clinician`
- `action_taken = referred_emergency`

### `referral_required = false`

Usar cuando el evento queda contenido dentro del seguimiento operativo ordinario del sitio.

## Narrativa deidentificada

`narrative_deidentified` debe describir:

- qué ocurrió;
- temporalidad;
- acción operativa tomada;
- estado de resolución;

sin incluir PHI.

## Relación con el motor

Este SOP no cambia:

- fitter;
- ecuaciones;
- ranking contrafactual.

Su función es dejar un rastro auditable para exclusión, revisión o referral del piloto.
