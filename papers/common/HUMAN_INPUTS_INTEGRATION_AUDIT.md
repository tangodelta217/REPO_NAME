# Human Inputs Integration Audit

## Scope

Audit of the attempted propagation of human-confirmed editorial metadata into `Paper 1` and `Paper 2` submission materials.

This pass is:

- `docs-only`;
- `science-preserving`;
- editorial only.

It does not reopen scientific scope, alter claims, or relax any journal-boundary constraint.

## Source files reviewed

- `papers/common/HUMAN_INPUTS_PACKET.md`
- `papers/paper1/submission/P1_HUMAN_INPUTS_FORM.md`
- `papers/paper2/submission/P2_HUMAN_INPUTS_FORM.md`

## Destination files considered

- `papers/paper1/manuscript/P1_TITLE_PAGE.md`
- `papers/paper1/manuscript/P1_COVER_LETTER.md`
- `papers/paper1/submission/P1_DISCLOSURES.md`
- `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`
- `papers/paper2/manuscript/P2_TITLE_PAGE.md`
- `papers/paper2/manuscript/P2_COVER_LETTER.md`
- `papers/paper2/submission/P2_DISCLOSURES.md`
- `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`
- `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`
- `papers/common/SUBMISSION_MASTER_CHECKLIST.md`

## Integration result

- No explicit human-confirmed values were found in `papers/paper1/submission/P1_HUMAN_INPUTS_FORM.md`.
- No explicit human-confirmed values were found in `papers/paper2/submission/P2_HUMAN_INPUTS_FORM.md`.
- `papers/common/HUMAN_INPUTS_PACKET.md` remains a tracking packet of pending items, not a source of confirmed values.
- Because no explicit values were present, no editorial metadata was propagated into destination files.

## Fields verified as still unresolved

### P1

- author list;
- affiliation block;
- corresponding-author details;
- funding / grant details;
- COI wording;
- acknowledgements;
- preprint / prior dissemination;
- repository URL;
- release tag;
- data/code access posture;
- restriction wording if applicable;
- AI-use final confirmation;
- cover-letter signoff;
- final figure/table assembly choices;
- supplementary-file decision.

### P2

- final BMJ article-type label;
- author block and affiliation block;
- corresponding-author details;
- author-note extras;
- funding / grant details;
- COI wording;
- ethics / IRB / waiver / consent wording;
- governance wording;
- repository or archive details;
- release identifier;
- controlled-access pathway;
- access-restriction wording;
- AI-use final confirmation and placement;
- acknowledgements;
- cover-letter signoff;
- final main-text figure/table selection;
- supplementary-file decision.

## Checklist impact

- No `PASS` state was upgraded.
- No `TBD` state was downgraded or removed.
- `papers/common/SUBMISSION_MASTER_CHECKLIST.md` was intentionally left unchanged because no human input was actually integrated.

## Operational note

If completed forms exist outside the current repo state, they must be copied into:

- `papers/paper1/submission/P1_HUMAN_INPUTS_FORM.md`
- `papers/paper2/submission/P2_HUMAN_INPUTS_FORM.md`

before an integration pass can safely patch the downstream editorial files.
