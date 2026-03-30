# Myopia Source Pack Completeness Audit

## Scope

This audit measures `source pack` completeness only.

It does not measure final manuscript completeness.
It does not rewrite or reinterpret the scientific content carried in the imported source pack.
It does not invent evidence where the source pack is silent.
It does not patch manuscripts, specs, ADRs, or code.

## Inputs used for this audit

- `MYOPIA_SOURCEPACK_MASTER_v1.md`
- `papers/common/research/MYOPIA_SOURCEPACK_MASTER_v1.md`
- `papers/paper1/sources/P1_SOURCEPACK_EVIDENCE_v1.md`
- `papers/paper2/sources/P2_SOURCEPACK_EVIDENCE_v1.md`
- `papers/common/research/MYOPIA_SOURCEPACK_CLAIMS_MATRIX_v1.md`
- `papers/common/HUMAN_INPUTS_PACKET.md`
- `papers/common/FINAL_SUBMISSION_AUDIT.md`

## Status vocabulary

- `addressed`
- `partially addressed`
- `still missing`
- `intentionally deferred`

## Paper 1

| group | status | basis in source pack | remaining note |
|---|---|---|---|
| epidemiology and burden | addressed | Dedicated `Epidemiology and burden` section in `P1_SOURCEPACK_EVIDENCE_v1.md`, plus common master executive summary anchors. | No additional source-pack gap detected for this group. |
| axial endpoint and normative framing | addressed | Dedicated `Why axial length is the primary structural endpoint`, `AL percentiles and normative framing`, and `AL versus SER and orthokeratology-specific non-equivalence` sections. | No additional source-pack gap detected for this group. |
| interventions and heterogeneity | addressed | Dedicated `Established intervention evidence`, `Combination therapy`, and `Risk factors and intervention windows` sections. | The pack keeps heterogeneity and unsupported universal claims appropriately caveated rather than closing them prematurely. |
| rebound/washout/provenance | partially addressed | P1 pack covers ortho-k-specific non-equivalence, rebound/discontinuation caveats, and provenance-sensitive interpretation of SER. | A full modality-specific provenance/discontinuation schema is not built out at P1 depth; that remains more fully developed in the P2 pack. |
| instrumentation and comparability | partially addressed | P1 pack covers AL priority, cycloplegia effects, AL/SER non-equivalence, and measurement caveats. | A dedicated cross-device comparability and harmonization block is not as explicit in P1 as it is in P2. |
| positioning vs calculators/models | addressed | Dedicated `Methodological positioning against calculators/predictors` section plus the common claims matrix. | The pack supports bounded positioning by scope and representation, not superiority. |
| reporting and submission-policy notes | addressed | Common master carries `Submission-policy notes`; P1 pack also carries partial TRIPOD/PROBAST positioning and wording ceilings. | Final journal-facing declarations still require human completion, but that is not a missing science block in the source pack. |
| figures/tables implications | addressed | Dedicated `Figure and table implications for Paper 1` section. | Actual figure/table asset assembly remains downstream editorial work, not missing source-pack evidence. |
| human metadata not solvable by source pack | still missing | The source pack does not and should not fill authorship, affiliations, funding, COI, AI yes/no confirmation, exact repository URLs, or final asset-assembly choices. | These remain open in `papers/common/HUMAN_INPUTS_PACKET.md`. |

### Paper 1 roll-up

- `addressed`: epidemiology and burden; axial endpoint and normative framing; interventions and heterogeneity; positioning vs calculators/models; reporting and submission-policy notes; figures/tables implications
- `partially addressed`: rebound/washout/provenance; instrumentation and comparability
- `still missing`: human metadata not solvable by source pack
- `intentionally deferred`: none identified in this normalization pass

## Paper 2

| group | status | basis in source pack | remaining note |
|---|---|---|---|
| epidemiology and burden | partially addressed | The common master executive summary carries shared pediatric epidemiology and burden anchors usable by both papers. | There is no dedicated P2 evidence block focused on epidemiology/burden. |
| axial endpoint and normative framing | partially addressed | The common master keeps AL central, and the P2 pack covers AL/SER measurement provenance through device and cycloplegia comparability. | There is no dedicated P2 normative-framing block analogous to the P1 percentile/normative section. |
| interventions and heterogeneity | addressed | P2 pack covers modality-specific cessation, rebound heterogeneity, washout caveats, and applicability limits across modalities. | The pack supports heterogeneous interpretation without turning it into a universal ranking claim. |
| rebound/washout/provenance | addressed | Dedicated `Why provenance and exposure history matter`, `Rebound and discontinuation evidence`, and `Washout and residual treatment effects` sections. | No additional source-pack gap detected for this group. |
| instrumentation and comparability | addressed | Dedicated `Measurement comparability and device stratification` section. | Final manuscript/device-stratified execution remains downstream implementation/editorial work, not a missing source-pack anchor. |
| positioning vs calculators/models | partially addressed | The P2 pack clearly separates observational replay from causal inference and limits applicability to the frozen observed cohort; the claims matrix also carries BHVI/PreMO context. | There is no standalone P2 section explicitly positioning the paper against calculators/models in the same way P1 does. |
| reporting and submission-policy notes | addressed | Common master carries journal-policy notes, and the P2 pack has dedicated partial-use guidance for TRIPOD+AI and PROBAST+AI. | Exact human disclosure values and final submission fields remain outside source-pack scope. |
| figures/tables implications | addressed | Dedicated `Figure and table implications for Paper 2` section. | Final main-text selection under journal caps remains editorial assembly work, not missing source-pack evidence. |
| human metadata not solvable by source pack | still missing | The source pack does not and should not fill authorship, affiliations, ethics wording, funding, COI, AI yes/no confirmation, exact data/code access values, or final BMJ figure/table selection. | These remain open in `papers/common/HUMAN_INPUTS_PACKET.md` and `papers/common/FINAL_SUBMISSION_AUDIT.md`. |

### Paper 2 roll-up

- `addressed`: interventions and heterogeneity; rebound/washout/provenance; instrumentation and comparability; reporting and submission-policy notes; figures/tables implications
- `partially addressed`: epidemiology and burden; axial endpoint and normative framing; positioning vs calculators/models
- `still missing`: human metadata not solvable by source pack
- `intentionally deferred`: none identified in this normalization pass

## Overall conclusion

The source pack is now physically separated and auditable as a repo-local research asset.

At the `source pack` level, the main remaining open items are not missing scientific evidence blocks inside the pack itself, but human/editorial metadata that the pack cannot solve and should not fabricate.

This audit should not be read as a statement that `Paper 1` or `Paper 2` are fully complete.
It is only a statement about how far the imported source pack now covers the previously identified content needs.
