# Figure Style Guide

## Propósito

Convención común de figuras y tablas para Paper 1 y Paper 2.

## Nomenclatura canónica

- axial length: `AL`
- spherical equivalent: `SE`
- canonical state: `x_t = [L_t, C_t, N_t]^T`
- slow parametric drive: `mu_t`
- structural treatment signature: `beta_C`
- direct optical/corneal signature: `beta_N`
- data regimes: `Regime A`, `Regime B`, `Regime C`, `Regime D`

## Regla de consistencia

- Elegir inglés o español por manuscrito y no mezclar.
- Mantener la misma notación entre texto, figuras, tablas y supplement.
- No introducir aliases nuevos si el canon ya fija el nombre.

## Units y axis labels

- `AL`: `mm`
- `SE`: `D`
- `C_t`: `mm/month`
- `mu_t`: `mm/month`
- `q_eff`: `1/month`
- `beta_C`: adimensional
- `beta_N`: adimensional

Usar labels de eje del tipo:

- `Age, years`
- `Axial length (mm)`
- `Spherical equivalent (D)`
- `Time since baseline, months`

## Legends y abbreviations

- Definir abreviaturas en la primera leyenda donde aparezcan.
- No asumir que el lector recordará `AL`, `SE`, `OK`, `OD`, `OS`, `A/B/C/D`.
- Si una figura usa `beta_C` o `beta_N`, la leyenda debe recordar su semántica en una frase corta.

## Captions auditables y manuscript-safe

Las captions deben:

- describir qué muestra la figura;
- indicar la unidad y el nivel de agregación;
- distinguir observación, simulación y contrafactual;
- evitar lenguaje causal o clínicamente definitivo;
- remitir al regime activo cuando corresponda.

Las captions no deben:

- insinuar eficacia clínica absoluta;
- tratar un output model-conditioned como efecto causal;
- presentar el operating point como norma externa;
- implicar validación clínica no realizada.

## Reglas para tablas

- Titular cada tabla con función clara, no con interpretación promocional.
- Mantener columnas con unidades explícitas cuando aplique.
- Separar claramente valores observados, supuestos, parámetros congelados y parámetros estimados.
- Si una tabla resume claims, incluir la categoría: `established evidence`, `working hypothesis`, `design decision`, `speculation`.

## Reglas visuales mínimas

- No fijar colores corporativos o semántica cromática salvo necesidad editorial del journal.
- Si se usa color, no codificar "mejor" o "peor" sin definición explícita.
- Evitar ejes truncados que exageren diferencias.
- Mantener tipografía, grosor de línea y estilo de panel coherentes dentro del mismo paper.
