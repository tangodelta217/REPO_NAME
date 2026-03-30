# Reference Policy

## Propósito

Reglas comunes de citación para Paper 1 y Paper 2.

La política busca:

- priorizar fuentes fuertes;
- evitar drift hacia material débil o promocional;
- separar claims del repo de soporte externo;
- bajar el tono de cualquier afirmación cuyo soporte externo no sea suficientemente fuerte.

## Jerarquía de preferencia

1. IMI consensus statements y documentos metodológicos primarios.
2. Literatura primaria revisada por pares.
3. Reporting guidelines y documentos metodológicos formales.
4. Artefactos internos del repo, solo para describir diseño, especificación, provenance o implementación.

## Fuentes a priorizar

- IMI consensus statements relevantes al claim.
- literatura primaria sobre AL, SE, emetropización, instrumentación y control de miopía.
- TRIPOD, TRIPOD+AI, PROBAST+AI u otros documentos metodológicos primarios cuando el claim sea de reporting, boundary o cautela de interpretación.

## Fuentes a evitar salvo necesidad explícita

- blogs;
- materiales de marketing;
- white papers comerciales sin revisión por pares;
- notas periodísticas;
- contenido generado por IA;
- fuentes terciarias cuando exista fuente primaria accesible.

## Regla para citas internas del repo

Usar artefactos internos del repo cuando la frase describa:

- una decisión de diseño del proyecto;
- una restricción del canon;
- una política del runtime;
- una provenance interna;
- un boundary explícito del manuscrito.

No usar solo artefactos del repo cuando la frase pretenda sostener:

- evidencia clínica externa;
- validez fisiológica general;
- eficacia terapéutica;
- transportabilidad clínica;
- causalidad.

## Regla de tono por tipo de soporte

| tipo de soporte | tono permitido |
|---|---|
| evidencia externa fuerte | "is supported", "is consistent with", "is established" |
| evidencia externa parcial | "is compatible with", "supports a cautious framing of" |
| diseño del repo | "the project defines", "the repository fixes", "v1 adopts" |
| hipótesis de trabajo | "we hypothesize", "may support", "is intended to test" |
| sin soporte externo fuerte | bajar tono o eliminar |

## Regla de boundary

Si un claim no tiene soporte externo fuerte y tampoco cabe limpiamente como:

- evidencia establecida;
- hipótesis de trabajo;
- decisión de diseño;
- especulación explícitamente rotulada;

entonces ese claim no debe entrar al manuscrito.

## Regla especial para causalidad y validación

- No citar literatura de predicción para insinuar causalidad.
- No citar framing metodológico como si fuera validación del modelo del repo.
- No usar consensus statements para convertir el operating point del repo en norma clínica universal.

## Regla de verificación

Antes de cerrar referencias, revisar por cada afirmación no trivial:

- cuál es la fuente primaria más fuerte;
- si la afirmación es externa o interna al repo;
- si el tono del manuscrito coincide con la fuerza real del soporte.
