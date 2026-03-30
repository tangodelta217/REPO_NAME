# Myopia Digital Twin — Especificación formal de inferencia v1

**Estado:** aceptado para el MVP de inferencia sintética y para el diseño de Paper 2.  
**Dependencia:** esta especificación asume la capa poblacional congelada en `spec/POPULATION_LAYER_v1.md`.

---

## 1. Objetivo

Definir un procedimiento de inferencia compatible con el núcleo matemático v1, explícitamente restringido por observabilidad e identificabilidad. La meta no es maximizar flexibilidad, sino estimar solo aquello que cada régimen de datos realmente soporta.

---

## 2. Separación explícita

### Evidencia establecida

- Los datos longitudinales disponibles en clínica temprana suelen ser escasos.
- AL y SE no tienen el mismo contenido informativo estructural.
- Orto-k introduce un canal óptico directo que impide interpretar toda la señal refractiva como cambio anatómico.

### Hipótesis de trabajo

- Una política de inferencia escalonada por régimen de datos reduce sobreajuste y claims no soportados.
- El núcleo personalizable mínimo es \(\eta=[L_0,N_0,\mu_0,q_{eff},\xi]\), pero no todos sus componentes son estimables en todos los regímenes.
- La magnitud de respuesta estructural infantil \(\xi\) debe estimarse solo si cambia la exposición terapéutica efectiva.

### Decisiones de diseño

- Se congela una capa de parámetros poblacionales/literarios y se estima solo un subconjunto a nivel niño.
- Se utiliza un residual de observación robusto; no se introduce ruido de proceso libre.
- Se usa el modelo reducido para inicialización rápida y diagnóstico de identificabilidad.
- La firma estructural de tratamiento \(\beta_C\) es relativa y poblacional; la escala absoluta se estima en \(\xi\) [mm/month].

### Preguntas abiertas

- Qué priors poblacionales concretos conviene fijar por edad y población del piloto.
- Si \(\xi\) debe seguir siendo común a todas las modalidades o estratificarse por clase terapéutica cuando exista cohorte real suficiente.

---

## 3. Qué se congela y qué se estima

### 3.1 Congelado en v1

- \(\gamma_L\)
- \(\rho_C, \rho_N\)
- \(\lambda_\mu\)
- \(\kappa_N\)
- curvas de referencia \(L_{em}(a), g_{em}(a), SE_{em}(a), n_{ref}(a,K)\)
- firmas poblacionales de tratamiento \(\beta_C, \beta_N\)
- caja fisiológica admisible para \(\theta_{child}\)

Estos términos deben venir de una especificación poblacional separada y versionada. No se vuelven libres a nivel niño en el MVP.

### 3.2 Estimable a nivel niño

Según régimen:

- \(L_0\)
- \(N_0\)
- \(\mu_0\) o drive neto por intervalos
- \(q_{eff}\)
- \(\xi\) si hay variación terapéutica informativa

### 3.3 No estimable en el MVP salvo datos ampliados

- \(C_0\) libre
- \(\rho_C\) individual
- \(\rho_N\) individual
- vector completo de ganancias terapéuticas por modalidad a nivel niño
- adherencia y responsividad como factores separados sin medición directa de adherencia

---

## 4. Regímenes de datos y parámetros inferibles

| Régimen | Datos mínimos | Parámetros inferibles | Lo que no debe afirmarse |
|---|---|---|---|
| A | SE cicloplejico solo | offset refractivo compuesto; forecast degradado | AL individual precisa; `q_eff`; `mu_0`; `xi` |
| B | SE + queratometría | lo anterior + mejor desambiguación de `N_t` | equivalencia estructural con AL medido |
| C | SE + AL | `L_0`, `N_0`, drive neto; `q_eff` con ≥3 visitas informativas | `xi` si el tratamiento no cambia |
| D | SE + AL + tratamientos | todo lo anterior + `xi` si hay cambio terapéutico y adherencia informativa | separación completa adherencia-respuesta |

---

## 5. Inicialización de estado

### 5.1 Con AL basal disponible

\[
L_0 = AL_{baseline}
\]

\[
N_0 = SE_{baseline} + \gamma_L L_0
\]

\[
C_0 = q_{eff}(L_0-L_{em}(a_0)) + \xi\,\beta_C^\top u_0
\]

### 5.2 Sin AL basal

Se usa:

\[
L_0 = L_{em}(a_0)
\]

como inicialización degradada y se impone una bandera explícita de menor confianza. No se permite presentar este valor como medición ni como estimación estructural validada.

---

## 6. Funcional objetivo

Sea \(\eta\) el vector de parámetros estimables del niño bajo el régimen activo. El ajuste se formula como:

\[
J(\eta) = \sum_i w_i^{AL}\,\rho\!\left(\frac{AL_i-\widehat{AL}_i(\eta)}{\sigma_i^{AL}}\right)
+ \sum_i w_i^{SE}\,\rho\!\left(\frac{SE_i-\widehat{SE}_i(\eta)}{\sigma_i^{SE}}\right)
+ \lambda\,\Omega(\eta)
\]

con:

- \(\rho\): pérdida cuadrática o robusta tipo Huber/Student-\(t\)
- \(\sigma_i^{AL},\sigma_i^{SE}\): escalas de error procedentes del instrumento/protocolo
- \(\Omega(\eta)\): penalización por violación de fisiología o salida del rango admisible

No se introducen términos de proceso estocástico libres en \(J\).

---

## 7. Restricciones duras de inferencia

Toda optimización debe imponer:

\[
q_{eff}>0,
\quad \mu_0\ge 0,
\quad \xi\ge 0,
\quad 0<\rho_C,\rho_N<1
\]

Además, en el rollout ajustado debe cumplirse:

\[
g_{em}(a_t)+\mu_t-C_t \ge 0
\]

para evitar que el optimizador absorba ruido forzando acortamiento estructural no interpretable.

---

## 8. Procedimiento por capas

1. **Clasificar el régimen de datos** (A/B/C/D).
2. **Congelar parámetros poblacionales** y metadatos del sitio.
3. **Inicializar** estado y parámetros con el modelo reducido cuando aplique.
4. **Ajustar** solo el subconjunto identificable \(\eta\).
5. **Diagnosticar identificabilidad** con sensibilidad local y, cuando haga falta, profile likelihood.
6. **Generar contrafactuales** alterando únicamente \(u_t\), manteniendo \(\theta_{child}\) fijo salvo escenario explícito de no adherencia.
7. **Etiquetar la confianza** según régimen y calidad del ajuste.

---

## 9. Diagnósticos obligatorios de identificabilidad

Antes de declarar un parámetro como inferido para un niño deben revisarse:

1. rango local de la matriz de observabilidad linealizada o de su reducción;
2. curvatura local de la función objetivo;
3. correlación entre parámetros estimados;
4. profile likelihood unidimensional para `q_eff` y `xi` cuando entren al ajuste;
5. sensibilidad a retirar una visita.

No debe declararse identificabilidad individual si el óptimo es no aislado dentro de la caja fisiológica explorada.

---

## 10. Modelo residual admisible

Se permite:

\[
y_i = h(x_{t_i},w_{t_i}) + Dm_i + \varepsilon_i
\]

con correcciones deterministas por:

- dispositivo,
- cicloplejía,
- hora del día,
- washout de orto-k,
- operador si aplica.

No se permite:

- GP residual en la dinámica,
- red neuronal residual de proceso,
- absorción de efecto terapéutico en un error latente no auditable.

---

## 11. Falsificadores y no-go zones

### Falsificadores

- \(\hat q_{eff}\le 0\) de forma recurrente.
- necesidad sistemática de AL shortening para ajustar cohortes reales.
- respuesta terapéutica inexistente en AL pese a cambios terapéuticos informativos y adherencia razonablemente conocida.
- dependencia extrema de `N_t` para ajustar progresión fuera de orto-k.

### No-go zones

- no comparar tratamientos a nivel estructural usando solo régimen A;
- no estimar `xi` si no cambia el tratamiento o la exposición efectiva;
- no liberar \(\rho_C\) y \(\rho_N\) individualmente en el MVP.

---

## 12. Simulaciones imprescindibles para Paper 2

1. recuperación paramétrica estratificada por régimen A/B/C/D;
2. sensibilidad a frecuencia de visitas;
3. sensibilidad a ruido de medida y missingness;
4. confusión entre adherencia y responsividad;
5. misspecification tests con `q_eff` dependiente del estado y rebound no modelado;
6. ranking contrafactual entre tratamientos, no solo error puntual de forecast;
7. sensibilidad a la biblioteca de firmas `beta_C` definida en la capa poblacional congelada.

---

## 13. Criterios de aceptación

1. El repositorio debe incluir código para el modelo canónico y el reducido.
2. Debe existir una prueba algebraica exacta de recuperación de `q_eff` con tres visitas sintéticas de AL.
3. Debe existir una prueba unitaria de observabilidad local con AL + SE.
4. Debe existir una prueba de comportamiento open-loop cuando `q_eff = 0`.
5. Debe existir una prueba de consistencia algebraica de la capa poblacional sobre la variedad emetrópica.
6. Cualquier notebook o script de Paper 2 debe declarar explícitamente qué parámetros se congelan y qué parámetros se estiman.
