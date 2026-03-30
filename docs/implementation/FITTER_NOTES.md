# Fitter Notes

## Alcance

`src/myopia_twin/inference/constrained_fit.py` implementa un fitter restringido para:

- régimen C: `SE + AL`
- régimen D: `SE + AL + tratamiento`

No cubre regímenes A/B.

## Qué se congela

Se mantienen congelados, según `spec/INFERENCE_SPEC_v1.md` y `spec/POPULATION_LAYER_v1.md`:

- `gamma_L`
- `rho_C`, `rho_N`
- `lambda_mu`
- `kappa_N`
- `L_em(a)`, `g_em(a)`, `SE_em(a)`, `n_ref(a,K)`
- `beta_C`, `beta_N`
- caja fisiológica de `mu0`, `q_eff`, `xi`

No se estima:

- `C0` libre
- `rho_C` individual
- `rho_N` individual
- `beta` por niño

## Qué se estima

El resultado expone:

- `L0`
- `N0`
- `mu0` restringido o lectura de `net_drive_surrogate`
- `q_eff`
- `xi` solo cuando hay variación terapéutica informativa y adherencia informativa

## Funcional objetivo

El ajuste usa solo residual de observación robusto:

- Huber sobre AL
- Huber sobre SE

No se usa residual dinámico, ruido de proceso libre, GP ni red residual.

## Inicialización y restricciones

- `L0` se ancla a la medición basal de AL en regímenes C/D.
- `N0` se deriva de `SE0 + gamma_L * L0`.
- `C0` se fija por la ecuación canónica:
  `q_eff * (L0 - L_em(a0)) + xi * beta_C^T u0`
- Todo candidato debe respetar:
  - caja fisiológica infantil
  - `q_eff > 0`
  - `mu0 >= 0`
  - `xi >= 0`
  - monotonía estructural mensual `g_em + mu_t - C_t >= 0`

## Lectura correcta del resultado

- En régimen C, `xi` no se estima y queda fijado a cero.
- En régimen D sin información terapéutica suficiente, `xi` no se estima y se mantiene en prior nominal; en ese caso `mu0` debe leerse como una aproximación restringida al drive/net drive, no como separación fuerte entre susceptibilidad y respuesta.
- Los warnings y flags de baja confianza deben leerse como parte integral del resultado, no como metadato opcional.
