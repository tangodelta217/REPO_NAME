# Codex Execution Protocol v1

## Purpose

Freeze a stable execution workflow for future Codex prompts in `Myopia Digital Twin`.

This protocol is operational, not scientific. It must not override:

- `spec/`
- `docs/adr/`
- `docs/research/`
- `README.md`
- `docs/clinical/`

## Repo Boundary

This protocol is allowed to govern:

- preflight and scope discipline;
- opportunistic-fix policy;
- test and self-review expectations;
- structured handoff between prompts;
- deferred-item logging.

This protocol is not allowed to:

- redefine the scientific canon;
- justify runtime or schema drift against `spec/`;
- promote implementation convenience into scientific truth.

## Mandatory Read Stack Before Every Task

Before touching code or docs for any future prompt:

1. read `AGENTS.md`;
2. read `PLANS.md`;
3. read `docs/implementation/CODEX_EXECUTION_LEDGER.md`;
4. then read the task-relevant canon required by `AGENTS.md`.

Minimum consequence:

- no prompt starts editing before this read stack is complete;
- no prompt may claim hidden context from prior prompts as a substitute for this read stack.

## Required Preflight

Every prompt must emit a brief preflight before substantive edits.

The preflight must state:

1. `scope_real`
2. `blockers_in_scope`
3. `opportunistic_improvements_in_scope`
4. `scientific_or_contract_drift_risk`

Preflight rules:

- keep it brief and operational;
- mention only blockers that matter for the prompt at hand;
- list at most `3` opportunistic improvements;
- if there are no opportunistic improvements, say so explicitly.

## Scope Gate

Extra improvements are allowed only if all conditions hold:

1. same scientific or architectural objective as the prompt;
2. same contract surface or directly neighboring files;
3. does not open a new branch of the project;
4. fits in one reasonable pass;
5. total opportunistic improvements for the prompt stays at `<= 3`.

If any condition fails:

- do not implement the extra item;
- record it in the ledger as `deferred`.

## Out-Of-Scope Rule

When something out of scope appears:

- do not silently expand the task;
- do not recursively chase it;
- do not open a second redirection chain;
- log it in `CODEX_EXECUTION_LEDGER.md` under `deferred_items`.

## Loop Prevention

Each prompt may perform at most:

- `1` refinement / redirection of scope;
- `3` opportunistic improvements.

After that, the prompt must resolve to exactly one terminal state:

- `GO_NEXT_PROMPT`
- `REPEAT_CURRENT_PROMPT_WITH_REFINED_SCOPE`
- `STOP_FOR_HUMAN_REVIEW`

Interpretation:

- `GO_NEXT_PROMPT`: scoped work is done, residual items are deferred or intentionally left out.
- `REPEAT_CURRENT_PROMPT_WITH_REFINED_SCOPE`: same area, but one sharper follow-up is required.
- `STOP_FOR_HUMAN_REVIEW`: blocked by ambiguity, risk, missing authority or conflicting constraints.

No prompt may emit more than one terminal state.

## Next-Prompt Rule

Every prompt must recommend exactly one `next_prompt_id`.

Rules:

- exactly one id;
- no unordered list of alternatives;
- if terminal state is `STOP_FOR_HUMAN_REVIEW`, `next_prompt_id` should still point to the human-review or unblock step.

## Validation Rule

Every prompt must run:

- relevant tests for the touched surface;
- full suite if public contracts, schemas or public CLI are touched;
- self-review of the diff before closing.

Minimum self-review checks:

1. scope creep check;
2. scientific drift / overclaim check;
3. contract and docs alignment check;
4. test sufficiency check;
5. residual deferred items check.

If tests are not run, the prompt must say why.

## Scientific Guardrails That This Protocol Must Preserve

This workflow layer must preserve, not reinterpret, the canon:

- `x_t = [L_t, C_t, N_t]^T`
- `Delta = 1 month`
- `AL` primary structural endpoint
- `SER/SE` secondary clinical output
- no new latent states in v1
- no free process noise
- `beta_C` relative / dimensionless
- `beta_N` direct optical ortho-k channel
- observation with provenance
- set-valued inference and abstention when support is insufficient

## Required Close-Out Block

Every prompt should end with a structured handoff containing, at minimum:

- `terminal_state`
- `next_prompt_id`
- `scope_completed`
- `blockers_remaining`
- `deferred_items`
- `tests_run`
- `self_review_status`

The same prompt must also append or refresh one ledger entry in:

- `docs/implementation/CODEX_EXECUTION_LEDGER.md`

## Recommended Prompt Skeleton

Use this shape for future prompts:

```text
prompt_id: PXXX_SHORT_NAME

Goal:
- one scoped objective

Read first:
- AGENTS.md
- PLANS.md
- docs/implementation/CODEX_EXECUTION_LEDGER.md
- task-relevant canon

Execution rules:
- do a brief preflight
- fix only direct blockers and low-churn opportunistic items
- max 3 opportunistic improvements
- log out-of-scope items as deferred
- run relevant tests
- run full suite if contracts/schemas/public CLI are touched
- self-review the diff
- end with exactly one terminal_state and one next_prompt_id
```

## Relationship To Other Files

- `AGENTS.md`: repo-wide contract and scientific boundary
- `PLANS.md`: prompt queue and prompt-id convention
- `docs/implementation/CODEX_EXECUTION_LEDGER.md`: reusable execution log
- `.agents/skills/myopia_step_gate/SKILL.md`: reusable skill wrapper for this protocol
- `docs/implementation/CODE_REVIEW_CHECKLIST_v1.md`: self-review checklist
