# Release Blockers Audit v1

## Scope

This audit consolidates the current release-facing blockers and operational credibility gaps of the `Myopia Digital Twin` repo as of `2026-03-29`.

This is a workflow and release-readiness audit, not a scientific spec change.

## Classification Rule

Only blockers that materially affect one or more of the following are included:

- user-facing contract credibility;
- scientific traceability at release time;
- release gating or certification clarity;
- pilot-grade observational trustworthiness;
- Paper 2 artifact governance;
- machine-readable external dataset planning.

Backlog items that do not materially affect release posture are intentionally excluded.

## Truth Labels Used In This Audit

- `Evidence Established`: directly supported by current spec, ADR, runtime, schemas, tests, or current repo docs.
- `Working Hypothesis`: plausible but still falsifiable interpretation of current implementation consequences.
- `Design Decision`: current repo choice that is neither raw evidence nor mathematical canon.
- `Speculation`: not used as blocker evidence in this audit.

## Executive Summary

`Evidence Established`

- The repo has a strong v1 scientific core, explicit provenance-aware observation handling, set-valued inference, abstention-aware reporting, and substantial Paper 2 governance scaffolding.
- The main release-facing weakness is no longer mathematical closure. It is contract and governance consolidation.

`Design Decision`

- This audit prioritizes blockers that affect release credibility over broader architecture cleanup.

`Working Hypothesis`

- A small number of cutover and governance tasks would materially improve operational trust without changing the scientific core.

## Prioritized Blockers

### B01. Canonical Counterfactual Contract Cutover Is Incomplete

- `family`: `canonical contract cutover`
- `severity`: `P0`
- `why_it_matters`:
  - The repo currently has two parallel output surfaces for counterfactuals: the newer canonical contract in `src/myopia_twin/reporting/` and the older user-facing report path in `src/myopia_twin/report/`.
  - Public CLI/report generation still routes through the legacy-facing path, so the release-visible output is not yet aligned with the canonical contract that encodes the current non-causal, model-conditioned semantics.
- `affected_modules`:
  - `src/myopia_twin/report/counterfactual_report.py`
  - `src/myopia_twin/reporting/output_contract.py`
  - `src/myopia_twin/reporting/render_markdown.py`
  - `src/myopia_twin/cli/report_patient.py`
  - `tests/test_report_patient_cli.py`
  - `tests/test_counterfactual_outputs.py`
- `user_facing_risk`:
  - Users can encounter legacy status labels and legacy report semantics even though the repo now documents a stricter canonical contract.
- `scientific_risk`:
  - A split output layer increases the chance that model-conditioned outputs are interpreted with older semantics or weaker disclaimers.
- `fix_strategy`:
  - Cut over `report_patient` and adjacent report builders to the canonical `reporting/` contract.
  - Keep a narrow compatibility shim only where explicitly needed.
  - Update schemas, examples, CLI tests, and release docs in one pass.
- `can_be_fixed_in_next_prompt`: `yes`

### B02. Legacy Quarantine Still Leaks Into Release Posture

- `family`: `legacy quarantine / deprecation`
- `severity`: `P0`
- `why_it_matters`:
  - The repo correctly quarantines legacy code in `myopia_twin.compat.legacy`, but the current release posture still treats legacy test execution as part of the normal release checklist.
  - This blurs the message that v1 certification is about the canonical v1 stack, not legacy equivalence.
- `affected_modules`:
  - `Makefile`
  - `docs/implementation/RELEASE_CHECKLIST_v0.1.0-rc1.md`
  - `docs/implementation/V1_CERTIFICATION_MATRIX.md`
  - `tests/test_legacy_compat_imports.py`
  - `tests/conftest.py`
  - `src/myopia_twin/compat/legacy/*`
- `user_facing_risk`:
  - Release consumers cannot easily tell whether legacy green status is optional historical compatibility or still part of the claimed product surface.
- `scientific_risk`:
  - Legacy pass/fail signals can be confused with scientific certification of the v1 core.
- `fix_strategy`:
  - Reframe release gates so legacy is explicitly auxiliary and non-blocking for v1 scientific certification unless a release is marked as compatibility-bearing.
  - Separate `v1-core gates` from `legacy quarantine regression checks` in docs and release scripts.
- `can_be_fixed_in_next_prompt`: `yes`

### B03. Release Gates And VVUQ Signals Are Split Across Too Many Artifacts

- `family`: `VVUQ and release gates`
- `severity`: `P1`
- `why_it_matters`:
  - Release-readiness logic is distributed across the release checklist, certification matrix, known limitations, release manifest tests, Paper 2 governance docs, and report contract docs.
  - There is no single current go/no-go layer that states what must be true for a scientifically credible public release versus a research-only internal release candidate.
- `affected_modules`:
  - `docs/implementation/RELEASE_CHECKLIST_v0.1.0-rc1.md`
  - `docs/implementation/V1_CERTIFICATION_MATRIX.md`
  - `docs/implementation/KNOWN_LIMITATIONS_v0.1.0-rc1.md`
  - `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`
  - `tests/test_release_manifest_v1.py`
  - `release/research_rc1_manifest.json`
- `user_facing_risk`:
  - A release can look internally "green" while still carrying unresolved credibility gaps at the contract or provenance layer.
- `scientific_risk`:
  - Verification and validation signals can be overstated if the release gate does not distinguish runtime certification, reporting cutover, and governance completeness.
- `fix_strategy`:
  - Create one release-governance gate document plus machine-readable checklist that references the canonical contract, provenance/QC closure, Paper 2 governance state, and known limitations.
  - Reduce or retire stale checklist duplication.
- `can_be_fixed_in_next_prompt`: `no`

### B04. Coefficient-Level Provenance Is Strong But Not Yet Unified At Release Surface

- `family`: `coefficient-level provenance`
- `severity`: `P1`
- `why_it_matters`:
  - The repo has substantial provenance documentation for frozen priors, unit semantics, and coefficient meaning.
  - However, this provenance is still fragmented across spec, prior files, unit ledger, research docs, and output disclaimers rather than exposed as one release-facing provenance surface.
- `affected_modules`:
  - `data/priors/*`
  - `docs/research/FROZEN_PRIOR_PROVENANCE_v1.md`
  - `docs/implementation/UNIT_LEDGER.md`
  - `spec/MATH_MODEL_v2.md`
  - `src/myopia_twin/model/symbols.py`
  - `src/myopia_twin/reporting/output_contract.py`
- `user_facing_risk`:
  - Downstream readers may understand that coefficients are frozen, but not see a single authoritative release trace from symbol to prior source to output disclaimer.
- `scientific_risk`:
  - `beta_C` and `xi` semantics can still be misread if provenance remains dispersed instead of bundled as a single release artifact.
- `fix_strategy`:
  - Add one machine-readable or release-packaged coefficient provenance manifest and link it from report/output docs.
  - Make clear which items are evidence-backed versus repo-level freeze decisions.
- `can_be_fixed_in_next_prompt`: `no`

### B05. Pilot-Grade Provenance And QC Closure Is Not Yet A Top-Level Release Gate

- `family`: `pilot-grade provenance/QC closure`
- `severity`: `P1`
- `why_it_matters`:
  - The repo has robust observation provenance, ortho-k washout policy, device harmonization policy, and QC rules.
  - What is still missing is a release-facing rule that says a pilot-grade release must demonstrate those controls are surfaced consistently in outputs and not only enforced internally.
- `affected_modules`:
  - `docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md`
  - `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`
  - `docs/clinical/ORTHO_K_WASHOUT_POLICY_v1.md`
  - `src/myopia_twin/observation/*`
  - `src/myopia_twin/io/qc_rules.py`
  - `src/myopia_twin/report/*`
  - `src/myopia_twin/reporting/*`
- `user_facing_risk`:
  - A user can receive outputs without a single obvious release-level statement that provenance/QC closure was required and passed for the canonical path.
- `scientific_risk`:
  - Observational caveats can be operationally enforced but still under-communicated at release time.
- `fix_strategy`:
  - Promote provenance/QC closure to a named release gate with explicit acceptance checks and report-surface evidence requirements.
- `can_be_fixed_in_next_prompt`: `no`

### B06. Paper 2 Artifact Governance Still Allows Legacy Flat Fallback

- `family`: `Paper 2 artifact governance`
- `severity`: `P1`
- `why_it_matters`:
  - Paper 2 governance is extensive, but some artifact paths still allow `legacy_flat_fallback`.
  - That weakens the claim that Paper 2 artifacts are governed only by the newer structured contract.
- `affected_modules`:
  - `src/myopia_twin/paper2/acceptance_input_assembler.py`
  - `src/myopia_twin/paper2/artifact_contracts.py`
  - `src/myopia_twin/paper2/release_builder.py`
  - `docs/implementation/PAPER2_ACCEPTANCE_SNAPSHOT_PIPELINE_v1.md`
  - `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`
  - `tests/test_paper2_release_builder.py`
- `user_facing_risk`:
  - Paper 2 release packages may look more governed than they truly are if fallback semantics remain acceptable.
- `scientific_risk`:
  - Governance ambiguity can weaken falsification and abstention credibility even if the underlying runtime is sound.
- `fix_strategy`:
  - Remove `legacy_flat_fallback` from release-grade artifact assembly, or confine it to explicit compatibility-only tooling that is excluded from release certification.
- `can_be_fixed_in_next_prompt`: `yes`

### B07. External Data Registry Has Human-vs-Machine Drift

- `family`: `external data registry drift`
- `severity`: `P1`
- `why_it_matters`:
  - Human-facing scouting docs now cover more datasets than the machine-readable registry and its tests.
  - That creates planning drift exactly in the layer meant to support careful external-data preparation without mixing private data into the repo.
- `affected_modules`:
  - `docs/data/REAL_DATA_REGISTRY.md`
  - `docs/data/DATASET_PRIORITY_RANKING.md`
  - `data/external/registry.yaml`
  - `src/myopia_twin/data_registry/models.py`
  - `src/myopia_twin/data_registry/validators.py`
  - `tests/test_data_registry.py`
- `user_facing_risk`:
  - Contributors may assume a dataset is registry-backed and adapter-planned when that only exists in prose.
- `scientific_risk`:
  - External validation planning can drift from what is actually machine-tracked and auditable.
- `fix_strategy`:
  - Sync the machine-readable registry with the current curated docs, while preserving explicit `unknown` or `target_only` fields where evidence is incomplete.
- `can_be_fixed_in_next_prompt`: `yes`

## Ordered Recommendation

1. Fix `B01` first: canonical counterfactual contract cutover.
2. Fix `B02` second: make legacy quarantine non-blocking for v1 release posture.
3. Fix `B06` third: remove legacy fallback from Paper 2 release-grade artifacts.
4. Fix `B07` fourth: eliminate registry drift.
5. Then consolidate `B03` and `B05` into a stronger release gate layer.

## Why Contract Cutover Comes Before Governance Gates

`Evidence Established`

- The canonical reporting contract already exists.
- The public CLI/report path still uses the older report layer.

`Design Decision`

- Governance gates should certify the actual public contract, not a split contract landscape.

Therefore the next prompt should address `contract cutover` before broader `governance gates`.

## Brief Changelog

- `v1`: initial consolidation audit created from current repo state, tests, docs, and user-facing contract review.
