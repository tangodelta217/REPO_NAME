# Myopia Digital Twin - Especificacion matematica formal v2

**Estado:** closure pass aceptado para Paper 1 / Paper 2  
**Relacion con v1:** v2 es matematicamente equivalente a `spec/MATH_MODEL_v1.md`; no introduce estados nuevos ni cambia la filosofia del nucleo.  
**Objetivo:** cerrar semantica operativa para que simulador, fitter y sintetico usen exactamente la misma lectura de `mu_t`, `xi`, `a_t` y `K_t`.

---

## 1. Separacion explicita

### Evidencia establecida

- AL es el endpoint estructural primario.
- SE es una salida clinica secundaria requerida.
- Ortho-k requiere un canal optico/corneal directo en la via refractiva.

### Working hypothesis

- El estado canonico `[L_t, C_t, N_t]^T` basta para el nucleo publicable minimo.
- La heterogeneidad estructural terapeutica infantil puede resumirse en `xi`.

### Design decisions

- Tiempo discreto mensual: `Delta = 1 month`.
- Unidad computacional: un ojo.
- `a_t` se expresa en `year` y se evalua al inicio del paso mensual.
- `K_t` es exogeno; cuando falta en runtime se cierra a `K_ref`.
- `mu_t` no es un estado latente nuevo; es un drive paramatrico lento.

### Speculation

- Cualquier lectura causal o comparativa fuerte que exceda el soporte del regimen observacional.

---

## 2. Estado, controles, observaciones y unidades

### 2.1 Estado

\[
x_t =
\begin{bmatrix}
L_t \\
C_t \\
N_t
\end{bmatrix}
\]

con:

- `L_t` [mm]: longitud axial
- `C_t` [mm/month]: senal inhibitoria rapida efectiva
- `N_t` [D]: componente refractivo no axial

### 2.2 Controles

\[
u_t =
\begin{bmatrix}
u_t^{AT} \\
u_t^{SP} \\
u_t^{SCL} \\
u_t^{OK} \\
u_t^{ENV}
\end{bmatrix}
\in [0,1]^5
\]

Cada componente es exposicion efectiva mensual ya ponderada por adherencia. `u_t` es adimensional.

### 2.3 Salida clinica ideal

\[
h(x_t, w_t) =
\begin{bmatrix}
L_t \\
-\gamma_L L_t + N_t
\end{bmatrix}
\]

con:

- `gamma_L` [D/mm]
- `w_t = (a_t, K_t, m_t)` como metadata exogena

La observacion visit-level sigue siendo:

\[
y_t = M_t h(x_t, w_t) + \varepsilon_t
\]

---

## 3. Parametros y cierre dimensional

### 3.1 Poblacionales / congelados

\[
\theta_{pop} = \{
\gamma_L,\rho_C,\rho_N,\lambda_\mu,\kappa_N,
L_{em}(\cdot),g_{em}(\cdot),SE_{em}(\cdot),n_{ref}(\cdot,\cdot),
\beta_C,\beta_N
\}
\]

con:

- `gamma_L` [D/mm]
- `rho_C`, `rho_N` [dimensionless]: persistencias discretas mensuales
- `lambda_mu` [1/year]
- `kappa_N` [D]
- `L_em(a)` [mm]
- `g_em(a)` [mm/month]
- `SE_em(a)` [D]
- `n_ref(a, K)` [D]
- `beta_C` [dimensionless]
- `beta_N` [dimensionless]

### 3.2 Compartidos por nino

\[
\theta_{child} = \{\mu_0, q_{eff}, \xi\}
\]

con:

- `mu_0` [mm/month]
- `q_eff` [1/month]
- `xi` [mm/month]

### 3.3 Por ojo

\[
\theta_{eye} = \{L_0, N_0\}
\]

con:

- `L_0` [mm]
- `N_0` [D]

`C_0` no se estima libremente. Se fija a:

\[
C_0 =
q_{eff}(L_0 - L_{em}(a_0))
+
\xi \, \beta_C^\top u_0
\]

Unidades del cierre basal:

- `q_eff (L_0 - L_em(a_0))` = `[1/month] * [mm] = [mm/month]`
- `xi beta_C^T u_0` = `[mm/month] * [dimensionless] * [dimensionless] = [mm/month]`

Por tanto `C_0` queda en `[mm/month]`.

---

## 4. Estatus formal de `a_t`

`a_t` es la edad cronologica al inicio del paso interno mensual `t`.

- unidad: `year`
- rol: coordenada exogena del operating point
- no es un estado latente

### 4.1 Regla de interpolacion temporal

Si dos visitas consecutivas tienen edades `a_i` y `a_{i+1}`, el numero interno de pasos entre ellas queda congelado como:

\[
m_i = \operatorname{round}(12(a_{i+1} - a_i))
\]

con `m_i in {0,1,2,...}`.

La malla interna de ese intervalo es:

\[
a_{i,k} = a_i + \frac{k}{12},
\quad k = 0, 1, ..., m_i - 1
\]

Regla operativa:

- si `m_i < 1`, el intervalo no soporta rollout mensual canonico;
- en forward simulation ordinaria se asume `a_{i+1} >= a_i`;
- la asimilacion por `round` es una decision de diseno de runtime, no evidencia clinica.

---

## 5. Estatus formal de `K_t`

`K_t` es la queratometria exogena evaluada al inicio del paso interno mensual `t`.

- unidad: `D`
- rol: input exogeno de la referencia refractiva `n_ref(a_t, K_t)`
- no es estado latente
- no entra en la dinamica estructural de `L_t` ni en la de `C_t`

### 5.1 Regla operativa

Entre visitas, `K_t` se mantiene piecewise-constant:

\[
K_{i,k} = K_i,
\quad k = 0, 1, ..., m_i - 1
\]

si la visita `i` tiene queratometria observada.

Si la queratometria no esta disponible en el runtime para cerrar `n_ref(a_t, K_t)`, se usa:

\[
K_t = K_{ref}
\]

donde `K_ref` es la referencia congelada de la capa poblacional v1.

Esto es una decision de cierre operacional, no una afirmacion de que la queratometria real sea constante o irrelevante.

---

## 6. Ley operativa de `mu_t`

La ley de evolucion de `mu_t` queda congelada como:

\[
\mu_t = \mu_0 \exp\big(-\lambda_\mu (a_t - a_0)\big)
\]

con:

- `mu_t` [mm/month]
- `mu_0` [mm/month]
- `lambda_mu` [1/year]
- `a_t - a_0` [year]

Por consistencia dimensional:

\[
\lambda_\mu (a_t - a_0)
\]

es adimensional y la exponencial conserva `mu_t` en `[mm/month]`.

Regla operativa adicional:

- la ley se evalua en la edad de inicio del paso mensual;
- en rollout forward canonico `a_t >= a_0`;
- el runtime puede clamp-ar offsets negativos a `0` solo como guardrail numerico.

`mu_t` sigue siendo un drive lento parametrico, no un cuarto estado.

---

## 7. Dinamica discreta mensual cerrada

Con `Delta = 1 month`, la dinamica canonica queda:

\[
L_{t+1} \; [mm]
=
L_t \; [mm]
+
\Delta \; [month]
\Big(
g_{em}(a_t) \; [mm/month]
+
\mu_t \; [mm/month]
-
C_t \; [mm/month]
\Big)
\]

\[
C_{t+1} \; [mm/month]
=
\rho_C C_t
+
(1-\rho_C)
\Big(
q_{eff}(L_t - L_{em}(a_t))
+
\xi \beta_C^\top u_t
\Big)
\]

\[
N_{t+1} \; [D]
=
\rho_N N_t
+
(1-\rho_N) n_{ref}(a_t, K_t)
+
\kappa_N \beta_N^\top u_t
\]

Chequeo dimensional de cada termino:

- `q_eff (L_t - L_em(a_t))` = `[1/month] * [mm] = [mm/month]`
- `xi beta_C^T u_t` = `[mm/month]`
- `kappa_N beta_N^T u_t` = `[D]`

---

## 8. Restricciones duras

\[
L_t > 0,\quad
\mu_0 \ge 0,\quad
q_{eff} > 0,\quad
\xi \ge 0,\quad
0 < \rho_C,\rho_N < 1
\]

y en todo rollout estructural usado para fitting:

\[
g_{em}(a_t) + \mu_t - C_t \ge 0
\]

Ademas:

- `beta_C` es relativa y adimensional;
- `beta_N` preserva el canal optico/corneal directo de ortho-k;
- no se agregan estados latentes nuevos en v2.

---

## 9. Consecuencias operativas para codigo

1. Simulador, fitter y sintetico deben compartir la misma malla interna mensual.
2. `a_t` debe calcularse siempre con la misma regla de asimilacion mensual.
3. `K_t` debe resolverse siempre como input exogeno observado o, si falta, como `K_ref`.
4. `xi` debe seguir interpretandose como magnitud estructural absoluta infantil y no como eficacia clinica universal.
5. Las decisiones de cierre temporal y observacional son decisiones de diseno auditables, no evidencia clinica.

---

## 10. No-go claims

Mientras este cierre siga vigente, no debe afirmarse que:

- `beta_C` cuantifica eficacia clinica absoluta;
- `K_t` modifica directamente la dinamica estructural de `L_t`;
- `mu_t` es un biomarcador observado o un nuevo estado latente;
- la asimilacion mensual de edades demuestra causalidad o validez clinica externa.
