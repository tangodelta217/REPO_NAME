# Myopia Digital Twin — Especificación matemática formal v1

**Estado:** aceptado como núcleo matemático para Paper 1 / Paper 2  
**Relación con v0:** esta especificación reemplaza el núcleo bootstrap de 4 estados como formulación recomendada para claims científicos.  
**Dependencia normativa:** la capa poblacional exacta queda fijada en `spec/POPULATION_LAYER_v1.md`.

---

## 1. Separación explícita

### Evidencia establecida

- El problema clínico estructural prioritario es la elongación axial.
- AL y SE son las salidas clínicas mínimas del modelo; AL es la salida estructural primaria.
- El control del crecimiento ocular se interpreta como un sistema de feedback visual, con una capa rápida y otra estructural lenta.
- En orto-k existe una modificación óptica/corneal que no puede equipararse automáticamente a freno estructural.
- La heterogeneidad terapéutica desaconseja fijar “eficacias verdaderas” por modalidad dentro de la población v1.

### Hipótesis de trabajo

- Una formulación de 3 estados por ojo basta para capturar la dinámica publicable mínima.
- El componente rápido puede reducirse cuasi-estacionariamente cuando el intervalo entre visitas es largo respecto a su tiempo característico.
- La heterogeneidad individual relevante para tratamiento puede resumirse, en primera aproximación, con un único escalar infantil de magnitud de respuesta estructural.

### Decisiones de diseño

- Tiempo discreto mensual: \(\Delta = 1\) mes.
- Unidad computacional: un ojo.
- Parámetros compartidos a nivel niño; estados iniciales específicos por ojo.
- Sin ruido de proceso en la dinámica base.
- \(\rho_C\) y \(\rho_N\) se interpretan como persistencias **discretas mensuales** y, por tanto, son adimensionales.
- La firma poblacional de tratamiento estructural \(\beta_C\) es **adimensional y relativa**.
- \(\beta_C\) no debe interpretarse como eficacia clínica absoluta por modalidad.
- La magnitud absoluta de respuesta estructural reside en \(\xi\) [mm/month].

### Preguntas abiertas

- Si la responsividad efectiva \(q_{\mathrm{eff}}\) debe depender del estado.
- Si \(N_t\) necesita queratometría para ser útil fuera de orto-k.
- Qué información adicional justificaría elevar biomarcadores rápidos a estados explícitos.

---

## 2. Definiciones formales

### 2.1 Estado

\[
 x_t =
 \begin{bmatrix}
 L_t\\
 C_t\\
 N_t
 \end{bmatrix}
\]

con:

- \(L_t\): longitud axial [mm]
- \(C_t\): señal inhibitoria rápida efectiva sobre el crecimiento [mm/month]
- \(N_t\): componente refractivo no axial [D]

### 2.2 Controles

\[
 u_t =
 \begin{bmatrix}
 u_t^{AT}\\
 u_t^{SP}\\
 u_t^{SCL}\\
 u_t^{OK}\\
 u_t^{ENV}
 \end{bmatrix}
 \in [0,1]^5
\]

Cada componente representa exposición efectiva ya ponderada por adherencia.

### 2.3 Observaciones

La salida clínica ideal es:

\[
 h(x_t,w_t)=
 \begin{bmatrix}
 L_t\\
 -\gamma_L L_t + N_t
 \end{bmatrix}
\]

con \(\gamma_L>0\) [D/mm] y metadatos exógenos \(w_t=(a_t,K_t,m_t)\).

La observación real en visita \(t\) es:

\[
 y_t = M_t h(x_t,w_t) + \varepsilon_t
\]

con \(M_t\) matriz de selección que codifica qué variables fueron medidas.

### 2.4 Parámetros

Separación canónica:

\[
\theta=(\theta_{pop},\theta_{child},\theta_{eye})
\]

#### Poblacionales / congelados

\[
\theta_{pop} = \{\gamma_L,\rho_C,\rho_N,\lambda_\mu,\kappa_N,L_{em}(\cdot),g_{em}(\cdot),SE_{em}(\cdot),n_{ref}(\cdot,\cdot),\beta_C,\beta_N\}
\]

con:

- \(\rho_C,\rho_N\in(0,1)\): persistencias discretas mensuales, adimensionales;
- \(\beta_C \in \mathbb{R}^5\): firma estructural relativa, adimensional;
- \(\beta_N \in \mathbb{R}^5\): firma óptica/corneal directa, adimensional;
- \(\kappa_N > 0\) [D]: escala del canal óptico/corneal directo.

Además:

- \(n_{ref}(a,K)\) es la referencia del componente refractivo no axial \(N_t\) y se expresa en dioptrías [D];
- \(g_{em}(a)\) se interpreta operativamente en la malla discreta mensual y se expresa en [mm/month].

#### Compartidos por niño

\[
\theta_{child}=\{\mu_0,q_{\mathrm{eff}},\xi\}
\]

con:

- \(\mu_0 \ge 0\): drive excesivo basal [mm/month]
- \(q_{\mathrm{eff}} > 0\): ganancia efectiva del feedback [1/month]
- \(\xi \ge 0\): escala infantil de respuesta estructural [mm/month]

#### Por ojo

\[
\theta_{eye}=\{L_0,N_0\}
\]

No se estima \(C_0\) libremente en v1. Se fija a:

\[
C_0 = q_{\mathrm{eff}}\big(L_0-L_{em}(a_0)\big)+\xi\,\beta_C^\top u_0
\]

---

## 3. Dinámica en tiempo discreto

### 3.1 Drive excesivo lento

\[
\mu_t = \mu_0\exp\big(-\lambda_\mu(a_t-a_0)\big)
\]

### 3.2 Evolución del sistema

\[
L_{t+1} = L_t + \Delta\big(g_{em}(a_t)+\mu_t-C_t\big)
\]

\[
C_{t+1} = \rho_C C_t + (1-\rho_C)\Big(q_{\mathrm{eff}}(L_t-L_{em}(a_t)) + \xi\,\beta_C^\top u_t\Big)
\]

\[
N_{t+1} = \rho_N N_t + (1-\rho_N)n_{ref}(a_t,K_t) + \kappa_N\,\beta_N^\top u_t
\]

---

## 4. Versión continua para análisis

\[
\dot L = g_{em}(a(t)) + \mu(t) - C
\]

\[
\tau_C \dot C = -C + q_{\mathrm{eff}}(L-L_{em}(a(t))) + \xi\,\beta_C^\top u(t)
\]

\[
\tau_N \dot N = -\big(N - n_{ref}(a(t),K(t)) - \kappa_N\beta_N^\top u(t)\big)
\]

con \(\rho_C=e^{-\Delta/\tau_C}\) y \(\rho_N=e^{-\Delta/\tau_N}\).

---

## 5. Restricciones fisiológicas y monotónicas

1. **Positividad y dominio**
   
   \[
   L_t>0,\quad q_{\mathrm{eff}}>0,\quad \mu_0\ge 0,\quad \xi\ge 0,\quad \rho_C,\rho_N\in(0,1)
   \]

2. **Monotonía estructural mensual**
   
   \[
   g_{em}(a_t)+\mu_t-C_t \ge 0
   \]

3. **Edad**
   
   \[
   g'_{em}(a)\le 0,\quad \mu'(a)\le 0
   \]

4. **Signos de control**
   
   \[
   \gamma_L>0,\quad \beta_{C,j}\ge 0
   \]

5. **Canal óptico directo de orto-k**
   
   \[
   \beta_N^{OK}\neq 0
   \]

---

## 6. Equilibrio emetrópico y estabilidad local

La referencia correcta no es un punto fijo global sino una **variedad emetrópica móvil**. Congelando la edad en \(a=\bar a\), sin tratamiento y con \(\mu_0=0\), el equilibrio local es:

\[
(L^\star,C^\star,N^\star)=\big(L_{em}(\bar a),0,n_{ref}(\bar a,K)\big)
\]

La linealización continua alrededor del equilibrio es:

\[
\begin{bmatrix}
\dot{\delta L}\\
\dot{\delta C}\\
\dot{\delta N}
\end{bmatrix}
=
\begin{bmatrix}
0 & -1 & 0\\
q_{\mathrm{eff}}/\tau_C & -1/\tau_C & 0\\
0 & 0 & -1/\tau_N
\end{bmatrix}
\begin{bmatrix}
\delta L\\
\delta C\\
\delta N
\end{bmatrix}
\]

con polinomio característico de la subdinámica \((L,C)\):

\[
\lambda^2 + \frac{1}{\tau_C}\lambda + \frac{q_{\mathrm{eff}}}{\tau_C}=0
\]

Suficientes para estabilidad local:

\[
\tau_C>0,\quad \tau_N>0,\quad q_{\mathrm{eff}}>0
\]

En discreto, para el mapa mensual linealizado:

\[
A=
\begin{bmatrix}
1 & -\Delta & 0\\
(1-\rho_C)q_{\mathrm{eff}} & \rho_C & 0\\
0 & 0 & \rho_N
\end{bmatrix}
\]

Una condición suficiente de tipo Schur para uso práctico es:

\[
0<\rho_N<1,\qquad 0<\Delta q_{\mathrm{eff}}<1
\]

---

## 7. Régimen reducido para visitas escasas

Cuando el componente rápido es más rápido que el espaciado entre visitas, se usa:

\[
C_t \approx q_{\mathrm{eff}}(L_t-L_{em}(a_t))+\xi\,\beta_C^\top u_t
\]

Definiendo el error estructural

\[
e_t = L_t - L_{em}(a_t)
\]

se obtiene:

\[
e_{t+1} = (1-\Delta q_{\mathrm{eff}})e_t + \Delta\big(\mu_t - \xi\,\beta_C^\top u_t\big)
\]

Esta forma es la base algebraica de la identifiabilidad mínima en Paper 2.

---

## 8. Referencias internas obligatorias

- `spec/POPULATION_LAYER_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `docs/adr/ADR-0004-minimal-publicable-dynamics.md`
- `docs/adr/ADR-0006-frozen-population-layer-and-relative-treatment-signatures.md`
- `docs/adr/ADR-0007-time-base-and-units-closure.md`
- `data/priors/frozen_population_v1.provenance.json`
