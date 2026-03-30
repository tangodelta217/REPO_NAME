# Known Limitations v0.1.0-rc1

## Intended Use Boundary

Esta versión es solo para uso interno de investigación.

No debe usarse para:

- recomendación clínica automatizada;
- prescripción terapéutica automática;
- claims de eficacia comparativa definitiva;
- despliegue clínico real.

## Unsupported Regimes

- Régimen `A`: `unsupported_for_individual_fit`
- Régimen `B`: `unsupported_for_individual_fit`

Lectura correcta:

- el sistema puede clasificar A/B;
- no debe presentar ajuste individual como si estuviera soportado bajo esos datos.

## Low-Confidence Behavior

- `low_confidence_reasons` y `identifiability_warnings` forman parte del resultado.
- Un ajuste puede estar computacionalmente completo y seguir siendo de baja confianza.
- Warnings por profile flat o datos escasos reflejan límites de identificabilidad, no necesariamente bugs.

## Experimental Modalities Off By Default

Están fuera del camino nominal por defecto:

- bibliotecas alternativas `beta_C` distintas de `class_agnostic_default`;
- uso de la acceptance harness como gate científica final mientras los thresholds sigan `null`;
- inputs clínicos no canónicos capturados para auditoría pero no para uso model-conditioned canónico.

## Reporting and Counterfactual Limits

- Los contrafactuales son model-conditioned.
- El ranking contrafactual es estructural por AL, no una recomendación terapéutica.
- En orto-k, una mejoría refractiva no debe leerse automáticamente como enlentecimiento estructural.

## Clinical Pipeline Limits

- Inputs con refraction no canónica o con washout orto-k incompleto quedan bloqueados para uso canónico.
- Mixed-device y software-changed requieren harmonization review.
- El bridge clínico sigue dependiendo de documentación operativa para provenance observacional completa.

## Repo-Level Limits

- Sigue existiendo una ruta legacy bootstrap en el repo; la referencia de certificación científica del stack canónico es `make test-v1`, no `pytest` aislado.
- La acceptance cuantitativa de Paper 2 sigue bloqueada por ausencia de thresholds científicos fijados.
