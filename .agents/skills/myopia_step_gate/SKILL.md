---
name: myopia_step_gate
description: Use when working in the Myopia Digital Twin repo to enforce the required preflight, scope gate, bounded opportunistic fixes, mandatory tests, self-review, ledger update, and single-step handoff with exactly one terminal state and one next_prompt_id.
metadata:
  short-description: Repo-specific prompt gate for Myopia Digital Twin
---

# Myopia Step Gate

Use this skill for tasks inside `Myopia Digital Twin` when the work should follow the repo execution protocol and avoid open-ended prompt loops.

## Read Order

Before editing:

1. read `AGENTS.md`;
2. read `PLANS.md`;
3. read `docs/implementation/CODEX_EXECUTION_LEDGER.md`;
4. then read task-relevant canon per `AGENTS.md`.

If any of those files are missing or stale, fix the workflow issue first only if it is in scope; otherwise log it as deferred.

## Mandatory Preflight

Emit a brief preflight with exactly these ideas:

- `scope_real`
- `blockers_in_scope`
- `opportunistic_improvements_in_scope`
- `scientific_or_contract_drift_risk`

Rules:

- max `3` opportunistic improvements;
- only include extras that stay in the same goal and same nearby contract surface;
- if an issue is outside scope, do not implement it here.

## Scope Gate

Only fix an extra improvement if all are true:

1. same scientific or architectural objective;
2. same contract surface or neighboring files;
3. no new branch of project work;
4. can be completed in one reasonable pass.

Otherwise:

- leave it alone;
- add it to `deferred_items` in the ledger.

## Loop Guard

Per prompt:

- max `1` refined-scope redirection;
- max `3` opportunistic improvements;
- end with exactly one terminal state:
  - `GO_NEXT_PROMPT`
  - `REPEAT_CURRENT_PROMPT_WITH_REFINED_SCOPE`
  - `STOP_FOR_HUMAN_REVIEW`
- recommend exactly one `next_prompt_id`.

## Validation

Always run:

- relevant tests for touched files;
- full suite if contracts, schemas or public CLI are touched;
- self-review before close-out.

For self-review, use:

- `docs/implementation/CODE_REVIEW_CHECKLIST_v1.md`

For the full protocol, read:

- `docs/implementation/CODEX_EXECUTION_PROTOCOL_v1.md`

## Required Handoff

Before finishing:

1. update `docs/implementation/CODEX_EXECUTION_LEDGER.md`;
2. include one terminal state;
3. include one `next_prompt_id`;
4. list deferred items explicitly.
