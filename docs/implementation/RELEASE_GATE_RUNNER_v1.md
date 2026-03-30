# RELEASE_GATE_RUNNER_v1

## Purpose

This document freezes the local-first workflow for deterministic release-posture and release-gate checking.

The goal is to replace manual markdown inspection with an executable local check that reads the existing machine-readable governance artifacts and returns:

- machine-readable JSON
- a short human summary
- deterministic exit codes

This runner is:

- local-first
- deterministic
- non-clinical
- CI-ready
- not dependent on secrets, GitHub, or external services

## Canonical Entry Points

CLI:

```bash
python -m myopia_twin.cli.check_release_posture
```

Portable shell wrapper:

```bash
./scripts/run_release_gate_check.sh
```

Make targets:

```bash
make check-release-posture
make check-release-posture-paper2
```

## Exit Codes

- `0`: pass
- `2`: blocked
- `3`: error

## Minimum Governed Checks

The runner currently checks:

- `data/contracts/release_posture_status_v1.json`
- `data/contracts/release_gate_registry_v1.json`
- `data/contracts/context_of_use_registry_v1.json`
- `COU_CLINICAL_DECISION_SUPPORT` remains blocked
- no remaining `P0`
- release gates are active
- the Paper 2 bundle posture is already contract-hardened
- `legacy_flat_fallback_release_eligible == false`
- `B02` is not back to `P0`
- `make certify-v1` does not invoke `make test-legacy`
- if a Paper 2 release bundle directory is provided and exists, it validates against the bundle contract

## Paper 2 Bundle Validation

Optional validation:

```bash
python -m myopia_twin.cli.check_release_posture \
  --paper2-bundle-dir results/paper2/release_bundle
```

Required validation:

```bash
python -m myopia_twin.cli.check_release_posture \
  --paper2-bundle-dir results/paper2/release_bundle \
  --require-paper2-bundle
```

This uses the canonical bundle validator already frozen in:

- [bundle_contract.py](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/src/myopia_twin/paper2/bundle_contract.py)

## Output Shape

The runner emits JSON to `stdout`.

Key fields:

- `contract_version`
- `final_status`
- `exit_code`
- `release_scope`
- `release_posture_contract_version`
- `release_gate_registry_version`
- `paper2_bundle_dir`
- `require_paper2_bundle`
- `summary`
- `checks`

The short human summary is emitted to `stderr` by default.

## Design Decisions

### Evidence Established

- The repo already has machine-readable release posture, context-of-use, release-gate registry, and Paper 2 bundle contracts.
- The repo already has deterministic local CLIs and make targets for adjacent release surfaces.

### Working Hypothesis

- A local-first runner reduces governance drift and makes later CI wiring lower risk.

### Design Decision

- The runner is fail-closed on blocked governance states.
- Missing Paper 2 bundle output is `skipped` by default and `blocked` only when `--require-paper2-bundle` is set.
- The runner checks release-path legacy leakage through current machine-readable posture plus `Makefile` behavior, not through heuristic repo-wide prose scanning.

### Speculation

- Broader CI orchestration or multi-environment release automation.
- Automatic tagging or publication workflows.

## CI Posture

No GitHub Actions scaffold was added in this pass.

This is intentionally a **CI-ready local workflow** first:

- the command is stable;
- the exit codes are stable;
- the JSON contract is stable;
- future CI can call the same entrypoint without redefining governance logic.
