# Final Editorial Pre-Submission Review

## Scope

This note is a final editorial review of `P1` and `P2` before external submission packaging.
It is not a readiness declaration for upload.
Any item still dependent on human metadata, governance wording, or final figure/table export remains open.

## Final Abstracts

### P1: `Vision Research`

Pediatric myopia progression is a longitudinal structural problem in which axial growth, refractive readouts, treatment exposure, and measurement provenance are not interchangeable. We formulate pediatric axial myopia as a deterministic monthly state-space system with canonical eye-level state `x_t = [L_t, C_t, N_t]^T`, axial length `L_t` in millimeters as the primary structural endpoint, spherical equivalent as a required secondary output, and orthokeratology represented with a direct optical/corneal channel separate from structural slowing. Effective controls `u_t` encode adherence-weighted treatment and environmental exposure, while a provenance-aware observation layer keeps device context, cycloplegia, and post-orthokeratology refractive contamination explicit. The framework defines admissible states, invariants, regime-dependent observability and identifiability assumptions, and set-valued inference when sparse longitudinal data do not support a unique child-level parameterization. Scenario analysis is model-conditioned rather than causal and may abstain when provenance, observability, or identifiability are insufficient. Multimodal inputs are restricted to initialization or observational restriction and do not replace the three-state dynamics. The contribution is a mathematically explicit and empirically challengeable formulation for longitudinal pediatric myopia analysis, rather than a validation report, a therapeutic ranking engine, or a clinically ready decision system.

### P2: `BMJ Open Ophthalmology`

#### Background

Observational pediatric myopia care generates longitudinal data under treatment switching, discontinuation, orthokeratology-related washout, incomplete adherence evidence, and heterogeneous measurement provenance. If these conditions are compressed or hidden, replay and ranking outputs can be overinterpreted.

#### Methods

This original research paper reports a frozen empirical package using STROBE and RECORD as the primary reporting frames and TRIPOD/TRIPOD+AI only as partial lenses for outcome definition, applicability, and limitations. Eye-level episodes encoded treatment provenance, adherence evidence, switching, washout, contamination, device family, and cycloplegia status. Replay windows were constructed deterministically at 12-month, 24-month, and 36-month horizons. Operational states were reported as evaluable, gray zone/human review, blocked, not-run, or insufficient evidence. Axial length remained the primary structural endpoint and spherical equivalent remained the required secondary output. Ranking stability was evaluated only within replay-eligible windows as a model-conditioned robustness layer.

#### Results

The frozen release yielded a bounded reporting surface rather than a single analytic cohort. Provenance determined replay eligibility, orthokeratology-related washout and measurement lineage remained explicit interpretation constraints, and blocked or insufficient strata remained visible in the main results. Caveat-heavy outputs were retained as gray-zone/human-review results rather than promoted into clean evaluable claims. Ranking outputs remained replay-qualified and stratum-specific.

#### Conclusions

This paper provides a conservative observational-reporting account of a frozen pediatric myopia digital-twin release. It does not estimate causal treatment effects, establish therapeutic superiority, or support clinical readiness; rather, it shows how provenance, replay eligibility, operational states, and model-conditioned ranking can be reported without hiding unsupported windows or governance constraints.

## P1 Keywords

- `pediatric myopia`
- `axial length`
- `digital twin`
- `state-space model`
- `set-valued inference`
- `observability`
- `identifiability`

## Editorial Gap Checklist

### P1

| group | status | gap to close before external submission |
|---|---|---|
| metadata | `open` | Final authors, affiliations, corresponding author, preprint status, funding, COI, acknowledgements, and final running metadata remain pending in [P1_TITLE_PAGE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_TITLE_PAGE.md). |
| ethics | `open` | Even if `P1` is theoretical, the journal-facing ethics or human-participant statement still needs explicit final wording rather than silent omission. |
| data sharing | `open` | Repository URL, release tag, archive identifier, and exact access posture remain unresolved in [P1_DATA_CODE_AVAILABILITY_DRAFT.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md). |
| PPI | `open` | No explicit patient and public involvement statement was found locally; if none applies, the manuscript package should still say so explicitly if the journal expects it. |
| CRediT | `open` | CRediT roles are still template-only in [AUTHORSHIP_AND_CREDIT.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/common/AUTHORSHIP_AND_CREDIT.md). |
| AI use disclosure | `open` | A valid common template exists in [AI_USE_DISCLOSURE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/common/AI_USE_DISCLOSURE.md), but final yes/no usage confirmation and journal placement remain pending. |
| figures/tables | `open` | Figures and tables are now well specified conceptually, but final exported assets are still missing. `Table 3` and `Table 4` must remain in main text. |

### P2

| group | status | gap to close before external submission |
|---|---|---|
| metadata | `open` | Final authorship, affiliations, corresponding author details, funding, COI, acknowledgements, and article-type confirmation remain pending in [P2_TITLE_PAGE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_TITLE_PAGE.md). |
| ethics | `open` | Final institutionally accurate ethics / IRB / governance wording remains pending in [P2_TITLE_PAGE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_TITLE_PAGE.md) and should not be inferred. |
| data sharing | `open` | Final repository or archive route, release identifier, access posture, and governance wording remain unresolved in [P2_DATA_CODE_AVAILABILITY_DRAFT.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md). |
| PPI | `open` | No explicit PPI statement was found locally. If there was no patient/public involvement, that should be stated directly rather than omitted. |
| CRediT | `open` | Final author-contribution wording remains pending human confirmation. |
| AI use disclosure | `open` | Common disclosure text exists, but final yes/no confirmation and manuscript-versus-cover-letter placement remain unresolved. |
| figures/tables | `open` | Main-text figure/table selection is narrowed but not fully exported. `Figure 5` must keep caveats and abstention visually explicit to avoid league-table misreading. |

## Probable Reviewer Objections And Preventive Responses

### P1

| probable objection | preventive response |
|---|---|
| `This is still a framework paper, not a mathematical contribution.` | Keep the formal objects visible early: `x_t`, `u_t`, `y_t`, `theta`, units, admissible set, observation operator, regime-specific identifiability, propositions, and verifiable predictions. |
| `The model overstates what can be inferred under sparse data.` | Retain set-valued inference, abstention, and regime ceilings in abstract, Results-equivalent prose, and limitations. Do not let point-estimate language dominate. |
| `Orthokeratology effects are being structurally overread.` | Keep the direct optical/corneal `beta_N` channel explicit wherever `SER` is discussed, and preserve the proposition that refractive change under ortho-k is not structurally identifying by itself. |
| `The normative axial-length layer looks like a clinical rule.` | Keep `operating point` and percentiles framed as age-indexed references, not mandatory thresholds or universal cutoffs. |
| `This sounds too close to a decision-support or ranking paper.` | Preserve the non-claims: no clinical validation, no causal treatment effects, no therapeutic superiority, no clinical readiness. |

### P2

| probable objection | preventive response |
|---|---|
| `This is a release note, not original research.` | Keep IMRAD discipline, explicit study design, frozen data source, cohort definition, episode ontology, replay-window construction, operational states, endpoints, and sensitivity analyses in `Methods` and `Results`. |
| `Replay and ranking are being overread as causal or comparative.` | Keep replay described as observational and model-conditioned, and keep ranking strictly limited to replay-eligible windows with caveats, blocked states, and gray-zone outputs visible. |
| `Operational safety sounds like patient-safety evidence.` | Use `operationally safe reporting` or `conservative reporting boundary` where possible, and avoid implying adverse-event or clinical-safety evaluation. |
| `Blocked states are editorial clutter.` | State explicitly that blocked, not-run, and insufficient-evidence states are part of the empirical result surface, because they define where interpretation is unsupported. |
| `Measurement comparability and provenance are being treated as secondary details.` | Keep device lineage, cycloplegia, washout, contamination, and provenance completeness in the main text and main figures/tables, not in supplementary escape routes. |

## Overclaim Watchlist

| paper | location | phrase to watch | why it risks sounding too strong | safer wording |
|---|---|---|---|---|
| `P1` | [P1_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_MASTER.md) | `falsifiable mathematical contribution` | defensible, but can sound stronger than current empirical support if repeated too often without caveats | `mathematically explicit and empirically challengeable formulation` |
| `P1` | [P1_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper1/manuscript/P1_MASTER.md) | `regime-specific observability ceilings` | technically valid, but should remain framed as assumptions or bounds under the stated observation model | `regime-dependent observability and identifiability assumptions` |
| `P2` | [P2_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_MASTER.md) | `operational safety` | can be misread as patient-safety evidence rather than reporting discipline | `operationally safe reporting` or `conservative reporting boundary` |
| `P2` | [P2_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_MASTER.md) | `operationally safe reporting surface` | still slightly promotional if not tied to blocked states and gray-zone outputs | `conservatively bounded reporting surface` |
| `P2` | [P2_MASTER.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_MASTER.md) | `ranking stability` | acceptable only if replay eligibility, abstention, and non-superiority caveats remain adjacent | `ranking stability within replay-eligible windows` |

## Submission Note

This review measures editorial and claims readiness, not final portal readiness.
Neither paper should be marked `submission-ready` for external upload until human metadata, declarations, and final figure/table assets are closed.
