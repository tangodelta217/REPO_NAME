# Myopia Digital Twin — Especificación poblacional congelada v1

**Estado:** aceptado para Paper 2, simulación sintética y MVP de inferencia restringida.  
**Rol:** fijar la capa poblacional que permanece congelada mientras se estiman solo parámetros identificables a nivel niño.  
**Importante:** esta capa **no** debe interpretarse como una base normativa clínica universal. Es un **operating point versionado** para investigación mecanística, identifiabilidad y software auditable.

---

## 1. Separación explícita

### Evidencia establecida

- La longitud axial (AL) es la salida estructural primaria del proyecto; el equivalente esférico (SE) es observación clínica secundaria. 
- La emetropización se entiende como un sistema de feedback visual con componente rápido y componente estructural lento.
- La relación entre AL y SE es fuerte pero no invariante; por eso el modelo debe congelar una pendiente local operativa, no una identidad universal.
- Orto-k requiere un canal óptico/corneal directo para no interpretar todo cambio refractivo como cambio estructural.
- La heterogeneidad de respuesta entre tratamientos y entre niños sigue siendo material; por ello no conviene congelar en la población un vector de “eficacias verdaderas” por modalidad.

### Hipótesis de trabajo

- Para Paper 2 y el MVP, basta una variedad emetrópica de referencia suave y monotónica en edad, definida sobre 6–15 años.
- La magnitud absoluta de respuesta estructural a tratamiento debe residir en el parámetro infantil 
  \(\xi\), no en la firma poblacional \(\beta_C\).
- La firma poblacional \(\beta_C\) debe ser **relativa y adimensional**; su función es codificar estructura de control, no prometer una magnitud clínica fija.
- El componente refractivo no axial de referencia puede construirse de manera derivada para garantizar consistencia algebraica sobre la variedad emetrópica.

### Decisiones de diseño

- La capa poblacional v1 se congela con tres niveles:
  1. **curvas nominales** \(L_{em}(a), g_{em}(a), SE_{em}(a), n_{ref}(a,K)\);
  2. **caja fisiológica** para \(\theta_{child}=\{\mu_0,q_{eff},\xi\}\);
  3. **biblioteca de firmas terapéuticas** para análisis de sensibilidad.
- Se usa una curva axial emetrópica exponencial saturante por estabilidad, monotonicidad y derivada cerrada.
- Se fija una pendiente local operativa \(\gamma_L = 1.25\ \mathrm{D/mm}\) para el operating point v1.
- Se define una firma óptica directa \(\beta_N\) solo para orto-k en v1.

### Preguntas abiertas

- Qué parte de esta capa debe recalibrarse por sitio, etnia o dispositivo antes del piloto real.
- Si conviene introducir una familia de curvas \(L_{em}(a)\) por sexo o por baseline AL.
- Cuánta diferencia modal debe ponerse en \(\beta_C\) antes de tener datos longitudinales reales propios.

---

## 2. Dominio de validez v1

- **Población objetivo:** miopía axial pediátrica típica.
- **Rango de edad operativo:** 6.0–15.0 años.
- **Unidad dinámica:** un ojo.
- **Paso temporal:** \(\Delta t = 1\) mes en la malla interna discreta.
- **Uso permitido:** simulación sintética, inicialización de inferencia, perfiles de sensibilidad, contrafactuales condicionados al modelo.
- **Uso no permitido:** claims de norma clínica externa, percentiles poblacionales, o comparación definitiva entre modalidades terapéuticas.

### Cierre operativo de tiempo y unidades

- `g_em(a)` se usa en el rollout mensual y sus unidades son `mm/month`.
- `rho_C` y `rho_N` son persistencias discretas mensuales, adimensionales.
- `mu0` y `xi` tienen unidades `mm/month`.
- `q_eff` tiene unidades `1/month`.
- `n_ref(a,K)` es una referencia del componente refractivo no axial `N_t` y se expresa en `D`.
- `beta_N` es una firma adimensional de canal óptico/corneal directo; su escala refractiva la fija `kappa_N` en `D`.
- `beta_C` es relativa y adimensional; no es eficacia clínica absoluta por modalidad.

---

## 3. Curvas de referencia congeladas

## 3.1 Curva axial emetrópica

Se congela:

\[
L_{em}(a)=L_{\infty}-\left(L_{\infty}-L_6\right)e^{-r_L(a-6)}
\]

con:

- \(L_6 = 22.40\ \mathrm{mm}\)
- \(L_{\infty} = 23.60\ \mathrm{mm}\)
- \(r_L = 0.35\ \mathrm{year}^{-1}\)

### Implicación

- \(L_{em}(a)\) es creciente y acotada superiormente.
- La derivada decrece con la edad.
- La curva sirve como **variedad emetrópica operativa**, no como percentil poblacional.

## 3.2 Crecimiento axial emetrópico

La derivada analítica es:

\[
g_{em}(a)=\frac{dL_{em}}{dt}=
\frac{(L_{\infty}-L_6)r_Le^{-r_L(a-6)}}{12}
\quad [\mathrm{mm/month}]
\]

Propiedades forzadas:

- \(g_{em}(a)>0\)
- \(g'_{em}(a)<0\)

## 3.3 Referencia refractiva emetrópica

Se congela una referencia de SE sobre la variedad emetrópica:

\[
SE_{em}(a)=SE_6+s_{SE}(a-6)
\]

con:

- \(SE_6 = +0.50\ \mathrm{D}\)
- \(s_{SE} = -0.08\ \mathrm{D/year}\)

Esta curva no pretende ser una norma clínica universal; su función es fijar una salida refractiva operativa coherente con el estado estructural de referencia.

## 3.4 Componente refractivo no axial de referencia

Se define de forma derivada:

\[
n_{ref}(a,K)=\gamma_L L_{em}(a)+SE_{em}(a)+\kappa_K(K-K_{ref})
\]

con:

- \(\gamma_L = 1.25\ \mathrm{D/mm}\)
- \(K_{ref}=43.0\ \mathrm{D}\)
- \(\kappa_K = 0.05\ \mathrm{D/D}\)

Semántica operativa:

- \(n_{ref}(a,K)\) es la referencia del componente refractivo no axial \(N_t\);
- sus unidades son \(\mathrm{D}\);
- no es una velocidad, no es una eficacia terapéutica y no debe confundirse con una observación clínica directa independiente.

### Consecuencia algebraica deseada

Si el ojo está exactamente sobre la variedad emetrópica y \(K=K_{ref}\), entonces:

\[
SE(a)= -\gamma_L L_{em}(a)+n_{ref}(a,K_{ref}) = SE_{em}(a)
\]

Eso evita incoherencias entre la capa estructural y la capa observacional.

---

## 4. Parámetros poblacionales congelados

| Parámetro | Valor v1 | Unidad | Rol | Estado |
|---|---:|---|---|---|
| \(\gamma_L\) | 1.25 | D/mm | pendiente local AL→SE | diseño congelado |
| \(\rho_C\) | 0.45 | adimensional | persistencia discreta mensual del componente rápido | diseño congelado |
| \(\rho_N\) | 0.92 | adimensional | persistencia discreta mensual del componente no axial | diseño congelado |
| \(\lambda_\mu\) | 0.20 | 1/year | decaimiento del drive excesivo | diseño congelado |
| \(\kappa_N\) | 0.20 | D | escala del canal óptico directo | diseño congelado |

### Lectura correcta

- Estos valores fijan el **operating point** del sistema para simulación y ajuste restringido.
- No son estimaciones poblacionales definitivas ni un claim de transporte clínico.

---

## 5. Caja fisiológica para parámetros infantiles

Se congela la caja admisible:

| Parámetro niño | Mínimo | Nominal | Máximo | Unidad | Comentario |
|---|---:|---:|---:|---|---|
| \(\mu_0\) | 0.000 | 0.025 | 0.045 | mm/month | drive excesivo basal |
| \(q_{eff}\) | 0.02 | 0.20 | 0.60 | 1/month | ganancia efectiva del feedback |
| \(\xi\) | 0.000 | 0.010 | 0.030 | mm/month | escala infantil de respuesta estructural |

## Restricciones duras asociadas

- \(\mu_0 \ge 0\)
- \(q_{eff} > 0\)
- \(0 < q_{eff}\Delta < 1\) con \(\Delta=1\) mes para estabilidad discreta práctica
- \(\xi \ge 0\)

### Interpretación

- \(\mu_0\) es la parte del crecimiento excesivo no explicada por la variedad emetrópica.
- \(q_{eff}\) controla cuánto corrige el sistema ante desviación estructural.
- \(\xi\) es la **magnitud absoluta** de la respuesta estructural del niño a la firma relativa \(\beta_C\).

---

## 6. Firmas de tratamiento congeladas

## 6.1 Firma estructural relativa \(\beta_C\)

Se redefine \(\beta_C\) como firma **adimensional** con orden fijo:

\[
\beta_C = (\text{atropina},\ \text{gafas},\ \text{lente blanda},\ \text{orto-k},\ \text{ambiente})
\]

### Firma por defecto v1

\[
\beta_C^{default}=(1.00,\ 1.00,\ 1.00,\ 1.00,\ 0.25)
\]

### Biblioteca de sensibilidad v1

- `class_agnostic_default` = \((1.00,1.00,1.00,1.00,0.25)\)
- `weak_ranked_structural` = \((1.00,0.90,0.95,0.95,0.25)\)
- `no_environment_effect` = \((1.00,1.00,1.00,1.00,0.00)\)

### Regla de uso

En el término estructural siempre entra:

\[
\xi\,\beta_C^\top u_t
\]

con \(\xi\) en mm/month. Por tanto:

- la **población** congela solo la forma relativa;
- la **magnitud** vive en el niño.

Esta es una decisión deliberada para no esconder “eficacia clínica verdadera” dentro de la capa poblacional. `beta_C` no debe promocionarse a eficacia clínica absoluta.

## 6.2 Firma óptica directa \(\beta_N\)

Se congela:

\[
\beta_N=(0,\ 0,\ 0,\ -1,\ 0)
\]

con escala poblacional:

\[
\kappa_N = 0.20\ \mathrm{D}
\]

`beta_N` es adimensional y su función es **solo** marcar el canal óptico/corneal directo. La magnitud refractiva de ese canal la fija `kappa_N` en dioptrías. En v1 solo orto-k activa este canal.

---

## 7. Traducción exacta al modelo dinámico

El sistema canónico queda:

\[
L_{t+1}=L_t+\Delta\left(g_{em}(a_t)+\mu_t-C_t\right)
\]

\[
C_{t+1}=\rho_C C_t + (1-\rho_C)\left(q_{eff}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t\right)
\]

\[
N_{t+1}=\rho_N N_t + (1-\rho_N)n_{ref}(a_t,K_t) + \kappa_N\,\beta_N^\top u_t
\]

con:

\[
\mu_t=\mu_0e^{-\lambda_\mu(a_t-a_0)}
\]

---

## 8. Criterios de aceptación de la capa poblacional

1. `L_em(a)` debe ser monótona creciente en 6–15 años.
2. `g_em(a)` debe ser estrictamente positiva y decreciente en 6–15 años.
3. La identidad algebraica sobre la variedad emetrópica debe cumplirse:
   \(SE_{pred}(L_{em},n_{ref}) = SE_{em}\).
4. El nominal child debe quedar contenido en la caja fisiológica.
5. La firma óptica directa de orto-k debe ser no nula y de signo miope.
6. La capa debe exportarse a JSON versionado para uso reproducible en Paper 2.

---

## 9. Archivos canónicos

- `spec/POPULATION_LAYER_v1.md`
- `data/priors/frozen_population_v1.json`
- `data/priors/frozen_population_v1.provenance.json`
- `src/myopia_twin/population/frozen.py`
- `tests/test_population_layer.py`
- `docs/adr/ADR-0007-time-base-and-units-closure.md`

---

## 10. No-go claims

Mientras esta capa no haya sido recalibrada con datos reales, **no** se debe afirmar que:

- representa percentiles normativos de AL;
- cuantifica eficacia clínica comparativa definitiva entre modalidades;
- generaliza a poblaciones fuera de 6–15 años o a miopía sindrómica/patológica;
- permite inferir respuesta terapéutica individual usando solo SE sin AL.
