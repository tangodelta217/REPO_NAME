# Control And Exposure Policy

## Scope

Esta policy cierra la semántica operativa de controles y memoria exógena sin tocar el núcleo mínimo `[L, C, N]`.

## Canon

- `u_t = [u_AT, u_SP, u_SCL, u_OK, u_ENV]`
- `beta_C` es firma relativa
- `beta_N` es canal directo ortho-k
- `E_t^(m)` puede existir como memoria exógena
- `E_t^(m)` no es un estado latente del sistema dinámico

## Required Separation

### Therapy-like controls

- `u_AT`
- `u_SP`
- `u_SCL`
- `u_OK`

Estas modalidades:

- cuentan para historia terapéutica;
- pueden entrar en `switch`;
- pueden participar en escenarios de continuación, interrupción y discontinuación.

### Contextual exposure

- `u_ENV`

`u_ENV`:

- no se trata como terapia equivalente;
- no cuenta como `switch` terapéutico;
- no debe leerse como claim de eficacia clínica;
- puede seguir proyectándose al canal estructural del operating point porque el canon poblacional lo incluye.

## Exogenous Memory

La memoria exógena por modalidad se implementa como:

`E_t^(m) = u_t^(m) + eta_m * E_(t-1)^(m)`

con:

- `eta_m` configurable en `[0,1]`;
- `E_(-1)^(m) = 0`;
- `memory_value` reportado por runtime = `E_t^(m)` terminal tras reproducir la historia completa;
- si `u_t^(m)=0`, la memoria decae por `eta_m`; el washout no la congela;
- uso permitido para resumen auditado de historia;
- uso permitido para hooks de washout, cessation y rebound scenario;
- uso no permitido como sustituto de causalidad.

## Episode States

La capa operativa distingue:

- `start`
- `continuation`
- `switch`
- `interruption`
- `discontinuation`

y además un eje explícito de adherencia:

- `none`
- `partial`
- `full`
- `unknown`

`partial_adherence` debe quedar trazable y no colarse como exposición plena.

## Ortho-k Specific Policy

Ortho-k puede dejar simultáneamente:

- `structural_channel_active = true`
- `direct_optical_channel_active = true`
- `observation_contamination_active = true`

Eso es intencional.

Interpretación obligatoria:

- ortho-k on-treatment puede dejar a la vez memoria activa, canal estructural activo y observación contaminada;
- un canal estructural activo no limpia automáticamente la observación SER;
- la contaminación observacional puede seguir activa en tratamiento o washout;
- cualquier hook de rebound/cessation sigue siendo model-conditioned, no causalidad afirmada.

## What This Layer Is For

- resumir historia de exposición;
- marcar switches y discontinuaciones;
- distinguir terapia de contexto;
- disparar flags auditables de contaminación observacional;
- preparar escenarios de cessation/rebound sin tocar el estado canónico.

## What This Layer Is Not For

- introducir nuevos latentes;
- meter ML o ruido libre;
- declarar eficacia clínica;
- transformar `u_ENV` en tratamiento equivalente;
- resolver confusión causal por sí sola.
