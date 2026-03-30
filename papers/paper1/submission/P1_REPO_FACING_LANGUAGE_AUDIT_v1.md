# P1 Repo-Facing Language Audit v1

## Purpose

Audit the active `P1_v2` manuscript for repository-facing language and classify each occurrence for editorial handling under point 4.

This audit is editorial only.
It does not reopen equations, proofs, bibliography, or scientific claim boundaries.

## Evidence Established

- The main text still contained multiple repository-facing references before this pass:
  - internal version tags such as `P1_v2` in narrative prose and captions;
  - direct mentions of `repo`, `runtime`, and `public v1 runtime`;
  - machine-readable status names and JSON filenames in the discussion and software-companion section;
  - ancillary-pack labels and metadata filenames in the software-companion section;
  - explicit repository paths and test filenames in Appendix B and Appendix C.
- The highest editorial pressure points were the priority surfaces named for point 4:
  - `papers/paper1/p1_v2/sections/02_introduction_scope.tex`
  - `papers/paper1/p1_v2/sections/07_falsifiability_limitations.tex`
  - `papers/paper1/p1_v2/sections/08_discussion.tex`
  - `papers/paper1/p1_v2/sections/09_software_companion.tex`
  - `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex`
  - `papers/paper1/p1_v2/sections/12_appendix_crosswalk.tex`
- Additional main-text residues in Sections 2 through 5 were mostly phrasing-level uses of `repo` or `runtime`, not scientific dependencies, and could be rewritten generically without changing mathematical content.

## Working Hypothesis

- The manuscript remains fully auditable if the main text keeps only bounded companion-language and plain-language availability boundaries, while appendix and ancillary surfaces retain the repository-specific detail.
- Appendix B can remain a short audit bridge even if exact repository paths are removed from the prose and delegated to governed companion materials.

## Design Decision

- Classify each repository-facing reference into one of:
  - `keep_in_main_text`
  - `move_to_appendix`
  - `move_to_ancillary_only`
  - `rewrite_generically`
  - `remove_as_editorial_noise`
- Apply the strongest cleanup in the main narrative.
- Keep Appendix B as a short availability annex with bounded audit labels.
- Keep Appendix C as a compact crosswalk summary without raw filenames or test inventories.

## Speculation

- A future journal-specific submission package may still request more explicit software or supplementary-path wording, but that is a later assembly issue, not part of point 4.

## Classification Table

| surface | repo-facing reference found | category | editorial action |
|---|---|---|---|
| `P1_v2_main.tex` | `Companion artifact note` | `keep_in_main_text` | keep as a short companion teaser because it frames auditability and non-claims without inventory detail |
| `02_introduction_scope.tex` | narrative use of `P1_v2` as manuscript identity | `rewrite_generically` | rewrite as `this manuscript` or `the manuscript` |
| `02_introduction_scope.tex` | `P1 ancillary pack`, `credibility evidence pack`, `frozen-prior lineage manifests`, `pilot/site/device and multimodal governance documents` listed in main text | `rewrite_generically` | collapse into plain-language `governed companion materials` categories |
| `03_canonical_state_space.tex` | `canonical runtime` | `rewrite_generically` | rewrite as `canonical formulation` |
| `03_canonical_state_space.tex` | `runtime` in time-basis and interpolation prose | `rewrite_generically` | rewrite as formulation-wide or manuscript-wide operational language |
| `03_canonical_state_space.tex` | `repo` in frozen population prose | `rewrite_generically` | remove repo framing and keep scientific/unit semantics only |
| `04_observation_treatment_semantics.tex` | `repo has already closed... executable policy surfaces` | `rewrite_generically` | retain governed-policy meaning without repo wording |
| `04_observation_treatment_semantics.tex` | `repo now distinguishes...` | `rewrite_generically` | rewrite as observational framework language |
| `04_observation_treatment_semantics.tex` | `closed repo posture` | `rewrite_generically` | rewrite as `closed claim boundary` |
| `05_inferential_boundary.tex` | `used by the repo` | `rewrite_generically` | rewrite as formulation-wide operational language |
| `05_inferential_boundary.tex` | `In repo terms` | `rewrite_generically` | rewrite as `Operationally` |
| `05_inferential_boundary.tex` | `public runtime` | `rewrite_generically` | rewrite as `reporting layer` |
| `05_inferential_boundary.tex` | `current repo contract` | `rewrite_generically` | rewrite as `current inferential contract` |
| `05_inferential_boundary.tex` | user-facing reporting tokens for individualized-fit/data-quality failure | `rewrite_generically` | keep the distinction but remove raw status-token wording from the main text |
| `06_scenarios_multimodal_boundary.tex` | `Scenario analysis in this repo` | `rewrite_generically` | rewrite as framework language |
| `06_scenarios_multimodal_boundary.tex` | `canonical runtime` in counterfactual prose | `rewrite_generically` | rewrite as formulation language |
| `06_scenarios_multimodal_boundary.tex` | `runtime may emit` | `rewrite_generically` | rewrite as computation/reporting phrasing |
| `06_scenarios_multimodal_boundary.tex` | `current repo posture` | `rewrite_generically` | rewrite as governed-boundary language |
| `06_scenarios_multimodal_boundary.tex` | `research_only` and `authorized_research_only` tokens in main text | `rewrite_generically` | replace with prose such as `research-only` and `research-only gate` |
| `07_falsifiability_limitations.tex` | `repo now makes that challenge surface...` | `rewrite_generically` | rewrite as framework/scientific-formulation language |
| `07_falsifiability_limitations.tex` | `The repo therefore treats...` | `rewrite_generically` | rewrite as framework language |
| `07_falsifiability_limitations.tex` | `current repo posture instead predicts...` | `rewrite_generically` | rewrite as current formulation language |
| `07_falsifiability_limitations.tex` | `blocked elsewhere in the repo posture` | `rewrite_generically` | rewrite as outside the current claim surface |
| `08_discussion.tex` | `P1_v2` in narrative prose and captions | `rewrite_generically` | rewrite as `this manuscript` except where version identity is genuinely needed elsewhere |
| `08_discussion.tex` | `machine-readable and reproducible`, `repo supports`, `contracts, tests` in narrative | `rewrite_generically` | keep auditability but remove repository-operations tone |
| `08_discussion.tex` | `COU_CLINICAL_DECISION_SUPPORT`, `COU_PILOT_DATA_INGESTION`, `internal_research_v1_non_clinical` in main text | `move_to_appendix` | replace with plain-language boundary statements in the discussion; keep exact labels in audit surfaces |
| `08_discussion.tex` | `archive_readiness_status_v1.json`, `public_release_candidate_status_v1.json` in main text | `move_to_appendix` | replace with plain-language archive/public-release posture in discussion; exact tokens stay in Appendix B and ancillary |
| `08_discussion.tex` | `repo already validates...`, `public v1 runtime uses...` in truth-status table | `rewrite_generically` | rewrite as manuscript- or version-facing scientific language |
| `08_discussion.tex` | `repo still marks as blocked` in claims-boundary table | `rewrite_generically` | rewrite as governed availability record language |
| `09_software_companion.tex` | `CITATION.cff`, `codemeta.json` in main text | `rewrite_generically` | replace with `standard citation and software-metadata records` |
| `09_software_companion.tex` | `P1 ancillary pack`, `credibility evidence pack`, `release-posture and context-of-use contracts`, `frozen-prior lineage manifests` as inventory list | `rewrite_generically` | keep categories but remove file- and pack-like tone |
| `09_software_companion.tex` | direct JSON-status wording in main text | `move_to_appendix` | replace with plain-language archive/public-release posture in main text |
| `09_software_companion.tex` | `COU_CLINICAL_DECISION_SUPPORT` in main text | `move_to_appendix` | replace with plain-language blocked clinical-decision-support statement |
| `09_software_companion.tex` | `research_only` and `non_causal` in main text | `rewrite_generically` | replace with `research-only` and `non-causal` prose |
| `09_software_companion.tex` | `Current repo status` table header | `rewrite_generically` | change to `Current posture` |
| `11_appendix_artifacts.tex` | `P1_v2` in appendix prose | `rewrite_generically` | replace with `this manuscript` |
| `11_appendix_artifacts.tex` | long list of repository paths in `Extended companion version` | `move_to_ancillary_only` | replace appendix list with plain-language pointer to governed companion materials |
| `11_appendix_artifacts.tex` | exact audit labels such as `metadata_ready_not_archivable`, `release_candidate_blocked`, `authorized_research_only` | `keep_in_main_text` | keep in Appendix B only as the bounded audit bridge |
| `12_appendix_crosswalk.tex` | explicit repository filenames for the complete crosswalk | `move_to_ancillary_only` | point generically to governed companion materials instead |
| `12_appendix_crosswalk.tex` | `Primary repo anchors` column | `rewrite_generically` | replace with `Primary governed surface` |
| `12_appendix_crosswalk.tex` | test filenames row by row | `move_to_ancillary_only` | replace with generic `Audit route` descriptions |
| `12_appendix_crosswalk.tex` | `machine-readable crosswalk` emphasis in caption | `rewrite_generically` | keep governed/audit framing without raw repository-contract emphasis |

## Residuals To Keep Intentionally

- `Myopia Digital Twin`
- `version 0.1.0`
- `governed companion artifacts` / `governed companion materials`
- `Appendix~\ref{app:artifacts}` and `Appendix~\ref{app:crosswalk}`
- bounded audit labels in Appendix B:
  - `metadata_ready_not_archivable`
  - `release_candidate_blocked`
  - `blocked`
  - `partial`
  - `authorized_research_only`
