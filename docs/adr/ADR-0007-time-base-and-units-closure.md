# ADR-0007 — cierre de base temporal y unidades

**Estado:** aceptado  
**Fecha:** 2026-03-22

## Contexto

La capa poblacional congelada v1 ya fija números y ecuaciones, pero seguían quedando varias lecturas implícitas en distintos archivos:

1. qué significa exactamente `Delta t` en el rollout operativo;
2. si `rho_C` y `rho_N` son persistencias continuas o discretas;
3. cómo deben leerse las unidades de `g_em`, `mu0`, `q_eff` y `xi`;
4. qué representa exactamente `n_ref(a,K)`;
5. qué representa exactamente `beta_N`.

Sin ese cierre, el repo queda más expuesto a:

- drift entre docs y runtime;
- errores de interpretación entre `1/month` y `1/year`;
- sobreclaims sobre `beta_C` y `beta_N`.

## Decisión

Se congela explícitamente lo siguiente para v1:

1. **Base temporal operativa**  
   El modelo discreto opera con `Delta t = 1 mes` en la malla interna mensual.  
   Las visitas externas pueden ser irregulares, pero la dinámica interna y las persistencias discretas se interpretan siempre sobre ese paso mensual.

2. **Persistencias discretas**  
   `rho_C` y `rho_N` son coeficientes discretos, adimensionales, de persistencia por paso mensual.  
   No deben leerse como tasas continuas ni como parámetros con unidades.

3. **Unidades cerradas**  
   - `g_em(a)`: `mm/month`
   - `mu0`: `mm/month`
   - `q_eff`: `1/month`
   - `xi`: `mm/month`
   - `n_ref(a,K)`: `D`
   - `beta_C`: adimensional
   - `beta_N`: adimensional
   - `kappa_N`: `D`

4. **Semántica de `n_ref(a,K)`**  
   `n_ref(a,K)` es la referencia del componente refractivo no axial `N_t`.  
   No es una velocidad, no es una eficacia terapéutica y no es una observación clínica independiente; es una referencia refractiva interna, en dioptrías, usada para cerrar la subdinámica de `N_t`.

5. **Semántica de `beta_N`**  
   `beta_N` es una firma adimensional de canal óptico/corneal directo en la vía refractiva.  
   Su magnitud observacional la pone `kappa_N`.  
   En v1 no debe reinterpretarse como eficacia estructural.

6. **Lectura obligatoria de `beta_C`**  
   `beta_C` sigue siendo relativa y adimensional.  
   No es eficacia clínica absoluta por modalidad.  
   La magnitud estructural infantil sigue viviendo en `xi`.

7. **Cierre machine-readable**  
   `data/priors/frozen_population_v1.provenance.json` pasa a ser el artefacto machine-readable que declara, por prior o familia, rol, unidades, base temporal, fuente interna y clase de statement.

## Consecuencias

### Positivas

- reduce ambigüedad entre specs, runtime y documentación;
- hace verificable que el JSON congelado y sus familias derivadas tienen unidades explícitas;
- baja el riesgo de convertir coeficientes discretos en “tasas clínicas” por error;
- mejora la auditabilidad de Paper 2 y del fitter restringido.

### Costes

- obliga a mantener sincronizados `spec/`, ADRs y el manifiesto de provenance;
- hace visible que parte de la provenance bibliográfica fina sigue pendiente y debe registrarse como TODO explícito;
- no sustituye una futura recalibración con cohorte real.

## No-go claims derivados

Mientras este cierre siga vigente, no se afirmará que:

- `rho_C` o `rho_N` son parámetros continuos por sí mismos;
- `beta_N` representa freno estructural;
- `beta_C` cuantifica eficacia clínica absoluta;
- `n_ref(a,K)` es una observación clínica directa o una tasa de crecimiento.

## Archivos afectados

- `spec/MATH_MODEL_v1.md`
- `spec/POPULATION_LAYER_v1.md`
- `data/priors/frozen_population_v1.provenance.json`
- `docs/research/PRIOR_PROVENANCE_SCHEMA_v1.md`
