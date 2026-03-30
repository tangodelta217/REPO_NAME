# Set-Valued Inference Notes

Esta nota fija la politica operativa del repo para inferencia individual restringida en regímenes `C` y `D`.

## Canon operativo

- El residual del fitter es solo observacional.
- La dinamica estructural sigue siendo determinista y sin ruido de proceso libre.
- Las cajas fisiologicas del `ChildParameterBox` son obligatorias y actuan como dominio admisible.
- `A` y `B` no soportan identificacion estructural equivalente a `AL`; esta capa es solo para `C` y `D`.
- `xi` solo puede considerarse estimable en `D` cuando la historia terapeutica es informativa y la adherencia no es opaca.

## Objeto correcto

- Si el conjunto factible contrae suficientemente dentro de la caja fisiologica, el runtime puede marcar el caso como `supported`.
- Si la caja sigue ancha, el profile es plano o el regimen no soporta un parametro, el objeto correcto es un conjunto (`feasible_boxes`) y la clase de perfil deja de ser puntual.
- Si no hay candidato admisible bajo restricciones fisiologicas u observacionales, el resultado correcto es abstencion explicita (`blocked`).

## Clases de perfil

- `contracted_point`: el conjunto factible se contrajo lo suficiente para soportar una lectura puntual operativa.
- `envelope`: hay conjunto admisible, pero sigue siendo demasiado ancho para una lectura puntual.
- `profile_only`: el regimen no soporta estimar uno o mas parametros dinamicos, aunque exista un mejor punto computacional.
- `unsupported`: no existe conjunto factible util bajo el contrato actual.

## Decision de soporte

La decision final `supported / low_confidence / blocked` combina:

- soporte intrinseco del regimen;
- profile gaps;
- anchura normalizada de las cajas factibles;
- warnings de provenance observacional.

`supported` no significa validacion clinica. Solo significa que, dentro del contrato del repo, el caso permite una lectura puntual operativa.

## Resultado minimo

Los resultados nuevos exponen:

- `regime`
- `support_status`
- `fitted_params` cuando el punto es operativamente interpretable
- `feasible_boxes`
- `identifiability_warnings`
- `provenance_warnings`
- `low_confidence_reasons`
- `forecast_12_24_36m`

Las rutas legacy que todavia consumen `fitted_params` y `forecast_12_24_36m` siguen funcionando, pero fuera de `supported` esos campos deben leerse como artefactos computacionales subordinados al conjunto factible y no como identificacion unica.
