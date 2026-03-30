# Plans

## Purpose

This file is the lightweight prompt queue and id registry for Codex work in this repo.

Read it before every task together with:

- `AGENTS.md`
- `docs/implementation/CODEX_EXECUTION_LEDGER.md`

## Prompt Id Convention

Use:

- `P001`, `P002`, `P003`, ...
- followed by a short uppercase slug when useful

Example:

- `P001_PROTOCOL_SMOKE_ON_NEXT_REAL_TASK`

## Terminal States

Each prompt must end with exactly one of:

- `GO_NEXT_PROMPT`
- `REPEAT_CURRENT_PROMPT_WITH_REFINED_SCOPE`
- `STOP_FOR_HUMAN_REVIEW`

Each prompt must also recommend exactly one `next_prompt_id`.

## Execution Discipline

Every future prompt in this repo must:

1. read `AGENTS.md`, `PLANS.md` and `docs/implementation/CODEX_EXECUTION_LEDGER.md`;
2. do a brief preflight;
3. fix only direct blockers and low-churn in-scope extras;
4. cap opportunistic improvements at `3`;
5. log out-of-scope items as deferred;
6. run relevant tests;
7. run the full suite if contracts, schemas or public CLI are touched;
8. self-review the diff;
9. close with one terminal state and one next prompt id.

## Active Queue

### P001_PROTOCOL_SMOKE_ON_NEXT_REAL_TASK

- `goal`: execute the next real repo task under the new protocol and verify that preflight, bounded scope, ledger update and single-step handoff are all respected.
- `entry_rule`: choose a real scoped task, not a meta-workflow task.
- `success_rule`:
  - the prompt starts with the required read stack;
  - emits a brief preflight;
  - performs at most 3 opportunistic improvements;
  - updates the ledger;
  - ends with exactly one terminal state and one `next_prompt_id`.
- `do_not_expand_into`:
  - repo-wide refactors;
  - science changes;
  - opportunistic backlog cleanup outside the touched surface.

### P002_CANONICAL_CONTRACT_CUTOVER

- `goal`: cut over the public patient reporting path to the canonical counterfactual/reporting contract and retire legacy user-facing status semantics from the default CLI path.
- `entry_rule`: treat this as a contract cutover task, not a science or model task.
- `success_rule`:
  - `report_patient` emits the canonical contract;
  - schemas/examples/tests/docs are updated in the same pass;
  - legacy compatibility is explicit and narrow;
  - full suite is run because contracts and public CLI are touched.
- `do_not_expand_into`:
  - legacy deletion beyond what is needed for cutover;
  - new ranking science or threshold policy;
  - Paper 2 governance redesign outside touched contract surfaces.

### P003_LEGACY_RELEASE_GATE_QUARANTINE

- `goal`: make legacy quarantine explicitly auxiliary to v1 release posture and remove remaining release/gating ambiguity after the public contract cutover.
- `entry_rule`: workflow/governance task only; do not reopen the reporting contract unless a blocker is discovered.
- `success_rule`:
  - release docs clearly separate `v1-core gates` from `legacy regression checks`;
  - legacy fallback semantics are documented or blocked where needed;
  - deferred legacy debt is explicit and bounded.
- `do_not_expand_into`:
  - model changes;
  - registry sync work;
  - Paper 2 quantitative threshold policy redesign.

### P004_PILOT_GRADE_QC_RELEASE_GATE_CLOSURE

- `goal`: wire the new machine-readable release gates into pilot-grade provenance and QC so canonical clinical intake, blocking, and release posture are enforced from `io/` through reporting.
- `entry_rule`: governance and QC integration only; do not reopen population priors, equations, or external validation.
- `success_rule`:
  - mandatory provenance fields and blocker classes from `release_gate_registry_v1.json` are enforced or cross-checked in `io/` and reporting-adjacent gates;
  - pilot-grade blockers are surfaced consistently in public outputs and release-facing checks;
  - tests and docs are updated together and full suite is run if public contracts move.
- `do_not_expand_into`:
  - recalibration of population priors;
  - new multimodal science;
  - broad Paper 2 threshold redesign.

### P005_PAPER2_ARTIFACT_GOVERNANCE_CLOSURE

- `goal`: tighten Paper 2 release artifacts so bundle assembly, manifests, thresholds, and fallback semantics are governed by one explicit release posture with legacy escape hatches removed or quarantined.
- `entry_rule`: artifact-governance task only; do not reopen pilot clinical intake or core reporting contracts unless a direct blocker is found.
- `success_rule`:
  - Paper 2 release builders and acceptance assembly consult one canonical governance surface;
  - `legacy_flat_fallback` is either blocked for release or isolated as explicit non-release compatibility;
  - release-facing docs/tests/manifests are updated together and full suite is run if public artifact contracts move.
- `do_not_expand_into`:
  - new benchmark science;
  - new clinical thresholds presented as evidence;
  - external data ingestion or validation work.

### P006_RELEASE_BUNDLE_SCHEMA_HARDENING

- `goal`: harden the new Paper 2 release bundle with machine-readable schema/contract validation and align it with the existing Paper 2 artifact-governance surface.
- `entry_rule`: release-bundle contract task only; do not reopen benchmark science, cohort design, or public patient-reporting contracts.
- `success_rule`:
  - the release bundle has an explicit schema or contract registry entry;
  - manifests are validated rather than only written;
  - any remaining governance drift with existing Paper 2 release builders is either resolved or logged as deferred;
  - tests/docs are updated together and full suite is run if public artifact contracts move.
- `do_not_expand_into`:
  - recalibration of synthetic cohorts;
  - new benchmark slices or metrics;
  - external data registry work.

### P007_GENERATION_R_TARGET_PREP

- `goal`: prepare the next highest-priority real-world target after ACES with conservative, source-backed ingestion planning and placeholder contracts, without claiming access or downloading protected data.
- `entry_rule`: external-data preparation only; stay on `Generation R` and adjacent registry/docs surfaces unless a direct blocker is found.
- `success_rule`:
  - `Generation R` has an ingestion-plan doc and any placeholder assets justified by verified public sources;
  - docs, `registry.yaml`, and tests stay in sync;
  - no access route is overstated beyond published collaboration language.
- `do_not_expand_into`:
  - real data download or de-identification workflows;
  - therapeutic benchmarking redesign for other cohorts;
  - broad external-registry refactors beyond the touched target.

### P008_RELEASE_POSTURE_REBASELINE

- `goal`: reconcile the release-blocker audit, execution ledger, and active release posture so the repo can explicitly certify whether any `P0` blockers remain before opening new research-side surfaces.
- `entry_rule`: governance/audit task only; do not open new feature work unless the rebaseline itself proves the release preconditions are met.
- `success_rule`:
  - `RELEASE_BLOCKERS_AUDIT_v1.md` is refreshed against the current repo state;
  - `CODEX_EXECUTION_LEDGER.md` states explicitly whether `P0` blockers remain;
  - the repo has a clear go/no-go statement for opening new research-only optional layers.
- `do_not_expand_into`:
  - multimodal feature implementation;
  - scientific spec changes;
  - external data ingestion work.

### P009_PAPER2_BUNDLE_CONTRACT_HARDENING

- `goal`: harden the governed Paper 2 release bundle into an explicitly validated contract surface and reduce residual governance ambiguity around bundle schemas/manifests.
- `entry_rule`: Paper 2 release-bundle contract task only; do not reopen benchmark science, pilot ingestion, or multimodal optional layers.
- `success_rule`:
  - the release bundle has an explicit machine-readable contract/schema posture beyond code-only conventions;
  - bundle manifests and validation rules are aligned with current release posture artifacts;
  - tests/docs are updated together without changing benchmark science.
- `do_not_expand_into`:
  - new benchmark slices;
  - clinical-threshold invention;
  - external-data registry work.

### P010_LEGACY_RELEASE_PATH_ISOLATION

- `goal`: isolate remaining legacy release-path leakage from the current v1 machine-readable release posture if legacy ambiguity becomes the main remaining `P0` blocker again.
- `entry_rule`: legacy/release-doc isolation only; do not reopen core reporting contracts unless a direct contradiction is found.
- `success_rule`:
  - old rc1 release docs and manifests no longer blur the current v1 posture;
  - legacy compatibility remains explicit but non-blocking for current release certification.
- `do_not_expand_into`:
  - new runtime features;
  - science/model edits;
  - dataset-adapter work.

### P011_RELEASE_GATE_RUNNER_LOCAL_FIRST

- `goal`: add a local-first release-gate runner that executes the current machine-readable release posture against the repo outputs before any wider automation is considered.
- `entry_rule`: governance runner task only; do not reopen bundle science, dataset adapters, or multimodal optional layers unless a direct gate-contract contradiction is found.
- `success_rule`:
  - current release-gate registries and posture artifacts can be executed through one local runner entrypoint;
  - the runner fails closed on missing governed artifacts or blocked contexts of use;
  - docs/tests are updated together without inventing new clinical readiness.
- `do_not_expand_into`:
  - CI orchestration;
  - benchmark redesign;
  - clinical decision support claims.

### P012_GENERATION_R_TARGET_PREP

- `goal`: prepare `Generation R` as the next high-priority real-data target now that the repo has a repeatable local release-gate runner and stable machine-readable release posture.
- `entry_rule`: external-data preparation only; stay on `Generation R`, adjacent registry/docs placeholders, and source-backed access planning unless a direct blocker is found.
- `success_rule`:
  - `Generation R` has a conservative ingestion-plan surface with no overstated access;
  - registry/docs/tests stay synchronized;
  - no protected data is downloaded or implied as already available.
- `do_not_expand_into`:
  - new release-gate runner features;
  - therapeutic benchmarking redesign for other cohorts;
  - real-data ingestion of protected records.

### P013_OPTIONAL_MULTIMODAL_RAW_TRANSLATOR_RECHECK

- `goal`: re-check whether the optional research-only raw-multimodal-to-restriction-hints layer can now proceed under the current explicit release posture and stable gate runner.
- `entry_rule`: optional research-layer check only; do not reopen external-data prep, release-gate runner work, or core-dynamics surfaces unless a direct blocker is found.
- `success_rule`:
  - confirm the precondition remains satisfied under the machine-readable release posture and local runner;
  - if satisfied, implement only the minimal research-only translator surface promised by the prompt;
  - if not satisfied, redirect cleanly back to the actual blocker without opening feature work.
- `do_not_expand_into`:
  - new dataset adapters;
  - clinical claims or multimodal dynamics;
  - CI/release automation work.

### P014_PRIOR_NUMERIC_TRACEABILITY_HARDENING

- `goal`: harden frozen-prior numeric traceability into a stronger release-facing audit surface before opening new raw multimodal translation work that would depend on those same frozen terms.
- `entry_rule`: provenance / governance task only; do not implement a raw multimodal translator, change core dynamics, or reopen pilot science beyond what is needed to close traceability evidence.
- `success_rule`:
  - the repo states explicitly what counts as strong numeric traceability for frozen priors and derived terms;
  - residual gaps between machine-readable provenance, release posture, and release-facing packaging are either closed or narrowed with explicit bounded debt;
  - docs/tests/artifacts stay aligned without inventing new scientific claims or external validation.
- `do_not_expand_into`:
  - raw OCT / fundus / contour translators;
  - new multimodal parameter mappings;
  - clinical-threshold or causal-claim work.

### P015_CREDIBILITY_EVIDENCE_PACK_V1

- `goal`: package the newly closed numeric traceability, release posture, pilot/QC posture, and bounded multimodal status into one credibility evidence pack that can be cited consistently across release-facing and research-facing surfaces.
- `entry_rule`: evidence-pack / governance packaging only; do not recalibrate priors, reopen raw translator implementation, or change core dynamics.
- `success_rule`:
  - the repo has one bounded evidence-pack surface that cites current traceability, provenance, pilot posture, and release posture without overclaim;
  - machine-readable and human-readable governance artifacts remain synchronized;
  - residual non-closed items stay explicit and bounded.
- `do_not_expand_into`:
  - new runtime features;
  - new clinical claims;
  - multimodal raw translator implementation.

### P016_SITE_DEVICE_QUALIFICATION_AND_HARMONIZATION

- `goal`: close the highest-value residual around pilot/site readiness by hardening site-device qualification, harmonization evidence, and site-opening closure without changing core dynamics or inflating clinical claims.
- `entry_rule`: governance / pilot-operations task only; do not reopen prior recalibration, counterfactual science, or clinical decision support scope.
- `success_rule`:
  - the repo states explicitly what counts as site/device qualification and harmonization closure for pilot-facing use;
  - machine-readable and human-readable pilot/device evidence surfaces stay synchronized;
  - `partial` pilot/reporting contexts are narrowed only if evidence actually exists, otherwise residuals stay explicit.
- `do_not_expand_into`:
  - new clinical claims;
  - raw multimodal translator work;
  - core-model or inference changes.

### P017_PILOT_SITE_STARTER_PACKET

- `goal`: package the now-explicit site/device qualification policy into a bounded site-start starter packet for pilot opening, with templates, examples, and governance checks but without claiming clinical readiness.
- `entry_rule`: pilot-operations packaging only; do not change core dynamics, relax release posture, or invent numeric harmonization corrections.
- `success_rule`:
  - the repo provides one bounded starter packet for site-opening artifacts consistent with the site/device qualification policy;
  - site-facing examples, checklists, and contracts stay synchronized with the non-clinical research boundary;
  - remaining pilot residuals stay explicit rather than silently promoted to readiness.
- `do_not_expand_into`:
  - clinical decision support or care-use enablement;
  - new device adapters or local calibration fitting;
  - pilot-threshold unlocks or retrospective reclassification of posture.

### P018_LOCAL_RECALIBRATION_SCAFFOLD_NO_DATA

- `goal`: prepare a bounded local-recalibration scaffold with no real data, so future site-specific calibration work can be expressed explicitly without being smuggled into the canonical runtime.
- `entry_rule`: scaffolding/governance only; do not recalibrate priors, do not ingest local data, and do not alter the canonical core equations.
- `success_rule`:
  - the repo states what a no-data recalibration scaffold may contain and what remains intentionally absent;
  - machine-readable and human-readable surfaces keep local calibration separate from canonical frozen runtime;
  - no clinical or performance claim is implied by the scaffold alone.
- `do_not_expand_into`:
  - real-data ingestion;
  - prior recalibration or threshold unlocking;
  - new external integrations or EHR adapters.

### P019_OPTIONAL_MULTIMODAL_RAW_TRANSLATOR_IMPLEMENTATION

- `goal`: implement the optional research-only raw multimodal translator only after numeric traceability, credibility packaging, site/device policy, site starter packet, and recalibration scaffolding are explicitly in place.
- `entry_rule`: optional research-layer implementation only; do not reopen release posture, recalibrate priors, or introduce clinical claims.
- `success_rule`:
  - any raw translator remains bounded to research-only restriction-hint generation;
  - unsupported mappings and no-claim boundaries stay explicit;
  - no new external adapters or core-dynamics changes are introduced beyond the approved scope.
- `do_not_expand_into`:
  - clinical decision support;
  - site-specific recalibration with real data;
  - uncontrolled multimodal ontology expansion.

### P020_GOVERNANCE_REBASELINE_AFTER_P018

- `goal`: formally rebaseline release posture, contexts of use, and credibility artifacts after `P014` through `P018` so residuals and machine-readable governance match the repo's actual current state.
- `entry_rule`: governance/contracts/docs only; do not implement raw translators, open new adapters, or change core dynamics.
- `success_rule`:
  - `B04/B05/B06` are re-evaluated against current evidence;
  - release posture, context-of-use registry, and credibility evidence surfaces agree with one another;
  - any remaining pilot or multimodal deferrals stay explicit rather than implied resolved.
- `do_not_expand_into`:
  - multimodal raw translator implementation;
  - real pilot freeze adjudication;
  - external validation or clinical-readiness claims.

### P021_RESEARCH_SOFTWARE_METADATA_PACK

- `goal`: package the repo's research-software metadata, boundary labels, and reproducibility-facing software descriptors into one bounded surface after governance posture is rebaselined.
- `entry_rule`: metadata/packaging task only; do not reopen scientific canon, raw multimodal translator work, or clinical posture.
- `success_rule`:
  - one bounded pack states software identity, research-only boundary, and reproducibility metadata without overstating validation;
  - machine-readable and human-readable software metadata stay synchronized;
  - no new release or clinical claims are implied by the pack.
- `do_not_expand_into`:
  - new runtime features;
  - new dataset adapters;
  - clinical or causal claims.

### P022_PAPER2_ROCRATE_AND_RELEASE_CONFORMANCE

- `goal`: add bounded research-archive packaging for Paper 2 release artifacts so governed bundles can later map cleanly into RO-Crate or equivalent release-conformance surfaces.
- `entry_rule`: packaging/conformance task only; do not reopen benchmark science, metadata authorship facts, or clinical posture.
- `success_rule`:
  - Paper 2 release artifacts gain one explicit archive-facing conformance surface;
  - the new surface stays consistent with the existing governed bundle and release posture;
  - no DOI, archive route, or public-access claim is invented.
- `do_not_expand_into`:
  - new multimodal runtime work;
  - benchmark redesign;
  - clinical-readiness or external-validation claims.

### P023_PILOT_SITE_OPENING_CHECKLIST_AND_MOCK_AUDIT

- `goal`: close one bounded site-opening checklist and mock-audit surface so pilot execution can be rehearsed against the current packet, QC, provenance, and harmonization constraints without pretending a real site has passed.
- `entry_rule`: checklist/mock-audit governance task only; do not reopen model dynamics, raw multimodal translators, or real clinical operations.
- `success_rule`:
  - one site-opening checklist exists with explicit pass/fail/not-ready items;
  - one mock-audit surface shows how a site packet would be reviewed against current policies;
  - no real-site approval or clinical-readiness claim is implied.
- `do_not_expand_into`:
  - real site qualification sign-off;
  - EHR or external integration work;
  - changes to pilot schemas or core runtime unless a true contract bug is discovered.

### P024_MULTIMODAL_TRANSLATOR_GATE_SUPERSESSION_V2

- `goal`: decide formally whether the prior defer decision for the optional raw multimodal translator is now materially superseded after the current governance, traceability, site-opening, and packaging closures.
- `entry_rule`: governance/recheck task only; do not implement raw multimodal translators unless the recheck itself explicitly closes the gate.
- `success_rule`:
  - the repo states explicitly whether the earlier multimodal defer decision still stands or is superseded;
  - any remaining blocker is named concretely rather than implied;
  - if implementation is still not justified, the redirect stays single-step and bounded.
- `do_not_expand_into`:
  - raw translator implementation without an explicit go-ahead;
  - new external adapters;
  - changes to model dynamics, priors, or clinical posture.

### P025_OPTIONAL_MULTIMODAL_RAW_TRANSLATOR_IMPLEMENTATION_V2

- `goal`: implement one bounded research-only multimodal translator layer now that the gate is explicit and machine-readable, while keeping the translator auxiliary, non-causal, and decoupled from the core.
- `entry_rule`: implementation may proceed only within the gate frozen by `data/contracts/multimodal_translator_gate_status_v2.json`; no image parsing, no parameter inference from sidecars, no new latent states, and no release-posture uplift.
- `success_rule`:
  - one or two translator examples consume only summarized or raw-light sidecars;
  - outputs are restricted to `restriction_hints`, `canonicality_hints`, or provenance/quality warnings;
  - research-only and non-causal boundary labels remain explicit in code, docs, and tests.
- `do_not_expand_into`:
  - image-model parsing or raw pixel/volume ingestion;
  - core-parameter inference from sidecars;
  - causal, therapeutic, or clinical-readiness claims.

### P026_OPTIONAL_ARCHIVE_AND_DOI_READINESS

- `goal`: review the repo for bounded archive/DOI-readiness after the multimodal translator surface exists, without inventing DOI, archive routes, or publication metadata that the repo still does not freeze.
- `entry_rule`: metadata/archive-readiness task only; do not reopen multimodal science, core runtime, or clinical posture.
- `success_rule`:
  - the repo states clearly what archive-readiness is already closed and what facts are still missing for DOI-level packaging;
  - any metadata, docs, or checks added stay synchronized with existing citation and release-pack surfaces;
  - no public archive, DOI, or clinical claim is fabricated.
- `do_not_expand_into`:
  - multimodal feature redesign;
  - scientific benchmark changes;
  - new external integrations.

### P027_RC1_LEGACY_AND_COMPAT_RESIDUAL_CLEANUP

- `goal`: reduce the remaining rc1 legacy-language and compatibility residuals that still appear in release posture after archive-readiness has been formalized.
- `entry_rule`: governance/docs/compat cleanup only; do not reopen archive metadata, multimodal science, or core runtime.
- `success_rule`:
  - the remaining `B02/B06` style residuals are narrowed or isolated more cleanly;
  - release-facing docs and machine-readable posture stay synchronized;
  - no new readiness or clinical claims are implied.
- `do_not_expand_into`:
  - scientific model changes;
  - new archive/DOI invention;
  - new dataset or external integration work.

### P028_CANONICAL_PILOT_FREEZE_ADJUDICATION_MOCK

- `goal`: define one bounded mock adjudication surface for a canonical pilot freeze so the repo can rehearse freeze-closure semantics without claiming a real adjudicated cohort already exists.
- `entry_rule`: governance/pilot-freeze mock task only; do not reopen legacy cleanup, release metadata, or multimodal implementation.
- `success_rule`:
  - one explicit mock surface states what counts as a canonical pilot freeze decision;
  - the mock surface stays deidentified, non-clinical, and clearly non-real-cohort;
  - current `partial` pilot posture is preserved unless real evidence exists.
- `do_not_expand_into`:
  - real cohort adjudication;
  - clinical-readiness uplift;
  - new adapters, core-dynamics edits, or recalibration claims.

### P029_MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL

- `goal`: define a bounded evaluation protocol for research-only multimodal translators so their attachment to pilot-freeze mock objects is auditable without implying validation or transportability claims.
- `entry_rule`: evaluation/governance task only; do not expand translator implementation, pilot COU posture, or core dynamics.
- `success_rule`:
  - one explicit protocol states what can be evaluated with mock-freeze surfaces and what still requires real cohorts;
  - metrics, abstentions, and no-claim boundaries remain research-only and non-causal;
  - no validation or care-facing language is introduced.
- `do_not_expand_into`:
  - new multimodal model classes;
  - real-site or real-cohort validation claims;
  - release-posture uplift beyond current governed boundaries.

### P030_PUBLIC_RELEASE_CANDIDATE_PACKET

- `goal`: consolidate the current governed repo state into one public-facing release-candidate packet without upgrading scientific or clinical claims beyond what the repo already supports.
- `entry_rule`: packaging/release-candidate task only; do not reopen multimodal governance, pilot semantics, or core-runtime science unless a direct contradiction is found.
- `success_rule`:
  - one bounded public-release packet makes the repo's support, limits, and research-only boundaries easy to audit;
  - release-facing docs, contracts, metadata, and example artifacts stay synchronized;
  - no clinical-readiness or validation uplift is implied.
- `do_not_expand_into`:
  - new scientific benchmarks;
  - new adapters or external deployment integrations;
  - claim inflation beyond current release posture.

### P031_OPTIONAL_MANUAL_ARCHIVE_DRY_RUN

- `goal`: rehearse the manual archive step only after the repo has enough legal/public metadata to support an honest public release candidate without DOI backfill yet.
- `entry_rule`: archive-dry-run task only; do not reopen scientific posture, multimodal governance, or core runtime.
- `success_rule`:
  - one bounded dry run shows what manual archive deposition would require and produce;
  - no DOI, license, or public URL is invented if it still does not exist;
  - any remaining external blocker stays explicit.
- `do_not_expand_into`:
  - new scientific or clinical claims;
  - silent legal metadata invention;
  - deployment or integration work.

### P032_P1_CLAIM_ARTIFACT_TEST_CROSSWALK

- `goal`: verify that the new Paper 1 companion pack, claims ledger, and ancillary-builder surfaces stay synchronized so future editorial changes do not drift from the governed repo posture.
- `entry_rule`: Paper 1 editorial/governance crosswalk task only; do not reopen archive metadata, multimodal implementation, or core-runtime science.
- `success_rule`:
  - the P1 claim surfaces and ancillary pack can be cross-checked mechanically;
  - exclusions remain explicit and justified;
  - no claim inflation or clinical uplift appears through editorial drift.
- `do_not_expand_into`:
  - new scientific claims;
  - archive/DOI invention;
  - changes to priors, dynamics, or inference.

### P033_P1_FORMAL_PROOFS_AND_APPENDIX

- `goal`: prepare a bounded appendix/formal-support surface for Paper 1 so equations, propositions, and proof-like statements can be tightened without changing the canonical runtime or inflating claims.
- `entry_rule`: appendix/formalization task only; do not reopen release posture, archive metadata, pilot posture, or multimodal governance unless a direct contradiction is found.
- `success_rule`:
  - major propositions, invariants, and equation-level claims gain an explicit appendix plan or proof scaffold;
  - no theorem language exceeds the current scientific support and no no-claim boundary is weakened;
  - manuscript-facing references remain synchronized with the governed crosswalk built in `P032`.
- `do_not_expand_into`:
  - new empirical validation claims;
  - runtime or prior changes;
  - archive/legal metadata work.

### P034_P1_FIGURE_TABLE_REGEN_FROM_REPO

- `goal`: regenerate the Paper 1 figures and tables directly from governed repo surfaces so the next manuscript pass stops depending on stale editorial exports.
- `entry_rule`: figure/table regeneration task only; do not reopen proposition wording, release posture, or core-runtime science unless a direct contradiction is found.
- `success_rule`:
  - figure and table assets are regenerated from current canonical data/contracts/code paths;
  - captions, inventories, and manuscript-facing selections stay synchronized with the governed Paper 1 claim surface;
  - no new scientific claims or validation language are introduced through figure polish.
- `do_not_expand_into`:
  - manuscript prose rewrite outside captions/inventories;
  - archive or legal metadata work;
  - changes to equations, priors, or inference contracts.

### P035_P1_SOFTWARE_COMPANION_AND_AVAILABILITY

- `goal`: close the software-companion and availability wording for Paper 1 so the manuscript package can cite the governed repo, ancillary pack, and public-boundary status without inventing archive facts.
- `entry_rule`: editorial/availability task only; do not reopen figure design, archive readiness, or claim crosswalk unless a direct contradiction is found.
- `success_rule`:
  - Paper 1 gets one bounded availability/software-companion surface aligned with the ancillary pack, metadata pack, and public-release posture;
  - wording stays honest about no DOI, no public license freeze, and no clinical-readiness uplift;
  - manuscript-facing availability text and governed repo artifacts remain synchronized.
- `do_not_expand_into`:
  - DOI or license invention;
  - new scientific claims;
  - core-runtime or release-posture changes.

### P036_P1_MANUSCRIPT_READINESS_AUDIT

- `goal`: run one bounded manuscript-readiness audit for `P1_v2` so figures, captions, proofs, companion wording, and claim boundaries can be checked together before any submission-pack integration.
- `entry_rule`: editorial/audit task only; do not reopen archive readiness, release posture, or core scientific spec unless a direct contradiction is found.
- `success_rule`:
  - `P1_v2` has one audit surface that checks the current manuscript-facing assets against the governed repo state;
  - remaining editorial gaps are explicit and bounded;
  - no new scientific or archive claims are introduced.
- `do_not_expand_into`:
  - manuscript-body rewrite beyond bounded audit fixes;
  - DOI, license, or public URL invention;
  - core-runtime or governance redesign.

### P101_P1_V2_DELTA_OUTLINE_AND_SOURCE_BOOTSTRAP

- `goal`: start `P1_v2` from the audited delta plan by creating the source bootstrap and section-outline skeleton, without yet doing the full prose rewrite.
- `entry_rule`: manuscript-bootstrapping task only; use `P1_V2_DELTA_PLAN.md` and `P1_V2_SECTION_MAP.md` as the exact source of truth for structure and moves.
- `success_rule`:
  - a concrete `P1_v2` source scaffold exists;
  - the new section order, appendix pointers, and companion wording insertion points are frozen;
  - no science, archive, or release-posture claims are changed.
- `do_not_expand_into`:
  - full manuscript rewrite;
  - new proofs or new figures;
  - archive, DOI, license, or public URL invention.

### P102_P1_V2_FRONT_MATTER

- `goal`: patch the `P1_v2` front matter from the new source bootstrap so title page, manuscript status, abstract source, and package-note replacement are frozen before section-level prose rewrites.
- `entry_rule`: manuscript-front-matter task only; do not rewrite the body sections beyond minimal linkage needed for front matter.
- `success_rule`:
  - `P1_v2` gets a stable title-page/front-matter surface aligned with the governed companion posture;
  - obsolete `no ancillary files` wording is removed from the new source;
  - the abstract insertion point and companion-aware package note are frozen.
- `do_not_expand_into`:
  - section-body rewrite;
  - new scientific claims;
  - archive, DOI, license, or public URL invention.

### P103_P1_V2_MODEL_OBSERVATION_MEMORY_ADMISSIBILITY

- `goal`: rewrite the core model-facing body of `P1_v2` so canonical state-space, provenance-aware observation, treatment-memory semantics, and admissibility/invariants align with the current repo canon and the new front matter.
- `entry_rule`: body-section task only; do not reopen title/abstract/front-matter wording except for direct consistency fixes.
- `success_rule`:
  - Sections 2 and 3 plus admissibility/invariant material are rewritten in the new `P1_v2` source;
  - deterministic three-state, provenance-aware observation, ortho-k optical separation, and monotonicity/admissibility stay explicit;
  - no validation, causal, or clinical-readiness inflation appears.
- `do_not_expand_into`:
  - inferential-boundary rewrite beyond the directly touched sections;
  - front-matter redesign;
  - archive, DOI, license, or public URL invention.

### P104_P1_V2_IDENTIFIABILITY_COUNTERFACTUAL_MULTIMODAL

- `goal`: rewrite the inferential-boundary body of `P1_v2` so regimes `A/B/C/D`, set-valued inference, abstention, counterfactual semantics, and multimodal restriction language match the closed repo surfaces.
- `entry_rule`: inferential-boundary task only; build on the rewritten Sections 2 and 3 and do not reopen front matter or model equations except for direct consistency fixes.
- `success_rule`:
  - inferential-boundary sections align with the claim crosswalk, proof appendix, counterfactual output policy, and multimodal gate/evaluation surfaces;
  - set-valued inference and abstention remain explicit;
  - multimodal stays bounded as restriction, not dynamics.
- `do_not_expand_into`:
  - new science or new proofs;
  - archive/readiness wording;
  - figure regeneration or ancillary-pack changes.

### P105_P1_V2_DISCUSSION_LIMITATIONS_TRUTH_STATUS

- `goal`: rewrite the discussion-side body of `P1_v2` so limitations, truth-status hierarchy, companion posture, and non-claims are stated with the current governed repo wording.
- `entry_rule`: discussion/editorial-boundary task only; build on the stabilized front matter and technical body without reopening equations or inferential semantics except for direct consistency fixes.
- `success_rule`:
  - discussion and limitation/truth-status sections align with the claim crosswalk, archive posture, companion pack, and public blocked-claim surfaces;
  - `clinical readiness`, causal ranking, therapeutic superiority, and universal transportability remain explicitly blocked;
  - the manuscript reads as theory/artifact-aware rather than validation-first.
- `do_not_expand_into`:
  - new proofs or new scientific claims;
  - archive/legal metadata invention;
  - figure/table regeneration or ancillary-pack restructuring.

### P106_P1_V2_APPENDICES_PROOFS_AND_ARTIFACTS

- `goal`: integrate the already-frozen appendix, proof, artifact, and companion-material surfaces into the `P1_v2` source so the manuscript can move from section rewrite to package assembly without reopening the main claim surface.
- `entry_rule`: appendix/back-matter integration task only; build on the stabilized main-text sections and do not reopen front matter or core discussion except for direct consistency fixes.
- `success_rule`:
  - proof appendix and artifact/availability appendical surfaces are wired into `P1_v2` cleanly;
  - companion-artifact references are aligned with the current ancillary pack and software-companion statements;
  - no new claims, no archive-fact invention, and no validation creep appear.
- `do_not_expand_into`:
  - new proofs beyond the frozen appendix surfaces;
  - bibliography/style overhaul;
  - archive/legal metadata changes outside existing governed artifacts.

### P107_P1_V2_REFERENCES_AND_BIBLIOGRAPHY_HARDENING

- `goal`: harden the references and bibliography surfaces of `P1_v2` so citation placeholders, source spine, and back-matter reading align with the current manuscript source without reopening scientific claims.
- `entry_rule`: references/back-matter task only; build on the stabilized manuscript and appendices without reopening main-text argument except for direct citation consistency fixes.
- `success_rule`:
  - `P1_v2` stops depending on a placeholder references block;
  - bibliography/source-spine handling is explicit and reproducible enough for the working manuscript state;
  - no new scientific claims or archive/public-release facts are introduced.
- `do_not_expand_into`:
  - new scientific prose rewrites;
  - bibliography-style perfectionism or journal-specific formatting beyond the current working source;
  - DOI/license/public URL invention.

### P108_P1_V2_ARXIV_SOURCE_AND_ANCILLARY_PACKAGE

- `goal`: assemble the working `P1_v2` manuscript source and ancillary-facing materials into an arXiv-ready source package without expanding the scientific claim surface.
- `entry_rule`: packaging task only; build on the stabilized manuscript source, appendices, and references policy without reopening substantive prose except for direct packaging fixes.
- `success_rule`:
  - `P1_v2` has one bounded source-package assembly path;
  - manuscript source, appendix surfaces, figures/tables, and ancillary references are staged coherently for arXiv-style packaging;
  - no new archive/public-release or clinical-readiness facts are invented.
- `do_not_expand_into`:
  - scientific rewrites;
  - new bibliographic research beyond the frozen working-source policy;
  - DOI/license/public URL invention.

### P109_P1_V2_FINAL_EDITORIAL_PASS

- `goal`: run the final editorial pass on the packaged `P1_v2` manuscript so title page, section flow, appendix references, and arXiv-facing wording are submission-clean without reopening the closed scientific claim surface.
- `entry_rule`: editorial polish only; start from the compiled `P1_v2` source and the generated arXiv package without changing equations, truth-status hierarchy, or release/archive facts.
- `success_rule`:
  - `P1_v2` reads cleanly end-to-end as a submission-facing manuscript;
  - package-facing wording, appendix pointers, and ancillary mentions are consistent with the generated arXiv bundle;
  - no new scientific, clinical, archive, DOI, license, or public-release claims are introduced.
- `do_not_expand_into`:
  - new scientific rewrites or new validation language;
  - new bibliography research beyond the frozen working-source policy;
  - arXiv deposit execution or human submission-side metadata closure.

### P111_P1_HUMAN_SUBMISSION_DECISION_AND_PORTAL_ASSEMBLY

- `goal`: after human metadata and asset decisions are supplied, promote `P1` from `submission_freeze_candidate` to a portal-ready external submission package without changing science or inventing public-release facts.
- `entry_rule`: human-input integration and packaging task only; start from the frozen `P1_v2` manuscript state and the new submission-status contract, and do not reopen equations, proofs, bibliography research scope, or claim hierarchy.
- `success_rule`:
  - all human-confirmation placeholders required for `P1` external submission are resolved in-source;
  - final figure/table/upload assets are frozen in the repo-visible submission surface;
  - `python papers/common/tools/preflight_submission_bundle.py p1` passes and `data/contracts/p1_manuscript_submission_status_v1.json` is promoted honestly.
- `do_not_expand_into`:
  - new scientific rewrites;
  - archive/DOI/license/public-URL invention beyond what humans explicitly close;
  - clinical-readiness or validated-software claims.

### P112_P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY

- `goal`: assemble the post-bibliography `P1_v2` submission package from the frozen manuscript and hardened reference surfaces without changing science or inventing external-release facts.
- `entry_rule`: editorial packaging task only; start from the point1+point2-closed manuscript, keep the bibliography fixed unless a direct metadata error is found, and do not reopen equations, proofs, figures, or claims.
- `success_rule`:
  - the manuscript source, reference spine, arXiv bundle, and submission-status contract remain synchronized;
  - portal-facing asset assembly blockers are either closed or reduced to explicit human decisions;
  - `data/contracts/p1_manuscript_submission_status_v1.json` remains honest about `external_submission_ready`.
- `do_not_expand_into`:
  - new scientific rewrites;
  - new bibliography research beyond correcting direct metadata mistakes;
  - DOI/license/public-repository-url invention;
  - clinical-readiness or validated-software claims.

### P113_P1_PROOF_STATUS_EDITORIAL_FREEZE

- `goal`: close P1 point3 by freezing the final editorial status of Propositions 1--6 across the live manuscript appendix, extended proof surfaces, and submission-status contract without inflating theorem claims.
- `entry_rule`: proof-surface editorial synchronization only; start from the point1+point2-closed manuscript, do not change equations, bibliography, or scientific claim boundaries, and prefer keeping Proposition 3 and Proposition 5 as sketches and Proposition 6 as an operational conjecture unless stronger support already exists everywhere.
- `success_rule`:
  - every proposition has one explicit final status across manuscript and extended proof surfaces;
  - no surface implies that `proof sketch` is equivalent to `proved` or `theorem`;
  - the proof-status decision is machine-readable and editorially frozen while `external_submission_ready` remains unchanged.
- `do_not_expand_into`:
  - new proofs invented just to equalize theorem status;
  - bibliography edits or release/archive claim changes;
  - clinical, causal, identifiability, or deployment overclaim.

## Reusable Prompt Header

```text
prompt_id: PXXX_SHORT_NAME

Read first:
- AGENTS.md
- PLANS.md
- docs/implementation/CODEX_EXECUTION_LEDGER.md
- task-relevant canon from AGENTS.md

Before editing:
- state scope_real
- state blockers_in_scope
- state opportunistic_improvements_in_scope
- state scientific_or_contract_drift_risk

Close-out:
- choose exactly one of GO_NEXT_PROMPT / REPEAT_CURRENT_PROMPT_WITH_REFINED_SCOPE / STOP_FOR_HUMAN_REVIEW
- emit exactly one next_prompt_id
- update CODEX_EXECUTION_LEDGER.md
```
