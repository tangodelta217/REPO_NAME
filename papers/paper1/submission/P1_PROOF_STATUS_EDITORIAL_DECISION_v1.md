# P1 Proof Status Editorial Decision v1

## Objective Of This Closeout

Freeze the final editorial decision for the formal-status labels used in `P1_v2` Appendix A and its extended proof surfaces.

This closeout does not prove every proposition to the same level.
It closes point 3 by making the status of each proposition explicit, synchronized, and non-inflated across the manuscript and governed extended surfaces.

## Consistency Table

| proposition_id | current_status | manuscript_surface | extended_surface | mismatch_yes_no | editorial_risk | recommended_final_status |
|---|---|---|---|---|---|---|
| Proposition 1 | `proved` | `papers/paper1/p1_v2/sections/10_appendix_proofs.tex` labels Proposition 1 as `proved` | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` and `docs/research/P1_PROOF_APPENDIX_v1.md` label Proposition 1 as `proved` | `no` | `low` | `proved` |
| Proposition 2 | `proved` | `papers/paper1/p1_v2/sections/10_appendix_proofs.tex` labels Proposition 2 as `proved` | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` and `docs/research/P1_PROOF_APPENDIX_v1.md` label Proposition 2 as `proved` | `no` | `low` | `proved` |
| Proposition 3 | `proof sketch` | `papers/paper1/p1_v2/sections/10_appendix_proofs.tex` labels Proposition 3 as `proof sketch` | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` and `docs/research/P1_PROOF_APPENDIX_v1.md` keep it as an extended `proof sketch`, not a global identifiability theorem | `no` | `moderate` | `proof sketch` |
| Proposition 4 | `proved` | `papers/paper1/p1_v2/sections/10_appendix_proofs.tex` labels Proposition 4 as `proved` | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` and `docs/research/P1_PROOF_APPENDIX_v1.md` label Proposition 4 as `proved` within the repo inference contract | `no` | `low` | `proved` |
| Proposition 5 | `proof sketch` | `papers/paper1/p1_v2/sections/10_appendix_proofs.tex` labels Proposition 5 as `proof sketch` | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` and `docs/research/P1_PROOF_APPENDIX_v1.md` keep it as `proof sketch`, not a fully general theorem | `no` | `moderate` | `proof sketch` |
| Proposition 6 | `operational conjecture` | `papers/paper1/p1_v2/sections/10_appendix_proofs.tex` labels Proposition 6 as `operational conjecture` | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` and `docs/research/P1_PROOF_APPENDIX_v1.md` keep it as `operational conjecture` only | `no` | `high_if_misread` | `operational conjecture` |

## Final Decision By Proposition

### Proposition 1

- Final status: `proved`
- Justification: the manuscript and extended surfaces already present a complete proof for structural monotonicity inside the frozen deterministic monthly system.

### Proposition 2

- Final status: `proved`
- Justification: the finite-horizon envelope argument is already fully derived from the unrolled affine recurrences without introducing new latent structure or free process noise.

### Proposition 3

- Final status: `proof sketch`
- Justification: the regime ceiling is strongly supported by the model structure and runtime behavior, but the repo does not freeze one universal observation schedule, one universal residual model, or one universal operator family.
- Editorial decision: do not promote Proposition 3 to `proved`; keep it as `proof sketch` in the main manuscript and, if a later venue wants more detail, strengthen exposition only in supplement or ancillary material without changing the claim boundary.

### Proposition 4

- Final status: `proved`
- Justification: the non-uniqueness to set-valued inference result is complete inside the repo's declared inferential semantics.

### Proposition 5

- Final status: `proof sketch`
- Justification: the observation-level equivalence-class construction is explicit, but a fully general theorem would require freezing the full provenance-aware operator family, residual model, and admissibility construction for every visit pattern.
- Editorial decision: do not promote Proposition 5 to `proved`; keep it as `proof sketch` in the main manuscript and reserve any future strengthening for supplement or ancillary exposition only.

### Proposition 6

- Final status: `operational conjecture`
- Justification: the repo supports only a bounded research conjecture about feasible-set restriction under multimodal sidecars; it does not support a theorem of universal contraction, transportability, or dynamic change.
- Editorial decision: Proposition 6 remains `operational conjecture` and is explicitly not a theorem.

## Closeout Statement

Point 3 is editorially closed.
The final manuscript may legitimately contain a mixed formal-status surface:

- Proposition 1, Proposition 2, and Proposition 4 as `proved`;
- Proposition 3 and Proposition 5 as `proof sketch`;
- Proposition 6 as `operational conjecture`.

This mixed status is intentional and honest.
Closing point 3 does not require elevating every proposition to the same formal level.
