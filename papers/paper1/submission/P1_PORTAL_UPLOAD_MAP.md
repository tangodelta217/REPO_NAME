# P1 Portal Upload Map

## Scope

Internal journal-facing upload map for `Paper 1` under the current primary target `Vision Research`.

This file is editorial only.
It does not change manuscript claims, scientific boundary, or upload readiness by itself.

## Status key

- `ready in repo`
- `needs human final check`
- `missing final asset`

## Upload package map

| portal package block | local source of truth | current status | portal action | notes |
|---|---|---|---|---|
| `main manuscript file` | `papers/paper1/manuscript/P1_MASTER.md` | `missing final asset` | assemble a final uploadable manuscript file from the current manuscript source | The manuscript content exists, but no final portal upload file is present in the repo. Do not reframe it as a method paper or validation study during assembly. |
| `title page` | `papers/paper1/manuscript/P1_TITLE_PAGE.md` | `needs human final check` | transfer title-page metadata only after confirming author block, affiliations, corresponding author, and declarations | Journal target, article type, title, short title, keywords, counts, and running head are present. Author metadata and several declarations remain unresolved locally. |
| `abstract` | `papers/paper1/manuscript/P1_ABSTRACT.md` | `ready in repo` | copy into the portal abstract field or the final manuscript abstract block | The abstract is unstructured and locally recorded at `182` words, which fits the current `Vision Research` target note. |
| `highlights if requested by portal` | `papers/paper1/manuscript/P1_HIGHLIGHTS.md` | `ready in repo` | upload only if the journal workflow asks for highlights | Repo-local highlights now exist and are bounded to the current manuscript framing. |
| `cover letter` | `papers/paper1/manuscript/P1_COVER_LETTER.md` | `needs human final check` | upload or paste after confirming final signer identity and signature block | Scientific framing is correct for `Vision Research`. The corresponding-author signature is still pending locally. |
| `declarations` | `papers/paper1/submission/P1_DISCLOSURES.md` | `needs human final check` | transfer declaration text only after confirming unresolved human fields | Funding, COI, acknowledgements, repository details, and final AI-use route remain open in the current repo state. |
| `data availability` | `papers/paper1/submission/P1_DISCLOSURES.md`; `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/common/DATA_AVAILABILITY_STATEMENT_STUBS.md` | `needs human final check` | select one final availability route and transfer it in journal-conformant wording | Repo-local stubs now exist, but repository URL, release tag, and access posture remain unresolved locally. Do not imply public release by default. |
| `code availability` | `papers/paper1/submission/P1_DISCLOSURES.md`; `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md` | `needs human final check` | select one final code-availability route and transfer it in journal-conformant wording | Use the same release/access posture as the final availability statement unless a justified distinction is confirmed. |
| `patient and public involvement statement if requested by portal` | `papers/common/PATIENT_PUBLIC_INVOLVEMENT_STATEMENT_STUBS.md` | `needs human final check` | use only if the portal or journal requests a PPI statement for this manuscript type | No explicit PPI route is closed locally; final yes/no wording remains a human confirmation task. |
| `AI disclosure` | `papers/paper1/submission/P1_DISCLOSURES.md`; `papers/common/AI_USE_DISCLOSURE.md` | `needs human final check` | insert the final yes/no AI-use statement where the journal workflow requires it | Repo-local stubs now exist, but the current journal note still requires human confirmation of use versus non-use and final placement. |
| `ethics statement if requested by portal` | `papers/paper1/submission/P1_DISCLOSURES.md` | `needs human final check` | use only if the portal explicitly requests ethics wording for this manuscript type | The current local statement is suitable as a draft, but portal use remains manual. |
| `figure files` | `papers/paper1/figures/P1_SUBMISSION_ASSEMBLY_PLAN.md`; `papers/paper1/figures/P1_FIGURE_TABLE_SELECTION.md`; `papers/paper1/figures/P1_CAPTIONS.md`; `papers/paper1/figures/P1_PRODUCTION_SPECS.md` | `missing final asset` | export and name final figure files before upload | The planned main-text set is `Fig 1` through `Fig 4`. Production specs now exist for all planned figures, but all entries still show `ready to export = no` and `ready to submit = no`, and no staged figure asset is present locally. |
| `table files` | `papers/paper1/figures/P1_SUBMISSION_ASSEMBLY_PLAN.md`; `papers/paper1/figures/P1_FIGURE_TABLE_SELECTION.md`; `papers/paper1/figures/P1_CAPTIONS.md`; `papers/paper1/figures/P1_PRODUCTION_SPECS.md` | `missing final asset` | export and name final table files before upload | The planned main-text set is `Table 1` through `Table 4`. Production specs now exist for all planned tables, but all entries still show `ready to export = no` and `ready to submit = no`, and no staged table asset is present locally. |
| `supplementary files if used` | `papers/paper1/manuscript/P1_TECHNICAL_SUPPLEMENT.md`; `papers/paper1/figures/P1_SUBMISSION_ASSEMBLY_PLAN.md`; `papers/common/SUBMISSION_MASTER_CHECKLIST.md` | `needs human final check` | decide at the portal whether the technical supplement is uploaded as supplementary material for the current journal package | A technical supplement exists locally and is now cited from the main text, but no external supplementary route is committed yet. Do not assume upload without an explicit human decision. |

## Manual checks at submission portal

- Confirm whether the portal requires separate upload of:
  - title page
  - cover letter
  - declarations
  - data availability statement
  - AI-use disclosure
- Confirm whether the portal requests any field not explicitly documented in the current repo.
- If the portal requests an undocumented field, treat it as `manual check at submission portal`; do not infer a value from nearby text.

## Current repo-facing readiness summary

- `ready in repo`:
  - abstract source text
  - highlights file
  - journal-facing framing and target alignment
  - figure/table production specs for the planned main-text set
  - technical supplement draft
- `needs human final check`:
  - title page metadata
  - cover-letter signoff
  - declarations
  - availability / code-access wording
  - PPI yes/no route if requested
  - AI-use yes/no route
  - supplementary decision
- `missing final asset`:
  - final uploadable manuscript file
  - final figure files
  - final table files

## Boundary reminder

Nothing in this upload map should be used to push `Paper 1` toward:

- a validation study;
- a clinical tool paper;
- a causal paper;
- a therapeutic-ranking paper.
