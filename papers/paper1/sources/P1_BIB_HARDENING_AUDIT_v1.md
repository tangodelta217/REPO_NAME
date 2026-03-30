# P1 Bibliography Hardening Audit v1

## Purpose

Record the exact bibliography-hardening decisions applied to the live `P1_v2` manuscript.

## Evidence Established

- The active manuscript now contains inline citations for every external literature claim that the live source still makes.
- The active manuscript now contains a formal external reference list in `papers/paper1/p1_v2/sections/13_references.tex`.
- The numbered reference list includes only sources that are explicitly cited in the live source.
- Repo/internal artifacts remain outside the numbered bibliography.

## External claim inventory

| surface | external claim type | action taken | citation keys |
|---|---|---|---|
| Introduction and scope | pediatric myopia as a longitudinal structural problem; AL/SE/ortho-k framing | cited in text | `Wolffsohn2019IMITrials`; `Wildsoet2019IMIInterventions`; `Jones2025IMIInstrumentation` |
| Observation semantics | cycloplegia-sensitive refraction | cited in text | `Wolffsohn2019IMITrials`; `Penaranda2024Cycloplegia` |
| Observation semantics | orthokeratology-sensitive keratometry and post-treatment recovery | cited in text | `Jones2025IMIInstrumentation`; `Wildsoet2019IMIInterventions`; `Wu2009ResidualFlattening` |
| Inferential boundary | orthokeratology refractive signal does not restore structural observability | cited in text | `Wildsoet2019IMIInterventions` |
| Scenario analysis | orthokeratology refractive improvement may reflect direct optical/corneal effects | cited in text | `Wildsoet2019IMIInterventions` |
| Falsification program | orthokeratology contamination boundary | cited in text | `Wildsoet2019IMIInterventions`; `Wu2009ResidualFlattening` |

## Repo/internal governed artifacts intentionally excluded

These surfaces remain companion material and were not converted into numbered references:

- `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md`
- `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md`
- `data/contracts/archive_readiness_status_v1.json`
- `data/contracts/public_release_candidate_status_v1.json`
- `data/contracts/p1_claim_crosswalk_v1.json`
- all proof, crosswalk, and appendix governance surfaces cited as repo paths

## Design-choice surfaces intentionally uncited

These claims remain design or governance closures and were not pushed into the external bibliography:

- deterministic three-state closure `x_t = [L_t, C_t, N_t]^T`
- monthly internal time base
- frozen population layer semantics
- regime ladder as repo-level inferential policy
- set-valued inference and abstention semantics as the current public runtime reading
- multimodal restriction and canonicality-hint governance

## Sources kept out because the live manuscript does not cite them

- `Liang 2025`
- `IMI Impact of Myopia`
- `IMI Defining and Classifying Myopia`
- `IMI Pathologic Myopia`
- `CLEERE 2025`
- `Tideman et al. 2018`
- `TRIPOD`
- `TRIPOD+AI`
- `PROBAST+AI`

These remain valid spine candidates for other drafts or later editorial work, but they were not imported into the live bibliography because the current source does not cite them.

## Reference-route decision

- Active manuscript route: inline `\cite{...}` plus explicit `thebibliography`
- Canonical editorial source: `papers/paper1/sources/P1_REFERENCES_MASTER.bib`
- Machine-readable verification ledger: `papers/paper1/sources/P1_REFERENCES_RESOLVED_v1.json`

This route was chosen to keep the manuscript and arXiv bundle stable under plain `pdflatex` while still leaving a canonical bibliographic source for downstream journal-specific conversion.

## Audit result

- final reference count: `5`
- resolved verified: `5`
- resolved partial: `0`
- unresolved human check: `0`

## Boundary

This pass hardens bibliography only.
It does not promote hypotheses or design choices to established evidence, and it does not change equations, proofs, or the main scientific claim boundary.
