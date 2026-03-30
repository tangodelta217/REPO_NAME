# Paper2 Threshold Governance v1

## Purpose

Este documento enlaza el dossier científico de thresholds con el harness existente de aceptación de Paper 2.

No cambia:

- el modelo;
- la semántica del harness;
- la política `missing_threshold_is_blocking`.

## Governing Artifacts

- `config/paper2_acceptance_v1.json`
- `docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md`
- `docs/research/PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv`
- `docs/implementation/PAPER2_ACCEPTANCE_v1.md`

## Runtime Boundary

El runtime de aceptación sigue consumiendo:

- `experiment_config`
- `threshold_policy`
- `thresholds[metric].min|max`
- `snapshot`

Los campos adicionales de gobernanza en el config:

- `display_name`
- `established_evidence`
- `working_hypothesis`
- `design_choice`
- `speculation`
- `why_blocked`
- `what_pilot_data_would_unlock`

son metadata documental. No alteran la evaluación computacional.

## Scientific Boundary

Mientras los thresholds numéricos sigan `null`:

- el harness debe seguir devolviendo `blocked`;
- los snapshots siguen siendo solo control de drift computacional;
- no debe presentarse Paper 2 como aceptado científicamente.

## Update Policy

Para pasar una métrica de `null` a un valor numérico se requiere:

1. evidencia explícita del piloto real o justificación científica equivalente ya aceptada en repo;
2. actualización coordinada de:
   - `config/paper2_acceptance_v1.json`
   - `docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md`
   - `docs/research/PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv`
3. explicación de `why_blocked` resuelta y de `what_pilot_data_would_unlock` satisfecha;
4. tests verdes del harness y de gobernanza.

## Non-goals

- no se fijan números provisionales;
- no se reinterpretan thresholds `null` como soft pass;
- no se sustituye revisión científica por snapshots.
