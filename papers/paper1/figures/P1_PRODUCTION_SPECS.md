# P1 Production Specs

## Purpose

Operational production specifications for the current `Paper 1` main-text figure and table set.

These specs are intended to let a human designer, editor, or export tool materialize the planned assets without guessing:

- what each piece must communicate;
- what each piece must not imply;
- which source documents govern the content;
- what still blocks final export.

This file is:

- docs-only;
- editorial-only;
- science-preserving;
- compatible with the current `Vision Research`-facing framing.

It does not:

- create images or tables;
- change numbering;
- authorize new mathematics;
- invent numerics;
- demote `Table 3` or `Table 4` to supplementary material.

## Shared P1 production assumptions

- All `P1` assets remain main-text candidates under the current assembly plan.
- The visual posture must remain `foundational / theoretical / scientific specification`.
- `P1` figures must not resemble validation plots, clinical workflow maps, or routine methods diagrams.
- `P1` tables must stay manuscript-facing and not expand into internal-spec dumps.
- The current repo contains the conceptual source documents needed to brief design, but no final exported assets.

## P1 summary matrix

| item | type | staging priority | conceptual or data-derived | current repo source status | human export still needed | ready for design brief |
|---|---|---|---|---|---|---|
| `Fig 1` | `figure` | `required main-text / high` | `conceptual` | conceptual source docs present locally | `yes` | `yes` |
| `Fig 2` | `figure` | `required main-text / high` | `conceptual` | conceptual source docs present locally | `yes` | `yes` |
| `Fig 3` | `figure` | `required main-text / high` | `conceptual` | conceptual source docs present locally | `yes` | `yes` |
| `Fig 4` | `figure` | `required main-text / high` | `conceptual` | conceptual source docs present locally | `yes` | `yes` |
| `Table 1` | `table` | `required main-text / high` | `conceptual manuscript table` | conceptual source docs present locally | `yes` | `yes` |
| `Table 2` | `table` | `required main-text / high` | `conceptual manuscript table` | conceptual source docs present locally | `yes` | `yes` |
| `Table 3` | `table` | `required main-text / high` | `conceptual manuscript table` | conceptual source docs present locally | `yes` | `yes` |
| `Table 4` | `table` | `required main-text / high` | `conceptual manuscript table` | conceptual source docs present locally | `yes` | `yes` |

## Fig 1

- Purpose: frame the clinical problem and the bounded intended use before the formal model begins.
- Message to reader: pediatric myopia management is a longitudinal structural interpretation problem under sparse and heterogeneous observation, and `Paper 1` addresses that problem as a research-facing scientific specification rather than as validation or treatment recommendation.
- Source artifact(s): `papers/paper1/manuscript/P1_MASTER.md`; `docs/research/PAPER_1_THEORY.md`; `papers/paper1/figures/P1_CAPTIONS.md`; `papers/paper1/figures/P1_FIGURE_INVENTORY.md`.
- Manuscript section served: `Introduction`; `Clinical Problem and Intended Use`; `Epidemiology, Burden, and Windows of Intervention`.
- Exact content blocks:
  1. `Why the problem matters`: rising pediatric burden, heterogeneity, and earlier onset as cumulative structural-risk context.
  2. `What is being interpreted`: sparse serial visits, longitudinal axial growth, refractive readouts, treatment exposure, and heterogeneous protocol context.
  3. `Why structural framing is needed`: `AL` primary structural endpoint; `SE` required secondary clinical output; `high myopia` as risk state and not identical to `pathologic myopia`.
  4. `What the paper is and is not`: mechanistic simulation, constrained inference design, and model-conditioned scenario analysis on one side; no clinical validation, no causal treatment effect, and no therapeutic ranking on the other.
- Must-show labels:
  - `AL primary structural endpoint`
  - `SE required secondary clinical output`
  - `High myopia != pathologic myopia`
  - `Research-facing specification`
  - `Not clinical validation`
- Must-show caveats:
  - school-age relevance is context-setting, not a rigid guideline;
  - heterogeneity is preserved, not collapsed into one average child.
- Must-not-imply interpretations:
  - clinical decision aid;
  - treatment recommendation pathway;
  - screening or triage workflow;
  - proof that the model is already validated.
- Recommended layout: a 3-panel horizontal conceptual figure with a narrow top context ribbon and a narrow bottom non-use strip. The center panel should carry the sparse-longitudinal interpretation problem. The right panel should explicitly separate `intended use` from `non-use`.
- Caption intent: match the current caption that frames the paper as longitudinal structural and refractive interpretation under sparse follow-up, not validation or treatment recommendation.
- Risk of misreading: if illustrated with clinic-style icons or patient-flow arrows, the figure could look like a care pathway or deployment claim.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `only the conceptual spec and manuscript-safe source text; no standalone visual source dataset is needed`.
- Production dependencies:
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
  - `papers/common/FIGURE_STYLE_GUIDE.md`
  - current `P1` caption set
- Export blockers:
  - human illustration/layout choice not yet made;
  - final export format not yet chosen;
  - final staging path unresolved.
- Suggested filename stem: `P1_Fig01_Clinical_Problem_And_Scope`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Fig 2

- Purpose: make the canonical deterministic three-state backbone legible at manuscript scale.
- Message to reader: the canonical scientific core is `x_t = [L_t, C_t, N_t]^T` on a monthly eye-level grid, with `mu_t` as a slow parametric drive rather than a free latent state.
- Source artifact(s): `spec/MATH_MODEL_v1.md`; `docs/adr/ADR-0004-minimal-publicable-dynamics.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md`.
- Manuscript section served: `Canonical State-Space Specification`.
- Exact content blocks:
  1. `State definition block`: show `x_t = [L_t, C_t, N_t]^T` and define each component in one short line.
  2. `Dynamics block`: show the monthly update logic for `L_t`, `C_t`, and `N_t` as a simplified but exact backbone, not a full spec dump.
  3. `Input and reference block`: show `mu_t`, the frozen operating-manifold references, and effective exposure `u_t` entering the canonical dynamics.
  4. `Boundary block`: show the hard monotonicity condition and explicit note that no extra latent states are included in `v1`.
- Must-show labels:
  - `x_t = [L_t, C_t, N_t]^T`
  - `L_t`
  - `C_t`
  - `N_t`
  - `mu_t`
  - `monthly`
  - `eye-level`
  - `effective exposure u_t`
- Must-show caveats:
  - `mu_t` is a slow parametric drive, not directly observed physiology;
  - `v1` uses no extra latent states;
  - the figure is a canonical backbone, not a performance result.
- Must-not-imply interpretations:
  - stochastic or black-box model core;
  - legacy four-state model as canonical;
  - validation of the equations by this figure alone.
- Recommended layout: central state box with three aligned update lanes. Use short side callouts for `mu_t`, operating-manifold references, and the monotonicity constraint. Avoid turning the figure into a wall of equations.
- Caption intent: preserve the caption's emphasis on deterministic state-space backbone, canonical state, and `mu_t` semantics.
- Risk of misreading: if oversimplified, it may erase canonical constraints; if overfilled, it may read like an internal spec diagram instead of a manuscript figure.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `conceptual spec and exact notation are present locally in manuscript/spec files; no external data file is required`.
- Production dependencies:
  - `spec/MATH_MODEL_v1.md`
  - `papers/common/FIGURE_STYLE_GUIDE.md`
  - current `P1` caption set
- Export blockers:
  - human decision on how much equation text to show without overloading the page;
  - final export format and staging path unresolved.
- Suggested filename stem: `P1_Fig02_Canonical_State_Space_Backbone`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Fig 3

- Purpose: show why state, observation, and control semantics must remain separate, especially under orthokeratology and heterogeneous measurement conditions.
- Message to reader: `AL` and `SE` do not carry identical structural meaning, observations are protocol-sensitive, and orthokeratology preserves a direct optical/corneal path that prevents automatic reading of refractive change as structural slowing.
- Source artifact(s): `spec/MATH_MODEL_v1.md`; `spec/POPULATION_LAYER_v1.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md`.
- Manuscript section served: `Axial Length as the Primary Structural Endpoint`; `Measurement and Instrumentation`; `Observation and Control Semantics`.
- Exact content blocks:
  1. `Internal state layer`: `L_t`, `C_t`, `N_t` as internal state.
  2. `Observation layer`: ideal output versus realized visit-level observations, with `AL`, `SER under cycloplegia`, and protocol-sensitive refractive readings separated.
  3. `Control layer`: effective exposure vector `u_t` with adherence-weighted treatment categories and environmental exposure.
  4. `Ortho-k separation block`: separate structural pathway and direct optical/corneal pathway, explicitly tied to `beta_N`.
- Must-show labels:
  - `state != observation`
  - `AL`
  - `SE`
  - `cycloplegia`
  - `device family`
  - `effective exposure`
  - `beta_N direct optical/corneal path`
- Must-show caveats:
  - refractive shift is not automatically structural slowing;
  - device and protocol context matter for measurement interpretation;
  - orthokeratology requires direct optical/corneal semantics.
- Must-not-imply interpretations:
  - causal treatment DAG;
  - refractive improvement equals structural benefit;
  - all observed `SE` carries the same meaning regardless of protocol.
- Recommended layout: stacked 3-layer figure. Put internal state at top, realized observations at right or middle, and controls at bottom or left. The orthokeratology split should be drawn as a labeled branch, not as a stylistic afterthought.
- Caption intent: preserve explicit separation of observation from internal state and the special orthokeratology pathway.
- Risk of misreading: if arrows are unlabeled, the figure can look causal; if the ortho-k branch is visually weak, reviewers may miss the central structural-versus-optical distinction.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `conceptual spec only; the governing semantics are present locally in manuscript and spec files`.
- Production dependencies:
  - `spec/MATH_MODEL_v1.md`
  - `spec/POPULATION_LAYER_v1.md`
  - `papers/common/CROSS_PAPER_TERMINOLOGY.md`
- Export blockers:
  - human layout choice for the observation-versus-control split;
  - final export format and staging path unresolved.
- Suggested filename stem: `P1_Fig03_Observation_And_Control_Semantics`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Fig 4

- Purpose: make the `Regime A/B/C/D` inferential ceiling and model-conditioned counterfactual boundary visible without turning them into a validation ladder.
- Message to reader: data regimes define what may be inferred and what must remain unsupported; counterfactual outputs remain model-conditioned rather than causal.
- Source artifact(s): `spec/INFERENCE_SPEC_v1.md`; `papers/paper1/manuscript/P1_MASTER.md`; `docs/research/PAPER_1_THEORY.md`; `papers/paper1/figures/P1_CAPTIONS.md`.
- Manuscript section served: `Inference Boundary by Regimes A/B/C/D`; `Counterfactual Semantics as Model-Conditioned`.
- Exact content blocks:
  1. `Regime definition block`: `Regime A`, `Regime B`, `Regime C`, `Regime D` with the minimum distinguishing data condition for each.
  2. `Allowed interpretation block`: what each regime may support in manuscript-safe terms.
  3. `Unsupported claim block`: what each regime must not be used to claim.
  4. `Counterfactual boundary block`: model-conditioned scenario semantics, clearly separated from causal inference.
- Must-show labels:
  - `Regime A`
  - `Regime B`
  - `Regime C`
  - `Regime D`
  - `inference boundary`
  - `model-conditioned`
- Must-show caveats:
  - regimes are not a maturity or validation ladder;
  - more observed variables do not automatically equal clinical validation;
  - counterfactuals remain bounded by the model and declared conditioning.
- Must-not-imply interpretations:
  - causal treatment effects;
  - empirical validation tiers;
  - readiness escalation from `A` to `D`.
- Recommended layout: 4-column or 4-row boundary chart with paired `can support` and `must not claim` fields. Avoid arrow ladders or ascending trophy-like layouts.
- Caption intent: preserve the current caption language around inferential boundary and model-conditioned counterfactual boundary.
- Risk of misreading: if rendered as a staircase or progression ladder, reviewers may read `A/B/C/D` as validation maturity.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `conceptual source docs only; no external dataset is needed for the figure`.
- Production dependencies:
  - `spec/INFERENCE_SPEC_v1.md`
  - `papers/common/CROSS_PAPER_TERMINOLOGY.md`
  - current `P1` caption set
- Export blockers:
  - human layout decision needed to avoid ladder rhetoric;
  - final export format and staging path unresolved.
- Suggested filename stem: `P1_Fig04_Inference_And_Counterfactual_Boundary`
- Acceptable file-format options: `.svg`, `.pdf`, `.pptx`, `.key`, `.png`
- Ready for design brief: `yes`

## Table 1

- Purpose: define the canonical state, observations, controls, and key parameter roles in one manuscript-facing reference table.
- Message to reader: `AL` is structurally primary, `SE` is clinically necessary but not structurally equivalent, and the canonical state/control semantics are explicit.
- Source artifact(s): `papers/paper1/manuscript/P1_MASTER.md`; `spec/MATH_MODEL_v1.md`; `papers/paper1/figures/P1_CAPTIONS.md`; `papers/paper1/figures/P1_TABLE_INVENTORY.md`.
- Manuscript section served: `Canonical State-Space Specification`; `Observation and Control Semantics`.
- Exact content blocks:
  1. `State rows`: `L_t`, `C_t`, `N_t`.
  2. `Output and observation rows`: `AL`, ideal `SE`, realized refractive observations under protocol context.
  3. `Control rows`: `u_t` components with short role labels only.
  4. `Key parameter-role rows`: `mu_t`, `q_eff`, `xi`, `beta_C`, `beta_N` with role summaries rather than full derivations.
- Must-show labels:
  - `symbol`
  - `role`
  - `unit`
  - `how to read in Paper 1`
  - `must not be read as`
- Must-show caveats:
  - keep observation rows explicitly protocol-sensitive;
  - keep `beta_C` relative and `beta_N` optical/corneal.
- Must-not-imply interpretations:
  - full internal specification dump;
  - absolute clinical efficacy table;
  - equivalence of `SE` and `AL`.
- Recommended layout: 5 columns. Use grouped row headers for `State`, `Observation`, `Control`, and `Key roles`. Keep cell text short and manuscript-safe.
- Caption intent: match the current caption for canonical state, observations, controls, and key parameter roles.
- Risk of misreading: if too detailed, it becomes a spec appendix; if too compressed, it loses the structural-versus-observational distinction.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual manuscript table`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `conceptual source text is present locally; no separate numeric source dataset is required`.
- Production dependencies:
  - `spec/MATH_MODEL_v1.md`
  - `papers/common/FIGURE_STYLE_GUIDE.md`
  - current `P1` caption set
- Export blockers:
  - final table layout and export format unresolved;
  - human decision needed on whether equations appear in cell text or only in manuscript prose.
- Suggested filename stem: `P1_Table01_Canonical_State_Outputs_Controls`
- Acceptable file-format options: `.docx`, `.xlsx`, `.pdf`, `.svg`, `.pptx`
- Ready for design brief: `yes`

## Table 2

- Purpose: summarize the frozen population layer as an operating point and make its reading rules explicit.
- Message to reader: the `v1` population layer is a frozen operating point for reproducible simulation and constrained inference, not an external clinical norm or universal percentile atlas.
- Source artifact(s): `spec/POPULATION_LAYER_v1.md`; `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`; `papers/paper1/figures/P1_CAPTIONS.md`.
- Manuscript section served: `Normative Axial-Length Framing`; `Population Layer as Frozen Operating Point`.
- Exact content blocks:
  1. `Reference families`: `L_em(a)`, `g_em(a)`, `SE_em(a)`, `n_ref(a,K)`.
  2. `Frozen dynamic terms`: `gamma_L`, `rho_C`, `rho_N`, `lambda_mu`, `kappa_N`.
  3. `Treatment signatures`: `beta_C`, `beta_N`.
  4. `Reading rules`: operating point, not clinical norm; relative signature, not absolute efficacy; orthokeratology direct optical/corneal channel remains explicit.
- Must-show labels:
  - `frozen`
  - `operating point`
  - `how to read`
  - `must not be read as`
  - `not an external clinical norm`
- Must-show caveats:
  - percentiles and reference curves are contextual, not universal;
  - `beta_C` is relative and adimensional;
  - `beta_N` is not a structural efficacy term.
- Must-not-imply interpretations:
  - normative atlas;
  - universal cutoff system;
  - validated external population truth.
- Recommended layout: 4 columns with grouped rows. Reserve one full column for `must not be read as` so the boundary is visible in main text.
- Caption intent: preserve the caption's emphasis on frozen population layer and reading rules.
- Risk of misreading: if only the left half of the table is visible, reviewers may read it as a norm table unless the reading-rule column is equally prominent.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual manuscript table`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `conceptual source docs are present locally; final table should not depend on unstated numeric extraction in this pass`.
- Production dependencies:
  - `spec/POPULATION_LAYER_v1.md`
  - `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
- Export blockers:
  - human decision on whether to include symbolic examples only or symbolic plus short role phrases;
  - final export format and staging path unresolved.
- Suggested filename stem: `P1_Table02_Frozen_Operating_Point`
- Acceptable file-format options: `.docx`, `.xlsx`, `.pdf`, `.svg`, `.pptx`
- Ready for design brief: `yes`

## Table 3

- Purpose: keep the `Paper 1` truth hierarchy explicit in main text.
- Message to reader: `established evidence`, `working hypothesis`, `design decision`, and `speculation / not permitted` are distinct and must not be rhetorically merged.
- Source artifact(s): `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`; `papers/paper1/figures/P1_CAPTIONS.md`; `papers/paper1/figures/P1_TABLE_INVENTORY.md`.
- Manuscript section served: `Claims Permitted / Claims Not Permitted`.
- Exact content blocks:
  1. `Established evidence` rows with manuscript-safe examples.
  2. `Working hypothesis` rows with bounded language.
  3. `Design decision` rows with repository-canon examples.
  4. `Speculation / not permitted` rows with explicit non-claims such as clinical validation, causal effects, therapeutic superiority, and universal norms.
- Must-show labels:
  - `Established evidence`
  - `Working hypothesis`
  - `Design decision`
  - `Speculation / not permitted`
- Must-show caveats:
  - truth status is part of the paper's argument, not an editorial afterthought;
  - the table is not a compliance badge or maturity scorecard.
- Must-not-imply interpretations:
  - full compliance checklist;
  - proof of validation;
  - strength ranking between treatment modalities.
- Recommended layout: 3 columns with grouped row sections. Suggested columns are `truth status`, `manuscript-safe claim examples`, and `must not be upgraded to`.
- Caption intent: preserve the current caption that organizes the claims boundary by truth status.
- Risk of misreading: if shown with checkmarks and red Xs, the table can resemble a compliance or approval checklist rather than a claims-boundary device.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual manuscript table`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `conceptual source docs are present locally; no standalone dataset is required`.
- Production dependencies:
  - `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`
  - `papers/common/CROSS_PAPER_TERMINOLOGY.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
- Export blockers:
  - human editorial decision on final row compression to journal-safe length;
  - final export format and staging path unresolved.
- Suggested filename stem: `P1_Table03_Claims_Boundary_Truth_Hierarchy`
- Acceptable file-format options: `.docx`, `.xlsx`, `.pdf`, `.svg`, `.pptx`
- Ready for design brief: `yes`

## Table 4

- Purpose: keep limitations and falsifiers visible as part of the main scientific boundary of `Paper 1`.
- Message to reader: the framework is intentionally bounded, and the paper states in advance which future empirical findings would count against the adequacy of the current formulation.
- Source artifact(s): `papers/paper1/manuscript/P1_MASTER.md`; `docs/research/PAPER_1_THEORY.md`; `spec/INFERENCE_SPEC_v1.md`; `papers/paper1/figures/P1_CAPTIONS.md`.
- Manuscript section served: `Limitations and Falsifiers`.
- Exact content blocks:
  1. `Limitations` rows: sparse-data tractability remains a hypothesis, transportability unresolved, operating-point recalibration still needed, refractive interpretation depends on provenance and protocol quality.
  2. `Falsifiers` rows: nonpositive effective feedback, systematic need for axial shortening, absence of structural signal despite informative treatment changes, and excessive reliance on `N_t` outside expected optical contexts.
  3. `Consequence` column: what each limitation or falsifier would mean for the framework.
  4. `Main-text status` note: why this table stays in main text rather than hidden in optional material.
- Must-show labels:
  - `limitation`
  - `falsifier`
  - `why it matters`
  - `what would count against the framework`
- Must-show caveats:
  - the table is non-empirical and non-promotional;
  - falsifiers are scientific boundary conditions, not bug tickets.
- Must-not-imply interpretations:
  - prospective validation already performed;
  - empirical failure analysis already completed;
  - optional appendix material.
- Recommended layout: 4 columns with row grouping by `Limitation` and `Falsifier`. Keep the falsifier column concrete and short.
- Caption intent: preserve the current caption language around bounded scope and future findings that would count against the formulation.
- Risk of misreading: if the table looks like a software issue log or risk register, it loses its manuscript function as a scientific boundary device.
- Staging priority: `required main-text / high`.
- Conceptual or data-derived: `conceptual manuscript table`.
- Human export still needed: `yes`.
- Current repo already contains the source data or only the conceptual spec: `conceptual source docs are present locally; no separate data file is required`.
- Production dependencies:
  - `docs/research/PAPER_1_THEORY.md`
  - `spec/INFERENCE_SPEC_v1.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
- Export blockers:
  - human editorial compression for journal-fit length;
  - final export format and staging path unresolved.
- Suggested filename stem: `P1_Table04_Limitations_And_Falsifiers`
- Acceptable file-format options: `.docx`, `.xlsx`, `.pdf`, `.svg`, `.pptx`
- Ready for design brief: `yes`
