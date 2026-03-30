# ADR-0006 — capa poblacional congelada y firmas terapéuticas relativas

**Estado:** aceptado  
**Fecha:** 2026-03-21

## Contexto

El núcleo matemático v1 necesita una capa poblacional congelada para Paper 2 y para el motor de ajuste del MVP. La versión anterior mezclaba dos cosas distintas:

1. la geometría poblacional del sistema (curvas de referencia, persistencias, pendiente AL→SE);
2. la magnitud absoluta de efecto terapéutico.

Esa mezcla es indeseable porque congela en la población algo que debería permanecer individual y, además, hace que los coeficientes poblacionales parezcan “eficacias verdaderas” por modalidad sin que el proyecto disponga aún de una cohorte propia que lo justifique.

## Decisión

Se congela una capa poblacional v1 con estas reglas:

1. **Curvas poblacionales explícitas**  
   Se fijan `L_em(a)`, `g_em(a)`, `SE_em(a)` y `n_ref(a,K)` como operating point versionado para simulación e inferencia restringida.

2. **Firma estructural relativa**  
   `beta_C` pasa a ser una firma **adimensional** y relativa. No codifica magnitud clínica absoluta.

3. **Magnitud estructural infantil**  
   La magnitud absoluta de respuesta a tratamiento pasa al parámetro infantil `xi` con unidades de mm/month.

4. **Canal óptico directo separado**  
   `beta_N` sigue siendo una firma relativa, con escala poblacional `kappa_N` en dioptrías. En v1 solo orto-k activa este canal.

5. **Caja fisiológica versionada**  
   La inferencia solo puede explorar `mu0`, `q_eff` y `xi` dentro de una caja fisiológica congelada.

## Consecuencias

### Positivas

- evita esconder claims de eficacia comparativa dentro de la población;
- mejora interpretabilidad de `xi`;
- permite sensibilidad entre bibliotecas de firmas `beta_C` sin cambiar la estructura matemática;
- hace más limpio el puente entre Paper 2 y el piloto.

### Costes

- el motor contrafactual v1 no debe presentarse como comparador definitivo entre modalidades;
- la capa poblacional necesitará recalibración cuando exista cohorte real;
- parte de la variabilidad entre modalidades queda deliberadamente postergada a fases posteriores.

## No-go claims derivados

Hasta nueva recalibración con datos reales, no se afirmará que:

- `beta_C` representa eficacia clínica universal por modalidad;
- la capa poblacional v1 equivale a una norma clínica externa;
- el ranking estructural entre modalidades está cerrado de forma definitiva.

## Archivos afectados

- `spec/POPULATION_LAYER_v1.md`
- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `src/myopia_twin/model/minimal.py`
- `src/myopia_twin/population/frozen.py`
- `data/priors/frozen_population_v1.json`
