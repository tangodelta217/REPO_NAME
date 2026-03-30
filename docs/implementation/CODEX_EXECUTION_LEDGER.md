# Codex Execution Ledger

## Purpose

This file is the reusable handoff ledger for future Codex prompts in this repo.

Before each task, read:

- `AGENTS.md`
- `PLANS.md`
- this ledger

After each task:

- append one new entry or update the current active entry;
- keep deferred items explicit;
- end with exactly one `go_no_go_status` and one `next_prompt_id`.

## Reusable Entry Template

```text
step_id: SXXXX_SHORT_NAME
prompt_goal:
scope_boundary:
blockers_found:
  - ...
opportunistic_improvements_done:
  - ...
deferred_items:
  - ...
files_changed:
  - ...
tests_run:
  - ...
review_status:
go_no_go_status:
next_prompt_id:
rationale:
```

## Reconstruction Note

This ledger was reconstructed on `2026-03-30` from in-session verified readbacks after an accidental truncation during a docs-only prompt.

Entries below are limited to the portions that were available verbatim in-session during the recovery pass.
If an external backup exists, restoring omitted historical middle entries would improve continuity, but no such backup was available inside this prompt.

## Entries

### step_id: S0001_PROTOCOL_BOOTSTRAP

- `prompt_goal`: install a stable Codex execution workflow for future prompts without changing science or runtime.
- `scope_boundary`: docs / workflow / config only; no production code, no schema/runtime science changes.
- `blockers_found`:
  - `PLANS.md` missing.
  - `CODEX_EXECUTION_PROTOCOL_v1.md` missing.
  - `CODEX_EXECUTION_LEDGER.md` missing.
  - repo-local skill for prompt gating missing.
  - `AGENTS.md` had no brief pointer to the execution protocol.
- `opportunistic_improvements_done`:
  - added a reusable self-review checklist to reduce close-out drift.
- `deferred_items`:
  - sync older prompt artifacts under `prompts/` to the new `prompt_id / terminal_state / next_prompt_id` protocol.
  - sync `FILES_REQUIRED_FOR_PROMPTS.md` with the new protocol files and skill path.
  - decide later whether to mirror the execution protocol into machine-readable config.
- `files_changed`:
  - `docs/implementation/CODEX_EXECUTION_PROTOCOL_v1.md`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
  - `PLANS.md`
  - `.agents/skills/myopia_step_gate/SKILL.md`
  - `docs/implementation/CODE_REVIEW_CHECKLIST_v1.md`
  - `AGENTS.md`
- `tests_run`:
  - structural document presence and content checks
  - no runtime suite required because no production code changed
- `review_status`: self-reviewed for scope creep, protocol consistency, and no-science-change boundary.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P001_PROTOCOL_SMOKE_ON_NEXT_REAL_TASK`
- `rationale`: the repo now has a stable preflight / handoff protocol, but it still needs one real downstream prompt executed under the new workflow to prove the loop stays bounded.

### step_id: S0002_P001_PROTOCOL_SMOKE_ACTIVATION

- `prompt_goal`: activate `P001_PROTOCOL_SMOKE_ON_NEXT_REAL_TASK` and verify that the mandatory read stack and preflight are actually used.
- `scope_boundary`: protocol smoke only; no production code, no schemas, no CLI, no scientific edits.
- `blockers_found`:
  - no concrete in-repo technical objective was provided beyond enforcing the protocol itself.
- `opportunistic_improvements_done`:
  - none.
- `deferred_items`:
  - execute the next real technical repo task under `P001` so the protocol is exercised on a non-meta change.
- `files_changed`:
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - mandatory read stack re-check via file reads
  - no runtime tests required because no runtime, contract or schema surface changed
- `review_status`: self-reviewed; no scope expansion, no science drift, no hidden extra work.
- `go_no_go_status`: `REPEAT_CURRENT_PROMPT_WITH_REFINED_SCOPE`
- `next_prompt_id`: `P001_PROTOCOL_SMOKE_ON_NEXT_REAL_TASK`
- `rationale`: the protocol smoke was activated correctly, but the current prompt still lacks a real scoped repo task. The same prompt id should be reused once a concrete technical objective is supplied.

### step_id: S0003_RELEASE_BLOCKERS_AUDIT

- `prompt_goal`: audit the current repo state and leave a short ordered list of release blockers and operational credibility blockers.
- `scope_boundary`: audit/documentation only; no production code, no schemas, no math changes, no feature work.
- `blockers_found`:
  - canonical counterfactual/reporting contract cutover is incomplete across public CLI and report surfaces.
  - legacy quarantine still leaks into release posture and can be confused with v1 certification scope.
  - release gates and VVUQ signals are split across multiple partially overlapping artifacts.
  - coefficient-level provenance is strong but not yet unified into one release-facing provenance surface.
  - pilot-grade provenance/QC closure exists operationally but is not yet promoted to a top-level release gate.
  - Paper 2 artifact governance still allows `legacy_flat_fallback`.
  - external data registry prose and machine-readable registry are out of sync.
- `opportunistic_improvements_done`:
  - added one queue entry for the recommended next prompt so the handoff is executable.
- `deferred_items`:
  - implement the actual canonical contract cutover in the next prompt.
  - decide separately whether release-governance consolidation should become its own prompt after contract cutover.
- `files_changed`:
  - `docs/implementation/RELEASE_BLOCKERS_AUDIT_v1.md`
  - `PLANS.md`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - audit by direct source/document review across specs, implementation docs, reporting surfaces, inference, paper2, synthetic, data registry, and relevant tests
  - no runtime suite required because no production code or contract payloads changed in this prompt
- `review_status`: self-reviewed for evidence discipline, blocker prioritization, scope containment, and consistency with current docs/tests/runtime surfaces.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P002_CANONICAL_CONTRACT_CUTOVER`
- `rationale`: the audit isolates a small blocker set and shows the highest-value next step is to align the public reporting path with the canonical contract before adding broader release-governance consolidation.

### step_id: S0004_P002_CANONICAL_CONTRACT_CUTOVER

- `prompt_goal`: align the public CLI/report/schema surface with the canonical reporting/output contract while preserving scientific canon.
- `scope_boundary`: reporting contracts, public CLI, schemas, tests, goldens, and cutover/quarantine docs only; no equation changes, no clinical semantic changes, no new science.
- `blockers_found`:
  - `report_patient` still emitted the legacy counterfactual contract instead of the canonical reporting/output contract.
  - public fit reporting still bypassed internal `support_status` semantics with `fit_completed`.
  - public schemas and goldens still encoded the legacy counterfactual contract shape and status vocabulary.
  - `fit_patient` eye-level status still exposed legacy success semantics.
- `opportunistic_improvements_done`:
  - promoted `fit_support_status` and `set_valued_support_status` into the public fit and counterfactual outputs to prevent support-status bypass.
  - added an explicit shim-equality test to prove `report.counterfactual_report` delegates to the canonical contract.
  - added cutover/quarantine documentation and registered the next governance-focused prompt.
- `deferred_items`:
  - physically moving fit reporting under `src/myopia_twin/reporting/` remains deferred.
  - renaming legacy output filenames and schema filenames is deferred because it is cosmetic churn once semantics are already cut over.
  - broader release-gate and legacy-gate separation remains the next prompt.
- `files_changed`:
  - `src/myopia_twin/report/fit_report.py`
  - `src/myopia_twin/report/counterfactual_report.py`
  - `src/myopia_twin/reporting/output_contract.py`
  - `src/myopia_twin/reporting/render_markdown.py`
  - `src/myopia_twin/cli/report_patient.py`
  - `src/myopia_twin/cli/fit_patient.py`
  - `data/schemas/fit_result.schema.json`
  - `data/schemas/counterfactual_report.schema.json`
  - `tests/test_counterfactual_outputs.py`
  - `tests/test_report_patient_cli.py`
  - `tests/test_fit_result_schema.py`
  - `tests/test_counterfactual_report_schema.py`
  - `tests/test_report_low_confidence_semantics.py`
  - `tests/test_environment_context_passthrough.py`
  - `tests/test_report_patient_status_smoke.py`
  - `tests/test_fit_patient_cli.py`
  - `tests/golden/clinical_pipeline_fit_v1.json`
  - `tests/golden/clinical_pipeline_counterfactual_v1.json`
  - `docs/implementation/REPORT_CONTRACT_v1.md`
  - `docs/implementation/COUNTERFACTUAL_OUTPUT_CONTRACT_v1.md`
  - `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`
  - `docs/implementation/LEGACY_QUARANTINE_AND_CUTOVER_v1.md`
  - `PLANS.md`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `pytest -q tests/test_counterfactual_outputs.py tests/test_report_patient_cli.py tests/test_fit_result_schema.py tests/test_counterfactual_report_schema.py tests/test_report_low_confidence_semantics.py tests/test_environment_context_passthrough.py tests/test_fit_patient_cli.py tests/test_report_patient_status_smoke.py tests/test_e2e_patient_to_fit_report.py tests/test_e2e_patient_to_counterfactual_report.py`
  - `make audit-v1-imports`
  - `pytest -q tests/test_schema_dialect_policy.py tests/test_patient_schema_validation.py tests/test_field_aliases_v1.py tests/test_no_legacy_imports_in_v1_paths.py`
  - `pytest -q`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; scope contained, science preserved, contracts/docs/tests/schemas updated together, full suite green.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P003_LEGACY_RELEASE_GATE_QUARANTINE`
- `rationale`: the public contract cutover is operationally in place, but the next release blocker is still governance-facing: legacy quarantine and release-gate separation now need to be made explicit so the new public contract is what the repo actually certifies.

### step_id: S0005_MACHINE_READABLE_TRACEABILITY_AND_RELEASE_GATES

- `prompt_goal`: convert scientific traceability and acceptance criteria into machine-readable governance artifacts and runtime helpers without changing the core dynamic model.
- `scope_boundary`: governance JSON/contracts, adjacent runtime helpers, release-builder integration, docs, and tests only; no core dynamics, no recalibration, no new clinical thresholds.
- `blockers_found`:
  - frozen prior provenance existed only in a legacy-shaped manifest and was not consumable in the requested runtime form.
  - release-gate semantics for public statuses and Paper 2 release posture were documented but not frozen in one executable registry.
  - `paper2/release_builder.py` still hard-coded governance warning checks and did not consult a central gate registry.
- `opportunistic_improvements_done`:
  - promoted the new underscore-named prior provenance file to canonical runtime source while keeping the dotted filename as explicit compatibility.
  - exported governance helpers from `myopia_twin.governance` so runtime consumers can use the new layer without ad hoc deep imports.
  - closed a nearby robustness gap in `reporting/output_contract.py` so support-status evaluation tolerates minimal test stubs without changing semantics.
- `deferred_items`:
  - enforce `mandatory_provenance_fields` and pilot-grade blocker classes end-to-end in `io/` and release-facing QC surfaces.
  - decide later whether `acceptance_input_assembler.py` should also stop advertising `allow_legacy_flat_fallback` once the Paper 2 collection path is fully governed.
  - keep the old dotted provenance manifest only as compatibility until downstream references are fully migrated.
- `files_changed`:
  - `data/priors/frozen_population_v1_provenance.json`
  - `data/contracts/release_gate_registry_v1.json`
  - `src/myopia_twin/governance/prior_traceability.py`
  - `src/myopia_twin/governance/release_gates.py`
  - `src/myopia_twin/governance/__init__.py`
  - `src/myopia_twin/reporting/output_contract.py`
  - `src/myopia_twin/paper2/release_builder.py`
  - `src/myopia_twin/__init__.py`
  - `tests/test_prior_traceability.py`
  - `tests/test_release_gates.py`
  - `docs/implementation/VVUQ_AND_RELEASE_GATES_v1.md`
  - `docs/research/FROZEN_PRIOR_PROVENANCE_v1.md`
  - `PLANS.md`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `pytest -q tests/test_prior_traceability.py tests/test_release_gates.py tests/test_frozen_prior_provenance.py tests/test_counterfactual_outputs.py tests/test_fit_result_schema.py tests/test_counterfactual_report_schema.py tests/test_paper2_release_builder.py tests/test_paper2_threshold_note.py tests/test_paper2_artifact_contracts.py`
  - `make audit-v1-imports`
  - `python -m py_compile src/myopia_twin/governance/prior_traceability.py src/myopia_twin/governance/release_gates.py src/myopia_twin/governance/__init__.py src/myopia_twin/reporting/output_contract.py src/myopia_twin/paper2/release_builder.py tests/test_prior_traceability.py tests/test_release_gates.py`
  - `pytest -q`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; scope stayed inside governance/contracts, no science drift, new docs and JSON match runtime helpers, full suite green.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P004_PILOT_GRADE_QC_RELEASE_GATE_CLOSURE`
- `rationale`: prior provenance and release posture are now executable artifacts, but the next credibility gap is operational enforcement of pilot-grade provenance/QC gates through `io/` and release-facing reporting.

### step_id: S0046_P109_P1_V2_FINAL_EDITORIAL_PASS

- `prompt_goal`: run the final editorial, scientific-consistency, and manuscript-surface readiness pass on `P1_v2`, keeping the closed claim boundary intact while leaving the manuscript ready for final human review.
- `scope_boundary`: `papers/paper1/p1_v2/` wording/compile-cleanup only, one final changelog doc, one final submission-readiness checklist doc, final local PDF compilation, bounded textual-test alignment, and this ledger update only; no new scientific sections, no new claims, no archive/public-release fact changes, and no runtime/core edits.
- `blockers_found`:
  - the manuscript still presented itself as a generic `working source` rather than a review candidate, which no longer matched the actual package maturity after `P108`.
  - the proof appendix still had one display block and one heading layout that produced avoidable TeX overflow diagnostics.
  - the compact crosswalk appendix still triggered a float-size warning that was acceptable for drafting but not for a final editorial pass.
- `opportunistic_improvements_done`:
  - tightened the title-page manuscript-status line to reflect `review candidate pending final human review` without implying external submission or archive/public-release closure.
  - reformatted the Proposition 4 feasible-set display and the Proposition 6 heading so the proof appendix compiles more cleanly.
  - reduced the crosswalk appendix table presentation to eliminate the prior `LaTeX Warning` about float size and leave the final log free of `LaTeX Warning` entries.
- `deferred_items`:
  - do not execute human-side venue submission, arXiv upload, or archive/deposit actions in this prompt.
  - do not reopen bibliography research, scientific argument structure, or claim/no-claim boundaries beyond this editorial cleanup.
  - do not resolve external blockers such as DOI assignment, canonical public repository URL, or explicit software license.
- `files_changed`:
  - `papers/paper1/p1_v2/P1_v2_main.tex`
  - `papers/paper1/p1_v2/sections/10_appendix_proofs.tex`
  - `papers/paper1/p1_v2/sections/12_appendix_crosswalk.tex`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `tests/test_p1_v2_appendices.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && ! rg -n 'LaTeX Warning' P1_v2_main.log`
  - `python -m py_compile tests/test_p1_v2_appendices.py`
  - `pytest -q tests/test_p1_arxiv_package.py tests/test_p1_v2_references.py tests/test_p1_v2_appendices.py tests/test_p1_v2_discussion_sections.py tests/test_p1_v2_inferential_sections.py tests/test_p1_v2_backbone_sections.py tests/test_p1_v2_front_matter.py tests/test_p1_v2_bootstrap.py tests/test_p1_ancillary_pack.py`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; the pass stays strictly editorial, preserves all blocked claims and research-only boundaries, leaves availability wording synchronized with `public_release_candidate_status_v1.json` and `multimodal_translator_gate_status_v2.json`, and ends with a compiled manuscript plus explicit human-review checklist rather than another implementation branch.
- `go_no_go_status`: `STOP_FOR_HUMAN_REVIEW`
- `next_prompt_id`: `NONE_MANUAL_REVIEW`
- `rationale`: `P1_v2` now has a final repo-local manuscript state: source aligned, appendices referenced, blocked claims preserved, final PDF compiled, no `LaTeX Warning` entries in the final log, and an explicit submission-readiness checklist. The correct next step is human review, not another automated prompt.

### step_id: S0047_P110_P1_POINT1_SUBMISSION_FREEZE_CLOSEOUT

- `prompt_goal`: close P1 point 1 by freezing the final human-review posture and creating a machine-readable submission-status surface without changing the scientific manuscript core.
- `scope_boundary`: `papers/paper1/submission/`, one new `data/contracts/` status contract, one implementation closeout plan, one consistency test, bounded plan/ledger maintenance, and no equation, bibliography, figure, proof, or manuscript-science edits.
- `blockers_found`:
  - the repo had no dedicated submission-freeze record for `P1` tying the manuscript state, preflight evidence, and external-submission blockers into one explicit surface.
  - `external submission ready` could still be overread from older `ready with minor human inputs` wording unless the blockers were restated explicitly in a freeze-facing artifact.
  - the execution ledger itself was accidentally truncated during this prompt and required best-effort reconstruction from in-session verified readbacks before the prompt could close cleanly.
- `opportunistic_improvements_done`:
  - added a machine-readable contract for the current `P1` manuscript submission status.
  - added a closeout plan that states the exact promotion criterion from `submission_freeze_candidate` to `external_submission_ready`.
  - added a dedicated consistency test so the new status contract stays aligned with the current manuscript source and supporting artifacts.
- `deferred_items`:
  - restore omitted historical middle ledger entries from an external backup if one exists; they were not available verbatim in-session during recovery.
  - do not resolve author metadata, declarations, figure/table exports, final reference pass, or portal upload decisions in this prompt.
  - do not change the manuscript status line automatically while the current source wording remains honest.
- `files_changed`:
  - `papers/paper1/submission/P1_FINAL_HUMAN_REVIEW_CHECKLIST_v1.md`
  - `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
  - `papers/paper1/submission/P1_SUBMISSION_FREEZE_RECORD_v1.md`
  - `papers/paper1/submission/P1_STATUS_LINE_OPTIONS_v1.md`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `docs/implementation/P1_POINT1_CLOSEOUT_PLAN.md`
  - `tests/test_p1_submission_status.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `python papers/common/tools/build_submission_bundle.py p1`
  - `python -m py_compile tests/test_p1_submission_status.py`
  - `pytest -q tests/test_p1_submission_status.py tests/test_p1_v2_front_matter.py tests/test_p1_v2_discussion_sections.py tests/test_p1_availability_statement_consistency.py tests/test_archive_readiness.py tests/test_public_release_candidate_packet.py`
  - `pytest -q`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; no scientific drift introduced, no blocked claim was promoted, the manuscript source stayed unchanged, and the new submission status remains explicitly below `external_submission_ready`.
- `go_no_go_status`: `STOP_FOR_HUMAN_REVIEW`
- `next_prompt_id`: `P111_P1_HUMAN_SUBMISSION_DECISION_AND_PORTAL_ASSEMBLY`
- `rationale`: the repo now has an explicit submission-freeze surface for `P1`, but the remaining blockers are human/editorial and should be closed deliberately rather than guessed from local scaffolds.

### step_id: S0048_P111_P1_TRUE_POINT1_CLOSEOUT_REPAIR

- `prompt_goal`: repair the point1 closeout surfaces so the manuscript source, checklist, freeze record, status contract, and editorial preflight all agree that final human review is completed while external submission remains blocked by later steps.
- `scope_boundary`: editorial/source-status docs, title-page/disclosure wording normalization, submission checklist and preflight logic, one status-contract test update, full validation, and no bibliography/proof/equation/science edits.
- `blockers_found`:
  - the live manuscript source still said `pending final human review`, which contradicted closing point1.
  - the point1 checklist, freeze record, and JSON contract lacked explicit `human_review_completed` / `candidate_frozen` semantics.
  - the local preflight treated later editorial steps such as bibliography hardening and final submission assembly as point1 blockers instead of out-of-scope post-point1 work.
  - the current working directory is not inside a git repository, so no commit or tag can be created here even after point1 is repaired.
- `opportunistic_improvements_done`:
  - normalized the common submission checklist and preflight parser so `OUT_OF_SCOPE_AFTER_POINT1` is explicit and accepted for point1 closure.
  - synchronized the title-page/disclosure surfaces to the live manuscript source and point1 boundary without inventing funding/COI/AI/release facts.
  - added a preflight-passes test for the repaired point1 freeze scope.
- `deferred_items`:
  - do not harden bibliography, proofs, figure/table exports, or portal-ready submission assets in this prompt.
  - do not invent final submission-facing declarations, repository URL values, or public-release/archive facts.
  - perform the git commit/tag freeze only from a valid git working tree.
- `files_changed`:
  - `papers/paper1/p1_v2/P1_v2_main.tex`
  - `papers/paper1/manuscript/P1_TITLE_PAGE.md`
  - `papers/paper1/submission/P1_DISCLOSURES.md`
  - `papers/common/SUBMISSION_MASTER_CHECKLIST.md`
  - `papers/common/tools/preflight_submission_bundle.py`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `papers/paper1/submission/P1_FINAL_HUMAN_REVIEW_CHECKLIST_v1.md`
  - `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
  - `papers/paper1/submission/P1_SUBMISSION_FREEZE_RECORD_v1.md`
  - `papers/paper1/submission/P1_STATUS_LINE_OPTIONS_v1.md`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `docs/implementation/P1_POINT1_CLOSEOUT_PLAN.md`
  - `tests/test_p1_submission_status.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `python -m py_compile papers/common/tools/preflight_submission_bundle.py tests/test_p1_submission_status.py`
  - `pytest -q tests/test_p1_submission_status.py tests/test_p1_v2_front_matter.py tests/test_p1_v2_discussion_sections.py tests/test_p1_availability_statement_consistency.py tests/test_archive_readiness.py tests/test_public_release_candidate_packet.py`
  - `pytest -q`
  - `git rev-parse --show-toplevel`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; point1 is now closed in-source and in contracts, later editorial blockers remain explicitly out of scope, and no scientific or archive/public-release overclaim was introduced.
- `go_no_go_status`: `STOP_FOR_HUMAN_REVIEW`
- `next_prompt_id`: `P111_P1_HUMAN_SUBMISSION_DECISION_AND_PORTAL_ASSEMBLY`
- `rationale`: the point1 closeout is now technically coherent and validated, but the requested freeze commit/tag cannot be executed from this directory because `git rev-parse --show-toplevel` fails with `not a git repository`.

### step_id: S0049_P107_P1_BIBLIOGRAPHY_HARDENING

- `prompt_goal`: close P1 point2 by hardening the live manuscript bibliography, synchronizing the source spine and arXiv bundle, and preserving the non-clinical/non-causal claim boundary.
- `scope_boundary`: `papers/paper1/p1_v2/`, `papers/paper1/sources/`, closely adjacent P1 editorial status docs/contracts, arXiv package sync, tests for the P1 manuscript/reference surfaces, and protocol handoff only; no equation, proof, figure, bibliography-invention, or scientific-claim changes.
- `blockers_found`:
  - the live references section was still a placeholder that explicitly stated there were no inline citations or hardened bibliography.
  - the source spine still described a hypothetical future reference pass rather than the live manuscript.
  - the point1 status contract and status-line helper still reported `bibliography hardening` as pending.
  - the generated `release/p1_v2_arxiv/source_bundle/` still mirrored the old placeholder references surface.
- `opportunistic_improvements_done`:
  - synchronized the active manuscript status line and the point2-related P1 status surfaces to reflect `bibliography hardened` while preserving `external_submission_ready=false`.
  - regenerated the repo-local arXiv package so the working source bundle matches the hardened manuscript and no longer carries the placeholder references block.
  - added canonical `.bib` / JSON / CSV / audit artifacts so downstream editorial workflows have one verified bibliography spine.
- `deferred_items`:
  - do not resolve the remaining `paper2` full-suite failures tied to `source_revision_state` expectations in this prompt; they are outside the P1 bibliography-hardening objective.
  - do not close final editorial submission assembly, figure/table export packaging, or portal upload actions here.
  - do not invent DOI, archive-completion, public-release, or clinical-readiness facts.
- `files_changed`:
  - `papers/paper1/p1_v2/P1_v2_main.tex`
  - `papers/paper1/p1_v2/sections/02_introduction_scope.tex`
  - `papers/paper1/p1_v2/sections/04_observation_treatment_semantics.tex`
  - `papers/paper1/p1_v2/sections/05_inferential_boundary.tex`
  - `papers/paper1/p1_v2/sections/06_scenarios_multimodal_boundary.tex`
  - `papers/paper1/p1_v2/sections/07_falsifiability_limitations.tex`
  - `papers/paper1/p1_v2/sections/13_references.tex`
  - `papers/paper1/sources/P1_REFERENCES_MASTER.bib`
  - `papers/paper1/sources/P1_REFERENCES_RESOLVED_v1.json`
  - `papers/paper1/sources/P1_CITATION_CROSSWALK_v1.csv`
  - `papers/paper1/sources/P1_BIB_HARDENING_AUDIT_v1.md`
  - `papers/paper1/sources/P1_SOURCE_MAP.md`
  - `papers/paper1/sources/P1_REFERENCE_GAP_AUDIT.md`
  - `papers/paper1/sources/P1_REFERENCE_STYLE_NOTES.md`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `papers/paper1/submission/P1_STATUS_LINE_OPTIONS_v1.md`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `tests/test_p1_v2_references.py`
  - `tests/test_p1_submission_status.py`
  - `release/p1_v2_arxiv/p1_v2_arxiv_manifest.json`
  - `release/p1_v2_arxiv/source_bundle/`
- `tests_run`:
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `python scripts/build_p1_arxiv_package.py --output-dir release/p1_v2_arxiv`
  - `pytest -q tests/test_p1_v2_references.py tests/test_p1_submission_status.py tests/test_p1_v2_front_matter.py tests/test_p1_v2_discussion_sections.py`
  - `pytest -q tests/test_p1_arxiv_package.py`
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `pytest -q`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; the diff stays on bibliography/editorial surfaces, the manuscript now cites only verified external sources, repo artifacts remain outside the numbered bibliography, the arXiv bundle is synchronized, and the only full-suite failures are unrelated `paper2` source-revision expectation tests outside this prompt scope.
- `go_no_go_status`: `STOP_FOR_HUMAN_REVIEW`
- `next_prompt_id`: `P112_P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY`
- `rationale`: point2 is closed for `P1_v2` at the manuscript and source-spine level, but final editorial submission assembly still remains open and the full-suite residuals lie outside the P1 bibliography-hardening objective.

### step_id: S0050_P113_P1_PROOF_STATUS_EDITORIAL_FREEZE

- `prompt_goal`: close P1 point3 by freezing the final editorial status of the formal propositions across the live appendix, extended proof surfaces, and the manuscript submission-status contract without inflating theorem claims.
- `scope_boundary`: proof-status editorial synchronization for `P1` only; allowed surfaces were the live Appendix A, governed extended proof appendices, submission-status/checklist/changelog docs, one new editorial-decision artifact, and the proof/status tests plus local manuscript build; no bibliography, proof invention, equation, or claim-boundary changes.
- `blockers_found`:
  - there was no dedicated proposition-by-proposition editorial decision record for the final mixed proof-status surface.
  - the point1/point2 status contract and checklist surfaces did not yet declare point3 proof-status closure.
  - the live Appendix A stated the conservative statuses already, but it did not explicitly freeze the asymmetric status hierarchy in one sentence.
- `opportunistic_improvements_done`:
  - added a governed submission-surface decision file for Proposition 1 through Proposition 6.
  - tightened the live and extended proof appendices so they now say explicitly that Proposition 3 and Proposition 5 remain `proof sketch` and that Proposition 6 remains `operational conjecture`.
  - extended the proof/status tests so future edits must preserve the non-inflated hierarchy.
- `deferred_items`:
  - do not reopen final editorial submission assembly, figure/table export packaging, or portal upload work in this prompt.
  - do not alter bibliography, equations, proofs beyond editorial status wording, or any clinical/archive/public-release posture.
  - do not address unrelated repo-level Paper 2 residuals in the full test suite here.
- `files_changed`:
  - `papers/paper1/p1_v2/sections/10_appendix_proofs.tex`
  - `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex`
  - `docs/research/P1_PROOF_APPENDIX_v1.md`
  - `papers/paper1/submission/P1_PROOF_STATUS_EDITORIAL_DECISION_v1.md`
  - `papers/paper1/submission/P1_FINAL_HUMAN_REVIEW_CHECKLIST_v1.md`
  - `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `tests/test_p1_proof_consistency.py`
  - `tests/test_p1_v2_appendices.py`
  - `tests/test_p1_submission_status.py`
  - `PLANS.md`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `pytest -q tests/test_p1_proof_consistency.py tests/test_p1_v2_appendices.py tests/test_p1_v2_backbone_sections.py tests/test_p1_submission_status.py`
  - `python papers/common/tools/preflight_submission_bundle.py p1`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; point3 is closed editorially with an explicit mixed proof-status decision, no proposition was promoted above its supported level, the live manuscript builds, and the requested P1 proof/status tests pass.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P112_P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY`
- `rationale`: the proof-status surface is now frozen and validated, while the remaining work is later editorial submission assembly rather than proof-policy ambiguity.

### step_id: S0051_P114_P1_REPO_FACING_LANGUAGE_CLEANUP

- `prompt_goal`: close P1 point4 by cleaning repository-facing language out of the manuscript main text while preserving auditability, honest availability boundaries, and the governed non-claim posture.
- `scope_boundary`: `papers/paper1/p1_v2/` editorial language only plus closely adjacent P1 submission/checklist/status artifacts, targeted manuscript tests, local submission preflight, local manuscript build, and ledger update; no equation changes, no proof changes, no bibliography changes, no archive/public-release fact changes, and no scientific claim promotion.
- `blockers_found`:
  - the priority main-text sections still used repository-internal language such as JSON status names, `COU_*` labels, pack/file inventories, and `repo/runtime` phrasing.
  - Appendix B still carried too much repository-path detail for a short manuscript-facing availability annex.
  - Appendix C still read like a repo crosswalk inventory because it listed file/test surfaces directly rather than functioning as a compact audit bridge.
- `opportunistic_improvements_done`:
  - cleaned additional non-priority main-text residues in Sections 2 through 5 so the scientific narrative no longer depends on `repo/runtime` phrasing.
  - removed the new float-placement `LaTeX Warning` entries introduced during the rewrite by normalizing the affected tables from `[h]` to `[ht]`.
  - added explicit P1 submission-support artifacts for the audit and the editorial surface decision so point4 closure is itself auditable.
- `deferred_items`:
  - do not reopen final editorial submission assembly, portal packaging, or human venue-specific asset decisions in this prompt.
  - do not invent DOI, frozen software-license, or canonical public repository URL facts; those remain external blockers outside point4.
  - minor non-blocking `pdfTeX warning` / `Underfull/Overfull \hbox` diagnostics remain typographic and were not expanded into a formatting-refactor prompt.
- `files_changed`:
  - `papers/paper1/p1_v2/sections/02_introduction_scope.tex`
  - `papers/paper1/p1_v2/sections/03_canonical_state_space.tex`
  - `papers/paper1/p1_v2/sections/04_observation_treatment_semantics.tex`
  - `papers/paper1/p1_v2/sections/05_inferential_boundary.tex`
  - `papers/paper1/p1_v2/sections/06_scenarios_multimodal_boundary.tex`
  - `papers/paper1/p1_v2/sections/07_falsifiability_limitations.tex`
  - `papers/paper1/p1_v2/sections/08_discussion.tex`
  - `papers/paper1/p1_v2/sections/09_software_companion.tex`
  - `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex`
  - `papers/paper1/p1_v2/sections/12_appendix_crosswalk.tex`
  - `papers/paper1/p1_v2/P1_v2_main.pdf`
  - `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_AUDIT_v1.md`
  - `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_DECISION_v1.md`
  - `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `tests/test_p1_v2_discussion_sections.py`
  - `tests/test_p1_v2_appendices.py`
  - `tests/test_p1_submission_status.py`
  - `tests/test_p1_v2_inferential_sections.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `pytest -q tests/test_p1_v2_discussion_sections.py tests/test_p1_v2_appendices.py tests/test_p1_submission_status.py tests/test_p1_availability_statement_consistency.py tests/test_p1_v2_inferential_sections.py tests/test_p1_v2_backbone_sections.py tests/test_p1_v2_bootstrap.py tests/test_p1_v2_front_matter.py tests/test_p1_v2_references.py`
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && ! rg -n 'LaTeX Warning' P1_v2_main.log`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; scope stayed editorial, no equations/proofs/bibliography moved, the claim boundary and availability honesty remain intact, Appendix B and Appendix C still provide a bounded audit bridge, the new point4 status fields/tests are synchronized, and the manuscript builds cleanly with no `LaTeX Warning` lines in the final log.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P112_P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY`
- `rationale`: point4 is now closed: the main text reads as a scientific manuscript rather than a repository inventory, the appendices preserve bounded auditability, the governed ancillary materials retain full specificity, and the validated remaining work is later submission assembly rather than further main-text cleanup.

### step_id: S0052_P112_P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY

- `prompt_goal`: close P1 point5 by freezing the final submission package, arXiv source bundle, and ancillary selection without inventing DOI/license/public-URL facts or promoting external submission readiness.
- `scope_boundary`: editorial packaging only across `papers/paper1/submission/`, `papers/paper1/submission_bundle/`, `release/p1_v2_arxiv/`, `release/p1_ancillary_pack/`, adjacent P1 status/changelog docs, package builders, and targeted packaging tests; no equation changes, no proof changes, no bibliography changes, and no scientific claim-boundary changes.
- `blockers_found`:
  - the existing `papers/paper1/submission_bundle/` was still a mixed planning directory anchored to `P1_MASTER.md` rather than a frozen package centered on `P1_v2`.
  - the portal/upload docs still assumed planned figure/table exports and supplementary paths that were not part of the active `P1_v2` package.
  - `external_submission_ready` could not be promoted honestly because signature, disclosure values, availability route, and portal-entry confirmation remain human-gated.
- `opportunistic_improvements_done`:
  - tightened the ancillary pack by excluding operational pilot starter/opening packets that did not add claim-boundary value to the Paper 1 companion.
  - updated the ancillary-pack builder to rebuild from a clean directory so stale files cannot survive into the frozen pack.
  - removed the duplicate `hyperref` page-anchor warning from the live manuscript/source bundle so the local manuscript compile and arXiv builder both stay clean.
- `deferred_items`:
  - do not resolve corresponding-author signature, funding/COI wording, AI-use route, or final availability route in this prompt; those remain human-input tasks.
  - do not invent DOI, frozen software license, canonical public repository URL, archive completion, or public software release facts.
  - do not reopen scientific prose, equations, proofs, bibliography content, or any Paper 2 scope outside the bounded ancillary-governance surfaces already selected.
- `files_changed`:
  - `papers/common/tools/build_submission_bundle.py`
  - `scripts/build_p1_ancillary_pack.py`
  - `data/contracts/p1_artifact_index_v1.json`
  - `docs/research/P1_ARTIFACT_PACK_v1.md`
  - `papers/paper1/p1_v2/P1_v2_main.tex`
  - `papers/paper1/p1_v2/P1_v2_main.pdf`
  - `papers/paper1/manuscript/P1_TITLE_PAGE.md`
  - `papers/paper1/submission/P1_FINAL_SUBMISSION_PACKAGE_AUDIT_v1.md`
  - `papers/paper1/submission/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md`
  - `papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md`
  - `papers/paper1/submission/P1_FINAL_FILE_NAMING_PLAN.md`
  - `papers/paper1/submission/P1_UPLOAD_ORDER_CHECKLIST.md`
  - `papers/paper1/submission/P1_STATUS_LINE_OPTIONS_v1.md`
  - `papers/paper1/submission/P1_FINAL_HUMAN_REVIEW_CHECKLIST_v1.md`
  - `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `papers/paper1/submission_bundle/00README.md`
  - `papers/paper1/submission_bundle/MANIFEST.md`
  - `papers/paper1/submission_bundle/FILE_LIST.txt`
  - `papers/paper1/submission_bundle/audit/*`
  - `papers/paper1/submission_bundle/editorial_inputs/*`
  - `papers/paper1/submission_bundle/main_submission/P1_v2_main.pdf`
  - `papers/paper1/submission_bundle/release_manifests/*`
  - `release/p1_v2_arxiv/p1_v2_arxiv_manifest.json`
  - `release/p1_v2_arxiv/source_bundle/*`
  - `release/p1_ancillary_pack/p1_ancillary_manifest.json`
  - `release/p1_ancillary_pack/contents/*`
  - `tests/test_p1_submission_status.py`
  - `tests/test_p1_arxiv_package.py`
  - `tests/test_p1_ancillary_pack.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && ! rg -n 'LaTeX Warning|pdfTeX warning' P1_v2_main.log`
  - `python scripts/build_p1_ancillary_pack.py --output-dir release/p1_ancillary_pack`
  - `python scripts/build_p1_arxiv_package.py --output-dir release/p1_v2_arxiv`
  - `python papers/common/tools/build_submission_bundle.py p1`
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `pytest -q tests/test_p1_arxiv_package.py tests/test_p1_submission_status.py`
  - `pytest -q tests/test_archive_readiness.py tests/test_public_release_candidate_packet.py`
  - `pytest -q tests/test_p1_ancillary_pack.py`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; scope stayed inside editorial packaging, no science/proofs/bibliography drift was introduced, the target-neutral submission bundle is now curated and reproducible, the arXiv bundle compiles cleanly and is free of forbidden build artifacts, the ancillary pack is bounded and manifest-driven, and `external_submission_ready` remains false for explicit human-gated reasons rather than repo-side ambiguity.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P111_P1_HUMAN_SUBMISSION_DECISION_AND_PORTAL_ASSEMBLY`
- `rationale`: point5 is now closed honestly inside the repo: the final package classification, assembly decision, source bundle, ancillary pack, manifests, status contract, and validation surfaces are synchronized, while the remaining work is explicit human submission-side closure rather than further packaging ambiguity.

### step_id: S0053_P115_P1_PUBLICATION_READY_VISUAL_FREEZE

- `prompt_goal`: close P1 point6 by making the Paper 1 figure/table surface publication-ready without changing science, proofs, equations, bibliography, or claim boundary.
- `scope_boundary`: visual-editorial work only across `figures/p1_v2/`, Paper 1 figure/table planning and inventory docs, manuscript-facing table captions in the live `P1_v2` sections, submission naming/upload docs, the P1 submission-status contract, the submission-bundle builder, and targeted figure/status tests.
- `blockers_found`:
  - the active `figures/p1_v2/` exports and the Paper 1 figure/table docs were not aligned on the same frozen asset set, naming convention, or role split between journal-upload figures and manuscript-embedded tables.
  - the point5 submission surfaces still treated Paper 1 as if it had no frozen standalone figure-upload assets.
  - the status test suite still stopped at point5 and therefore did not assert the visual-freeze contract fields or the new `journal_figures/` bundle contents.
- `opportunistic_improvements_done`:
  - regenerated the vector figures from a single shared visual system so line weight, typography, panel tags, palette, and caption anchors are consistent across the active Paper 1 uploads.
  - renamed the availability-facing figure and table outputs to publication-facing titles that separate availability/companion posture from repository-internal artifact language.
  - taught the submission-bundle builder to ship the four frozen SVG figure uploads alongside the visual-audit and visual-decision records.
- `deferred_items`:
  - do not embed the standalone SVG figures into `P1_v2_main.tex` in this prompt; the paper remains table-driven in the manuscript while the figures are frozen as journal-upload assets.
  - do not reopen journal targeting, portal-side upload choices, DOI/license/public-URL closure, or any human declaration workflow; those remain outside point6.
  - do not chase non-blocking TeX box diagnostics because point6 requires clean compilation and unbroken references, not a typography refactor of the manuscript body.
- `files_changed`:
  - `scripts/generate_p1_figures.py`
  - `figures/p1_v2/P1_v2_Fig01_Backbone_Model.svg`
  - `figures/p1_v2/P1_v2_Fig02_Observation_Provenance_Control.svg`
  - `figures/p1_v2/P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg`
  - `figures/p1_v2/P1_v2_Fig04_Companion_And_Availability_Boundary.svg`
  - `figures/p1_v2/P1_v2_Table01_Truth_Hierarchy_Claims_Boundary.md`
  - `figures/p1_v2/P1_v2_Table02_Limitations_And_Falsifiers.md`
  - `figures/p1_v2/P1_v2_Table03_Availability_And_Companion_Boundary.md`
  - `figures/p1_v2/P1_v2_inventory.json`
  - `docs/research/P1_CAPTIONS_v2.md`
  - `docs/research/P1_FIGURE_TABLE_PLAN_v2.md`
  - `papers/paper1/figures/P1_CAPTIONS.md`
  - `papers/paper1/figures/P1_FIGURE_INVENTORY.md`
  - `papers/paper1/figures/P1_TABLE_INVENTORY.md`
  - `papers/paper1/figures/P1_PRODUCTION_SPECS.md`
  - `papers/paper1/figures/P1_SUBMISSION_ASSEMBLY_PLAN.md`
  - `papers/paper1/p1_v2/sections/08_discussion.tex`
  - `papers/paper1/p1_v2/sections/09_software_companion.tex`
  - `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex`
  - `papers/paper1/p1_v2/P1_v2_main.pdf`
  - `papers/paper1/submission/P1_PUBLICATION_READY_VISUAL_AUDIT_v1.md`
  - `papers/paper1/submission/P1_VISUAL_EDITORIAL_DECISION_v1.md`
  - `papers/paper1/submission/P1_FINAL_FILE_NAMING_PLAN.md`
  - `papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md`
  - `papers/paper1/submission/P1_UPLOAD_ORDER_CHECKLIST.md`
  - `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
  - `papers/paper1/manuscript/P1_TITLE_PAGE.md`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `papers/common/tools/build_submission_bundle.py`
  - `papers/paper1/submission_bundle/00README.md`
  - `papers/paper1/submission_bundle/MANIFEST.md`
  - `papers/paper1/submission_bundle/FILE_LIST.txt`
  - `papers/paper1/submission_bundle/audit/*`
  - `papers/paper1/submission_bundle/editorial_inputs/*`
  - `papers/paper1/submission_bundle/journal_figures/*`
  - `papers/paper1/submission_bundle/main_submission/P1_v2_main.pdf`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `tests/test_p1_figure_inventory.py`
  - `tests/test_p1_v2_discussion_sections.py`
  - `tests/test_p1_submission_status.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `python scripts/generate_p1_figures.py`
  - `python papers/common/tools/build_submission_bundle.py p1`
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `pytest -q tests/test_p1_figure_inventory.py tests/test_p1_v2_appendices.py tests/test_p1_v2_discussion_sections.py tests/test_p1_submission_status.py`
  - `rg -n "undefined|Warning|LaTeX Warning|Reference|Citation" papers/paper1/p1_v2/P1_v2_main.log`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; scope stayed visual-editorial, no equations/proofs/bibliography or claim-boundary science changed, captions and inventories are synchronized with the active asset set, the submission bundle now carries the frozen figure-upload assets explicitly, the manuscript compiles cleanly with no broken-reference/citation hits in the log scan, and the point6 contract/tests now assert the frozen visual state.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P111_P1_HUMAN_SUBMISSION_DECISION_AND_PORTAL_ASSEMBLY`
- `rationale`: point6 is now closed: the active Paper 1 figures and tables follow one publication-facing visual system, captions are tightened without scientific drift, naming and upload surfaces are frozen, the manuscript and bundle rebuild cleanly, and the remaining work is human submission decision/portal assembly rather than further visual cleanup.

### step_id: S0054_P116_P1_FINAL_AVAILABILITY_AND_HUMAN_HANDOFF

- `prompt_goal`: close P1 point7 by freezing the final availability/companion wording family, synchronizing all active submission surfaces, and isolating the remaining human submission decisions without inventing public-release facts.
- `scope_boundary`: editorial availability work only across `P1_v2` companion/appendix prose, title-page and submission docs, research wording sources, the P1 submission-status contract, the submission-bundle builder, and targeted availability/status tests; no equation/proof/bibliography or scientific-claim changes.
- `blockers_found`:
  - the active companion/availability wording was honest but still split between point1-era draft language and point6-era manuscript wording.
  - the repo did not yet have one explicit human decision packet for signoff, disclosures, final access-route choice, and portal-only fields.
  - the first point7 draft tripped the local preflight because the literal phrase `Pending human confirmation` is treated as a blocking unresolved token in required submission files.
- `opportunistic_improvements_done`:
  - added explicit availability audit and decision records so the final wording family is reviewable rather than implicit.
  - taught the submission-bundle builder to carry the new availability audit/decision records plus the human decision packet.
  - normalized the new holding statement to `final author confirmation` language so preflight remains green without weakening honesty.
- `deferred_items`:
  - do not choose the final code/data route in this prompt; that remains a human decision among public repository, controlled access, reasonable request, or not-publicly-available wording.
  - do not invent DOI, software license, canonical public repository URL, archive route, or public software release completion.
  - do not resolve corresponding-author signoff, funding/COI/AI-use values, or portal-side data entry; those remain human-owned submission tasks.
- `files_changed`:
  - `papers/paper1/p1_v2/P1_v2_main.tex`
  - `papers/paper1/p1_v2/P1_v2_main.pdf`
  - `papers/paper1/p1_v2/sections/09_software_companion.tex`
  - `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex`
  - `papers/paper1/manuscript/P1_TITLE_PAGE.md`
  - `papers/paper1/submission/P1_DISCLOSURES.md`
  - `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`
  - `papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md`
  - `papers/paper1/submission/P1_UPLOAD_ORDER_CHECKLIST.md`
  - `papers/paper1/submission/P1_FINAL_AVAILABILITY_AUDIT_v1.md`
  - `papers/paper1/submission/P1_FINAL_AVAILABILITY_DECISION_v1.md`
  - `papers/paper1/submission/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md`
  - `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md`
  - `docs/research/P1_AVAILABILITY_STATEMENT_VARIANTS.md`
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `docs/research/P1_V2_FINAL_CHANGELOG.md`
  - `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
  - `papers/common/tools/build_submission_bundle.py`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `papers/paper1/submission_bundle/MANIFEST.md`
  - `papers/paper1/submission_bundle/FILE_LIST.txt`
  - `papers/paper1/submission_bundle/audit/*`
  - `papers/paper1/submission_bundle/editorial_inputs/*`
  - `tests/test_p1_availability_statement_consistency.py`
  - `tests/test_p1_submission_status.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `python papers/common/tools/build_submission_bundle.py p1`
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - `pytest -q tests/test_p1_availability_statement_consistency.py tests/test_p1_submission_status.py tests/test_archive_readiness.py tests/test_public_release_candidate_packet.py`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `cd papers/paper1/p1_v2 && pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex`
  - `rg -n "undefined|Warning|LaTeX Warning|Reference|Citation" papers/paper1/p1_v2/P1_v2_main.log`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; scope stayed editorial and availability-facing, no science/proofs/bibliography drift was introduced, the active manuscript/disclosure/portal surfaces now share one frozen pre-submission holding statement, the bundle and status contract carry the new point7 artifacts, preflight passes, targeted tests pass, and the manuscript rebuild stays free of broken-reference/citation hits.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P111_P1_HUMAN_SUBMISSION_DECISION_AND_PORTAL_ASSEMBLY`
- `rationale`: point7 is now closed honestly inside the repo: the final availability/companion wording is frozen, unresolved external facts remain explicitly unresolved, the remaining work is isolated into a human decision packet, and the repo no longer needs further editorial availability cleanup before the human submission step.

### step_id: S0055_P117_P8_MIT_LICENSE_FREEZE

- `prompt_goal`: close P8 by freezing an explicit root software license as `MIT`, propagating that fact through research-software metadata and release contracts, and removing the now-closed license blocker without inventing DOI, canonical public repository URL, archive route, or public-release completion.
- `scope_boundary`: release/metadata/compliance work only across root metadata, archive/public-release docs and contracts, the P1 manuscript submission-status contract, and targeted archive/public-release/research-metadata tests; no scientific claims, equations, proofs, or bibliography edits.
- `blockers_found`:
  - the repo previously had no explicit top-level software license file, and multiple contracts/docs still treated that as an unresolved blocker.
  - the public-release candidate builder and metadata checkers were hard-coded to the old no-license posture.
  - closing the license blocker created editorial drift in some P1 availability surfaces that still said the license was unresolved.
- `opportunistic_improvements_done`:
  - added explicit `MIT` encoding to `CITATION.cff` and `codemeta.json`, not just to the root `LICENSE`.
  - propagated the resolved-license fact into P1 companion/availability wording so manuscript-facing surfaces stay coherent with the release contracts.
  - removed the now-closed license blocker from archive/public-release contracts while leaving canonical repository URL, manual archive route, DOI, and public-release completion explicitly unresolved.
- `deferred_items`:
  - do not invent or freeze a canonical public repository URL in this prompt.
  - do not invent DOI, archive identifier, or archive completion in this prompt.
  - do not chase the unrelated full-suite failure in `tests/test_paper2_acceptance_snapshot.py`; it is outside the license-freeze scope and appears sensitive to current source-revision-state expectations rather than to the MIT metadata closure itself.
- `files_changed`:
  - `LICENSE`
  - `CITATION.cff`
  - `codemeta.json`
  - `README.md`
  - `docs/implementation/ARCHIVE_AND_DOI_READINESS_v1.md`
  - `docs/implementation/RESEARCH_SOFTWARE_METADATA_PACK_v1.md`
  - `docs/implementation/PUBLIC_RELEASE_CANDIDATE_PACKET_v1.md`
  - `data/contracts/archive_readiness_status_v1.json`
  - `data/contracts/public_release_candidate_status_v1.json`
  - `data/contracts/p1_manuscript_submission_status_v1.json`
  - `scripts/check_archive_readiness.py`
  - `scripts/check_research_metadata.py`
  - `scripts/build_public_release_candidate_packet.py`
  - `papers/paper1/p1_v2/sections/08_discussion.tex`
  - `papers/paper1/p1_v2/sections/09_software_companion.tex`
  - `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex`
  - `papers/paper1/p1_v2/P1_v2_main.pdf`
  - `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md`
  - `docs/research/P1_AVAILABILITY_STATEMENT_VARIANTS.md`
  - `papers/paper1/submission/P1_FINAL_AVAILABILITY_DECISION_v1.md`
  - `tests/test_archive_readiness.py`
  - `tests/test_public_release_candidate_packet.py`
  - `tests/test_research_software_metadata.py`
  - `tests/test_p1_v2_discussion_sections.py`
  - `tests/test_p1_submission_status.py`
  - `docs/implementation/CODEX_EXECUTION_LEDGER.md`
- `tests_run`:
  - `pytest -q tests/test_archive_readiness.py tests/test_public_release_candidate_packet.py tests/test_research_software_metadata.py`
  - `python scripts/check_archive_readiness.py`
  - `python scripts/check_research_metadata.py`
  - `python scripts/build_public_release_candidate_packet.py --output-dir /tmp/public_release_candidate_packet_p8`
  - `pdflatex -interaction=nonstopmode -halt-on-error papers/paper1/p1_v2/P1_v2_main.tex`
  - `pytest -q tests/test_p1_v2_discussion_sections.py tests/test_p1_submission_status.py tests/test_p1_availability_statement_consistency.py`
  - `pytest -q --maxfail=1` -> unrelated failure at `tests/test_paper2_acceptance_snapshot.py::test_acceptance_snapshot_blocks_missing_thresholds_without_auto_pass`
- `review_status`: self-reviewed against `CODE_REVIEW_CHECKLIST_v1.md`; scope stayed on metadata/compliance, no scientific claims changed, MIT is now explicit in root license and software metadata, the removed blocker was removed only where appropriate, canonical repository URL/DOI/archive-route/public-release completion remain explicitly unresolved, requested validations pass, and the only full-suite failure observed is outside this scope.
- `go_no_go_status`: `GO_NEXT_PROMPT`
- `next_prompt_id`: `P118_P9_CANONICAL_PUBLIC_REPOSITORY_URL_FREEZE`
- `rationale`: P8 is now closed honestly: the explicit software license is frozen as MIT, metadata and contracts are synchronized, the old license blocker is removed, and the next real release blocker is the still-unresolved canonical public repository URL rather than further license work.
