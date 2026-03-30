# Code Review Checklist v1

## Purpose

Short self-review checklist for Codex prompts in this repo.

Use it before closing any task, even if the change is documentation-only.

## Checklist

- `scope`: did the diff stay inside the real prompt scope?
- `science`: did the change preserve the canon and avoid overclaim?
- `contracts`: if a visible contract changed, were docs/tests/schemas updated together?
- `tests`: were the relevant tests run, and was full suite run when required?
- `deferred`: were out-of-scope findings logged instead of silently implemented?
- `handoff`: does the close-out contain exactly one terminal state and one `next_prompt_id`?
- `ledger`: was `docs/implementation/CODEX_EXECUTION_LEDGER.md` updated?

## Terminal-State Reminder

Allowed terminal states:

- `GO_NEXT_PROMPT`
- `REPEAT_CURRENT_PROMPT_WITH_REFINED_SCOPE`
- `STOP_FOR_HUMAN_REVIEW`

Only one is allowed per prompt.
