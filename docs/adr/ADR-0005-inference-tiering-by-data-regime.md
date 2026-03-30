# ADR-0005 — Estratificación de inferencia por régimen de datos

## Status
Accepted

## Context

El proyecto debe operar con distintos grados de instrumentación clínica. Sin una política explícita por régimen de datos, el sistema corre el riesgo de hacer afirmaciones estructurales que no están soportadas por observabilidad ni identificabilidad.

## Decision

Se congelan cuatro regímenes de inferencia:

1. **Régimen A — SE cicloplejico solo**
2. **Régimen B — SE + queratometría**
3. **Régimen C — SE + AL**
4. **Régimen D — SE + AL + historial de tratamientos**

Las afirmaciones admisibles quedan limitadas así:

### Régimen A — SE solo

Permitido:
- inicializar un offset refractivo compuesto;
- producir forecast degradado y etiquetado como menor confianza.

No permitido:
- inferir longitud axial individual con pretensión de exactitud estructural;
- inferir `q_eff`, `mu_0` o respuesta terapéutica individual;
- comparar orto-k frente a otras modalidades como si la señal refractiva fuese puramente estructural.

### Régimen B — SE + K

Permitido:
- estabilizar parte del componente no axial;
- mejorar estratificación refractiva respecto al régimen A.

No permitido:
- hacer claims de identificabilidad estructural equivalentes al régimen con AL.

### Régimen C — SE + AL

Permitido:
- inferir `L_0`, `N_0`;
- estimar cierre de feedback efectivo `q_eff` si existen al menos 3 visitas informativas;
- cuantificar drive neto de crecimiento.

### Régimen D — SE + AL + tratamientos

Permitido:
- todo lo anterior;
- inferir una responsividad individual agregada `xi` si existe variación informativa de tratamiento y adherencia.

## Consequences

- La UI y cualquier reporte deben mostrar el régimen de inferencia usado.
- El modo `refraction-only` queda explícitamente etiquetado como **degradado**.
- Las comparaciones contrafactuales fuertes se reservan al menos al régimen C; para heterogeneidad terapéutica individual, al régimen D.
- Toda evaluación de Paper 2 debe estratificar resultados por estos cuatro regímenes.
