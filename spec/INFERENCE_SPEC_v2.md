# Myopia Digital Twin - Especificacion formal de inferencia v2

**Estado:** closure pass aceptado para inferencia v1/v2 sin cambiar el nucleo minimo.  
**Relacion con v1:** v2 preserva la politica de regímenes A/B/C/D y explicita la capa exógena de controles, exposición y memoria `E_t^(m)`.

---

## 1. Objetivo

Cerrar la semántica operativa de:

- controles `u_t`;
- exposición contextual versus tratamiento;
- memoria exógena `E_t^(m)`;
- separación entre señal terapéutica estructural y contaminación observacional.

Esto no introduce nuevos estados latentes en `x_t` y no añade ruido de proceso libre.

---

## 2. Control canónico

El control mensual sigue siendo:

\[
u_t = [u_{AT}, u_{SP}, u_{SCL}, u_{OK}, u_{ENV}]
\]

con cada componente en `[0,1]`.

Separación obligatoria:

- `u_AT`, `u_SP`, `u_SCL`, `u_OK` = canales terapéuticos;
- `u_ENV` = exposición/contexto, no terapia en el mismo sentido operativo.

`u_ENV` puede seguir entrando en `beta_C^\top u_t` porque el canon poblacional lo incluye, pero no debe tratarse como:

- episodio terapéutico equivalente al resto;
- switch terapéutico;
- claim de eficacia clínica.

---

## 3. Memoria exógena `E_t^(m)`

Para cualquier modalidad `m`, la historia de exposición puede resumirse fuera del estado canónico con:

\[
E_t^{(m)} = u_t^{(m)} + \eta_m E_{t-1}^{(m)},
\quad E_{-1}^{(m)} = 0
\]

donde:

- `E_t^(m)` es memoria exógena auditable;
- `eta_m in [0,1]` es configurable por modalidad;
- el runtime reporta `memory_value = E_t^(m)` al final de la historia reproducida;
- meses con `u_t^(m)=0` hacen decaer `E_t^(m)` por `eta_m`; no se congela durante washout;
- `E_t^(m)` no pertenece a `x_t` y no debe promocionarse a nuevo estado latente.

Lectura correcta:

- sirve para resumir persistencia operacional de exposición;
- sirve para escenarios de interrupción, washout y cessation/rebound;
- no equivale por sí mismo a una afirmación causal.

---

## 4. Estados operativos de episodio

Para modalidades terapéuticas, la capa de control debe distinguir:

- `start`
- `continuation`
- `switch`
- `interruption`
- `discontinuation`
- `partial_adherence` como estado de adherencia explícito

Reglas:

- `switch` requiere cambio entre modalidades terapéuticas activas;
- `u_ENV` no cuenta como switch terapéutico;
- `partial_adherence` no crea un nuevo estado dinámico; solo anota la exposición efectiva del paso.

---

## 5. Ortho-k: separación obligatoria

`u_OK` conserva dos lecturas simultáneas:

1. canal estructural en `beta_C`;
2. canal directo óptico/corneal en `beta_N`.

Además, ortho-k puede activar:

- canal estructural activo y contaminación observacional al mismo tiempo;
- contaminación observacional en SER durante tratamiento;
- contaminación observacional durante washout incompleto;
- escenarios de cessation/rebound como hooks exógenos.

Eso no autoriza afirmar causalidad clínica fuerte.

---

## 6. Política de inferencia y observación

La inferencia debe mantener separadas tres capas:

1. **tratamiento / control**
   - lo que proyecta `u_t` sobre el modelo;
2. **exposición / contexto**
   - por ejemplo `u_ENV`, no equivalente a terapia;
3. **contaminación observacional**
   - por ejemplo ortho-k on-treatment o washout incompleto sobre SER/K.

No está permitido absorber contaminación observacional dentro de:

- `xi`,
- `beta_C`,
- ruido de proceso libre,
- un residual no auditable.

---

## 7. No-go zones v2

- no añadir ML;
- no añadir GP ni ruido de proceso libre;
- no convertir `E_t^(m)` en estado latente de `x_t`;
- no tratar `u_ENV` como terapia equivalente al resto;
- no convertir hooks de cessation/rebound en claims causales afirmados.
