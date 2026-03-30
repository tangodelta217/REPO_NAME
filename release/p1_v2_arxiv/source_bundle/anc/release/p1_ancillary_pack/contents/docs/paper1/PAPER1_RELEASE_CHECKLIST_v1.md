# Paper 1 Release Checklist v1

## Instrucción de uso

Esta checklist es binaria. Para freeze interno limpio, todas las filas deben quedar en `PASS`.

| check_id | Gate de freeze | Fuente de verdad | Estado esperado |
|---|---|---|---|
| P1-RC-01 | Paper 1 queda descrito como paper fundacional y no como validación clínica | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLOSEOUT_PACKAGE_v1.md` | PASS |
| P1-RC-02 | AL queda explícito como endpoint estructural primario | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` | PASS |
| P1-RC-03 | SE queda explícito como salida clínica secundaria requerida | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` | PASS |
| P1-RC-04 | El núcleo canónico queda fijado como `x_t = [L_t, C_t, N_t]^T` | `docs/research/PAPER_1_THEORY.md`; `spec/MATH_MODEL_v1.md` | PASS |
| P1-RC-05 | `mu_t` queda descrito como drive lento paramétrico y no como estado libre | `docs/research/PAPER_1_THEORY.md`; `spec/MATH_MODEL_v1.md` | PASS |
| P1-RC-06 | A/B/C/D queda presentado como boundary de inferencia y no como claim de validación | `docs/research/PAPER_1_THEORY.md`; `spec/INFERENCE_SPEC_v1.md` | PASS |
| P1-RC-07 | La capa poblacional queda presentada como operating point no normativo | `docs/research/PAPER_1_THEORY.md`; `spec/POPULATION_LAYER_v1.md` | PASS |
| P1-RC-08 | `beta_C` queda fijado como firma relativa y adimensional | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` | PASS |
| P1-RC-09 | `beta_N` queda fijado como canal óptico/corneal directo de ortho-k | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` | PASS |
| P1-RC-10 | Los contrafactuales quedan descritos como model-conditioned | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` | PASS |
| P1-RC-11 | No aparece causalidad terapéutica | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_SOURCE_SPINE_v1.md` | PASS |
| P1-RC-12 | No aparecen claims absolutos de eficacia terapéutica | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` | PASS |
| P1-RC-13 | No aparece readiness clínica | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLOSEOUT_PACKAGE_v1.md` | PASS |
| P1-RC-14 | No aparece performance externa inventada o implicada | `docs/research/PAPER_1_THEORY.md`; `docs/paper1/PAPER1_CLOSEOUT_PACKAGE_v1.md` | PASS |

## Criterio de liberación

Si cualquier fila deja de estar en `PASS`, el freeze interno de Paper 1 debe considerarse reabierto a nivel editorial.
