# Scientific Gap Remediation Audit

## Scope

This audit measures `scientific/editorial remediation` after source-pack integration, manuscript enrichment, and figure/table production-spec expansion.

It does not measure final external-upload readiness.
It does not invent missing metadata, staged assets, or declarations.
It does not reopen science, mathematics, code, or the fixed claims boundary of either paper.

## Inputs reviewed

- `papers/common/research/MYOPIA_SOURCEPACK_MASTER_v1.md`
- `papers/common/research/MYOPIA_SOURCEPACK_CLAIMS_MATRIX_v1.md`
- `papers/common/research/MYOPIA_SOURCEPACK_COMPLETENESS_AUDIT.md`
- `papers/paper1/sources/P1_SOURCEPACK_EVIDENCE_v1.md`
- `papers/paper2/sources/P2_SOURCEPACK_EVIDENCE_v1.md`
- `papers/paper1/manuscript/P1_MASTER.md`
- `papers/paper1/manuscript/P1_ABSTRACT.md`
- `papers/paper2/manuscript/P2_MASTER.md`
- `papers/paper2/manuscript/P2_ABSTRACT.md`
- `papers/paper1/figures/P1_PRODUCTION_SPECS.md`
- `papers/paper2/figures/P2_PRODUCTION_SPECS.md`
- `papers/common/FINAL_LOCAL_SUBMISSION_FREEZE.md`
- `papers/common/FINAL_ASSET_STAGING_AUDIT.md`
- `papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md`
- `papers/paper2/submission/P2_PORTAL_UPLOAD_MAP.md`
- `papers/paper1/sources/P1_CLAIM_TO_SOURCE_MAP.md`
- `papers/paper2/sources/P2_CLAIM_TO_SOURCE_MAP.md`

## Status vocabulary

- `addressed`
- `partially addressed`
- `still open`
- `intentionally deferred`

## Paper 1

| group | status | what changed | what still blocks final closure |
|---|---|---|---|
| epidemiology and burden | addressed | `P1_MASTER.md` now carries updated burden framing, the `1990 -> 2023 -> 2050` prevalence arc, heterogeneity by subgroup, and the relevance of earlier onset to later structural burden. | No further scientific/editorial closure is required for `P1` at manuscript level beyond the final human citation-style pass. |
| axial endpoint and normative framing | addressed | `P1` now states `AL` primary / `SE` secondary more strongly, makes `AL` versus `SER` non-equivalence explicit, and frames percentiles/curves as contextual references rather than universal thresholds. | No additional manuscript-level closure is required; the remaining restraint is to avoid later editorial drift into rigid norm language. |
| interventions and heterogeneity | addressed | The intervention landscape now includes atropine, ortho-k, soft multifocal lenses, spectacle-lens modalities, combination therapy caveats, and bounded `RLRL` treatment of the literature. Response heterogeneity is now used to justify individualized structure rather than a clinical stratifier claim. | Comparative hierarchy remains intentionally unclosed by design and should stay that way. |
| rebound / washout / provenance | partially addressed | `P1` now carries rebound and washout caveats, especially around orthokeratology-specific non-equivalence and provenance-sensitive reading of refractive observations. | `P1` still does not and should not develop the full episode/provenance schema used in `P2`; that deeper provenance semantics remains outside the scope of the foundational paper. |
| instrumentation and comparability | partially addressed | Measurement and instrumentation are now explicit: optical biometry, device-family caveats, cycloplegia dependence, and protocol-sensitive observation semantics are all visible in the manuscript. | `P1` still does not instantiate device-stratified empirical comparability tables or harmonization logic, because that belongs to the empirical reporting layer rather than the foundational specification layer. |
| positioning vs calculators / prior models | addressed | `P1` now positions itself against calculators and prior tools by scope and representation, not by superiority. | No additional closure is needed unless a later pass accidentally reintroduces performance-superiority rhetoric. |
| reporting / applicability / non-use | addressed | `P1` now keeps `established evidence`, `working hypothesis`, `design decision`, and `speculation` explicit, and the non-use boundary is stronger in both prose and claims mapping. | No scientific/editorial blocker remains here; human declarations are tracked separately below. |
| figures/tables production readiness | partially addressed | Critical placeholders have been converted into explicit production specs for `Fig 1-4` and `Table 1-4`. | Final exported/staged assets do not yet exist, so production readiness is improved but not fully closed. |
| human metadata and submission declarations | still open | Freeze and portal-map language are now clearer about what remains unresolved. | Author metadata, funding, COI, acknowledgements, AI yes/no, signatures, repository URLs, release tags, and final availability wording remain open and must not be invented. |

### Paper 1 roll-up

- `addressed`: epidemiology and burden; axial endpoint and normative framing; interventions and heterogeneity; positioning vs calculators / prior models; reporting / applicability / non-use
- `partially addressed`: rebound / washout / provenance; instrumentation and comparability; figures/tables production readiness
- `still open`: human metadata and submission declarations
- `intentionally deferred`: none in the current `P1` pass

## Paper 2

| group | status | what changed | what still blocks final closure |
|---|---|---|---|
| epidemiology and burden | intentionally deferred | `P2` now carries only the minimum burden framing needed to orient the empirical reporting problem and avoid overclaim. | A larger epidemiology block was not pursued because it would distort the paper away from its empirical, release-backed reporting purpose. |
| axial endpoint and normative framing | partially addressed | `P2` now keeps `AL` primary / `SE` secondary explicit and ties endpoint interpretation more tightly to measurement provenance and observational support. | `P2` still does not develop a dedicated normative `AL` framing section analogous to `P1`, because that is not the paper's main task. |
| interventions and heterogeneity | addressed | `P2` now treats modalities through provenance, discontinuation, washout, and interpretive heterogeneity rather than through a flat treated-versus-untreated label. | Final closure depends only on not letting later editorial passes reframe this into therapeutic ranking. |
| rebound / washout / provenance | addressed | `P2` now has explicit manuscript-level treatment of provenance, rebound, discontinuation, washout, and contamination semantics, aligned to the source pack and claims boundary. | No further scientific/editorial closure is needed in prose; final figure instantiation still depends on frozen source artifacts. |
| instrumentation and comparability | addressed | Device comparability, cycloplegia, same-device versus harmonized-device context, and `mixed_unharmonized` exclusions are now visible and tied to the reporting boundary. | Final closure for visuals still depends on the closed acceptance and ranking artifacts, but the manuscript-side remediation is complete. |
| positioning vs calculators / prior models | intentionally deferred | `P2` now distinguishes itself by non-causal, model-conditioned reporting and applicability limits rather than by a dedicated calculators-versus-models section. | A standalone positioning block was not added because it would dilute the paper's empirical reporting focus. |
| reporting / applicability / non-use | addressed | `P2` now makes `research-only`, `observational`, `model-conditioned`, limited applicability, and explicit non-use central to the manuscript and not just to support files. | No additional scientific/editorial blocker remains here; open declarations are tracked separately below. |
| figures/tables production readiness | partially addressed | The current prioritized main-text set now has explicit production specs for `Figure 2`, `Figure 3`, `Figure 4`, `Figure 5`, and `Table 4`. | Final exported/staged assets do not yet exist, and several closed source artifacts referenced by those specs are not repo-visible in the current checkout. |
| human metadata and submission declarations | still open | Freeze and portal-map wording are now clearer about unresolved BMJ-facing declarations and metadata. | Article type, author metadata, ethics/governance wording, funding, COI, data/code access details, AI yes/no placement, and final signer identity remain open and must not be invented. |

### Paper 2 roll-up

- `addressed`: interventions and heterogeneity; rebound / washout / provenance; instrumentation and comparability; reporting / applicability / non-use
- `partially addressed`: axial endpoint and normative framing; figures/tables production readiness
- `still open`: human metadata and submission declarations
- `intentionally deferred`: epidemiology and burden; positioning vs calculators / prior models

## Overall reading of this audit

The main scientific/editorial gaps previously identified for `P1` and `P2` have been substantially remediated at manuscript and packaging level.

What remains open is now concentrated in two areas:

- final figure/table asset export and staging;
- human metadata, declarations, and access/governance details that the repo should not fabricate.

This audit should therefore be read as a remediation audit, not as a statement that either paper is submission-ready for external upload.
