# Legacy Quarantine And Cutover v1

## Scope

This note documents the reporting/output cutover executed during `P002_CANONICAL_CONTRACT_CUTOVER`.

It does not change scientific canon, equations, or clinical semantics.

## Evidence Established

- The canonical counterfactual public payload now lives in `src/myopia_twin/reporting/output_contract.py`.
- `src/myopia_twin/cli/report_patient.py` should call the canonical reporting layer directly.
- `src/myopia_twin/report/counterfactual_report.py` remains present only as an explicit compatibility shim.
- Public schema filename `data/schemas/counterfactual_report.schema.json` is retained, but its payload shape now reflects the canonical contract.
- `fit_result` remains on its existing file/module surface, but its public `status` is now support-aware and no longer bypasses `fit_support_status` / `set_valued_support_status`.

## Design Decision

- Keep legacy filenames where churn is purely cosmetic.
- Remove legacy semantic ambiguity even if some file/module names remain unchanged for one release cycle.
- Prefer explicit shims over silent dual-truth payloads.

## What Was Cut Over

- `report_patient` JSON/Markdown counterfactual outputs.
- Public counterfactual schema.
- Public report CLI goldens and report tests.
- Fit report public status semantics.
- `fit_patient` CLI eye-level public status semantics.

## What Remains In Quarantine

- The `src/myopia_twin/report/` namespace still exists for fit reporting and thin compatibility wrappers.
- Legacy output filenames remain in the CLI output directory.
- Release governance and legacy release gating are still separate follow-up work.

## Explicit Compatibility Rules

- Compatibility is allowed only through thin wrappers that delegate to the canonical contract.
- Compatibility wrappers must not reintroduce legacy status names such as:
  - `fit_completed`
  - `counterfactual_completed`
  - `unsupported_for_counterfactual`
- Canonical support-aware public statuses are:
  - `supported`
  - `low_confidence`
  - `unsupported_for_individual_fit`
  - `data_quality_blocked`

## Deferred Legacy Debt

- Consolidate release gates so legacy regression checks are clearly auxiliary to v1 scientific certification.
- Decide whether to rename CLI output files from `counterfactual_report_*` to a canonical filename in a later low-risk pass.
- Decide whether fit reporting should also move physically under `src/myopia_twin/reporting/` after the public contract has stabilized.

## Brief Changelog

- `v1`: initial cutover/quarantine note added during canonical reporting/output contract cutover.
