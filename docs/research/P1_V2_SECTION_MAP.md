# P1 v2 Section Map

## Purpose

Map the current `Paper 1` source to the target `P1_v2` section architecture.

This document is operational.
It is not manuscript prose.

## Current Source Canon Used

- `preprints/arxiv_p1/P1_ARXIV_MAIN.md`
- `papers/paper1/manuscript/P1_MASTER.md`
- `docs/research/P1_PROOF_APPENDIX_v1.md`
- `docs/research/P1_FIGURE_TABLE_PLAN_v2.md`
- `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md`

## Section Map

| current source section | target `P1_v2` location | action | rewrite intensity | notes |
|---|---|---|---|---|
| `Package Note` in `P1_ARXIV_MAIN.md` | remove from main manuscript or replace with short companion note | rewrite | high | delete `no ancillary files` posture and replace with governed companion wording |
| `Abstract` | `Abstract` | keep backbone, tighten wording | low | align with current multimodal and companion boundary |
| `1. Introduction` | `1. Introduction and scope boundary` | compress and refocus | high | reduce editorial drift and old packaging language |
| `2. State-Space Formulation` | `2. Canonical state-space formulation` | preserve with cleanup | low | equations and units stay central |
| `3. Provenance-Aware Observation Operator` | `3. Provenance-aware observation and treatment semantics` | preserve with moderate tightening | medium | link more clearly to governed observation semantics |
| `4. Hybrid Treatment-Memory Dynamics` | `3. Provenance-aware observation and treatment semantics` or appendix note | condense | high | keep concept; remove excess exposition |
| `5. Admissible State Space and Invariants` | `2. Canonical state-space formulation` or `3` depending flow | preserve with cross-reference | low | point explicitly to proof appendix |
| `6. Observability and Identifiability by Regimes A/B/C/D` | `4. Inferential boundary by regimes and set-valued inference` | rewrite for compactness | high | keep ceiling semantics, not theorem-like rhetoric |
| `7. Set-Valued Inference` | `4. Inferential boundary by regimes and set-valued inference` | preserve with merge | medium | likely merged with current section 6 |
| `8. Robust Scenario Analysis with Abstention` | `5. Scenario analysis, abstention, and multimodal boundary` | tighten and merge | medium | keep non-causal language visible |
| `9. Multimodal Initialization, Not Multimodal Dynamics` | `5. Scenario analysis, abstention, and multimodal boundary` | rewrite with new governance surface | high | must reflect research-only translator boundary |
| `10. Synthetic Falsification Program and Verifiable Predictions` | `6. Falsifiability and limitations` plus appendix note | compress and repartition | high | keep falsifiers; reduce proto-results feel |
| `11. Discussion` | `7. Discussion / contribution framing` | shorten substantially | high | remove repetition and stale comparative tone |
| `12. Limitations and Scope` | `6. Falsifiability and limitations` | preserve with update | medium | sync with current no-claim surfaces |
| `Truth Status of the Main Claims` | table-led section in main text | retain but harmonize | medium | align exactly with crosswalk truth labels |
| `Formal Propositions` | short main-text proposition list + appendix pointer | repartition | high | full proof content leaves main text |
| `Verifiable Predictions` | appendix or short falsifier tail section | compress heavily | high | keep challengeability, avoid results feel |
| `References` | `References` | preserve | low | source/style work belongs to later prompt |

## Figures And Tables Map

| old/main-text concept | `P1_v2` asset | target use |
|---|---|---|
| `Fig. 1 clinical problem and scope` | pending `P1_v2_Fig00_Clinical_Problem_And_Scope` or legacy concept retained temporarily | optional if the old scope figure is still needed |
| `Fig. 2 backbone` | `P1_v2_Fig01_Backbone_Model` | main text |
| `Fig. 3 observation/control` | `P1_v2_Fig02_Observation_Provenance_Control` | main text |
| `Fig. 4 regimes boundary` | `P1_v2_Fig03_Regimes_And_Inferential_Boundary` | main text |
| companion-artifact figure | `P1_v2_Fig04_Companion_Artifact_Surface` | optional main text or appendix depending layout pressure |
| old `Table 1` semantics table | `P1_v2_Table01_Truth_Hierarchy_Claims_Boundary` does **not** replace it directly | keep a separate concise semantics table if still needed |
| old `Table 2` operating-point table | pending `P1_v2_Table04_Frozen_Operating_Point_Summary` | likely appendix or ancillary-facing reference |
| old `Table 3` claims boundary | `P1_v2_Table01_Truth_Hierarchy_Claims_Boundary` | main text |
| old `Table 4` limitations/falsifiers | `P1_v2_Table02_Limitations_And_Falsifiers` | main text |
| artifact-aware no-claims table | `P1_v2_Table03_Artifact_Aware_NonClaims_Enforcement` | optional main text or appendix depending space |

## Appendix Map

| content | target appendix status | source |
|---|---|---|
| Proposition 1 full proof | appendix | `P1_PROOF_APPENDIX_v1.md` |
| Proposition 2 full derivation | appendix | `P1_PROOF_APPENDIX_v1.md` |
| Proposition 3 extended sketch | appendix | `P1_PROOF_APPENDIX_v1.md` |
| Proposition 4 proof | appendix | `P1_PROOF_APPENDIX_v1.md` |
| Proposition 5 extended sketch | appendix | `P1_PROOF_APPENDIX_v1.md` |
| Proposition 6 operational conjecture note | appendix | `P1_PROOF_APPENDIX_v1.md` |
| optional exposure-memory formalization | appendix if kept | current `P1_MASTER.md` section 4 |

## Ancillary Map

| content | ancillary status | source |
|---|---|---|
| software metadata | include | `P1_ARTIFACT_PACK_v1.md` |
| credibility and release posture | include | `P1_ARTIFACT_PACK_v1.md` |
| prior lineage manifests | include | `P1_ARTIFACT_PACK_v1.md` |
| pilot/site/device policies | include | `P1_ARTIFACT_PACK_v1.md` |
| multimodal gate and evaluation protocol | include | `P1_ARTIFACT_PACK_v1.md` |
| main manuscript source | exclude as primary submission asset | `P1_ARTIFACT_PACK_v1.md` |
| full Paper 2 result bundles | exclude | `P1_ARTIFACT_PACK_v1.md` |

## Exact New Subsections To Add

1. In Introduction:
   - `Scope, contribution, and non-claims`
2. Near the end of main text:
   - `Software companion, availability, and reproducibility`
3. Before or inside proposition handling:
   - `Proposition status and appendix pointer`

## Exact Main-Text Compression Moves

1. Merge current sections `6` and `7`.
2. Merge current sections `8` and `9`.
3. Fold most of current `10` into falsifier language plus appendix references.
4. Convert current `Formal Propositions` from mini-appendix to status-labeled proposition summary.

## Main Text / Appendix / Ancillary Boundary Rule

- Main text:
  - scientific backbone, regime ceiling, non-claims, and contribution framing
- Appendix:
  - proofs, extended derivations, technical formalization
- Ancillary:
  - governed repo artifacts, metadata, policy, and reproducibility surfaces

## Immediate Rewrite Order For Next Prompt

1. bootstrap `P1_v2` source from current `P1_MASTER.md` / `P1_ARXIV_MAIN.md`
2. patch front matter and package note
3. patch Introduction and section architecture
4. patch proposition handling and appendix pointers
5. patch software-companion / availability section
6. patch figure/table references to `P1_v2` assets

