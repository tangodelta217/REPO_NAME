# ADR-0004 — Núcleo dinámico mínimo publicable: 3 estados canónicos + reducción para inferencia escasa

## Status
Accepted

## Context

La formulación bootstrap inicial del repositorio usa 4 estados latentes (`L, N, G, C`). Esa formulación fue útil para arrancar simulación y sintaxis del dominio, pero es excesiva para el régimen de datos que el proyecto declara como principal: visitas clínicas escasas, seguimiento semestral/anual, y ausencia garantizada de biomarcadores rápidos en cada visita.

El problema matemático central es de **subidentificación**: con refracción y, en el mejor caso, AL en 2–4 visitas por año, no es robusto separar simultáneamente un estado de propensión estructural libre (`G_t`) y un estado rápido libre (`C_t`) sin congelar una parte relevante de la dinámica.

## Decision

Se adopta como núcleo canónico publicable el siguiente sistema por ojo:

\[
 x_t = [L_t, C_t, N_t]^\top
\]

con:

- `L_t`: longitud axial [mm]
- `C_t`: señal inhibitoria rápida efectiva sobre el crecimiento [mm/mes]
- `N_t`: componente refractivo no axial [D]

La propensión estructural excesiva deja de modelarse como estado libre y pasa a un **drive paramétrico lento**:

\[
\mu_t = \mu_0 \exp(-\lambda_\mu (a_t-a_0))
\]

Para inferencia con visitas escasas se adopta además una **reducción cuasi-estacionaria** del estado rápido:

\[
C_t \approx q_{\mathrm{eff}}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t
\]

que induce una dinámica efectiva sobre el error estructural:

\[
e_{t+1} = (1-\Delta q_{\mathrm{eff}})e_t + \Delta(\mu_t - \xi\,\beta_C^\top u_t)
\]

con \(e_t=L_t-L_{em}(a_t)\).

## Consequences

1. La capa canónica para Paper 1 y Paper 2 queda fijada en **3 estados**.
2. La capa de inferencia clínica temprana queda fijada en un **modelo reducido de 2 estados efectivos** (`e_t`, `N_t`) o, equivalentemente, `L_t` con cierre cuasi-estacionario de `C_t`.
3. `C_0` no se estima libremente en el MVP; se fija al cuasi-equilibrio condicionado en baseline.
4. La heterogeneidad terapéutica individual se resume, como máximo, en un escalar de responsividad `\xi` a nivel niño.
5. Orto-k debe conservar un **canal óptico directo** en la observación refractiva; no se permite absorberlo íntegramente en el canal estructural.
6. El código bootstrap previo de 4 estados se conserva como referencia exploratoria, pero deja de ser el núcleo recomendado para claims científicos.

## Non-goals

- No se adopta un filtro Bayesiano ni un ruido de proceso arbitrario en el núcleo.
- No se modelan biomarcadores rápidos (coroides, retina periférica, biomecánica) como estados libres en v1.
- No se introduce acoplamiento dinámico bilateral libre; la bilateralidad entra vía parámetros compartidos a nivel niño.

## Acceptance criteria

- Toda nueva implementación base debe mapear explícitamente a `[L, C, N]` o a su reducción cuasi-estacionaria.
- Toda reclamación de identificabilidad individual debe declarar el régimen de datos (`SE`, `SE+K`, `SE+AL`, `SE+AL+tratamientos`).
- Ningún experimento de Paper 1/2 podrá usar el estado `G_t` como latente libre sin marcarlo como variante exploratoria.
