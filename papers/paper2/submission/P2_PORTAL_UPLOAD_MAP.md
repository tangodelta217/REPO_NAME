# P2 Portal Upload Map

## Scope

Internal journal-facing upload map for `Paper 2` under the current primary target `BMJ Open Ophthalmology`.

This file is editorial only.
It does not change manuscript claims, causal boundary, or upload readiness by itself.

## Status key

- `ready in repo`
- `needs human final check`
- `missing final asset`

## Upload package map

| portal package block | local source of truth | current status | portal action | notes |
|---|---|---|---|---|
| `main manuscript file` | `papers/paper2/manuscript/P2_MASTER.md` | `missing final asset` | assemble a final uploadable manuscript file from the current manuscript source | The manuscript content exists, but no final portal upload file is present in the repo. Keep the paper empirical, `research-only`, observational, and `model-conditioned`. |
| `structured abstract` | `papers/paper2/manuscript/P2_ABSTRACT.md` | `ready in repo` | copy into the portal abstract field or the final manuscript abstract block | The abstract is locally structured as `Background / Methods / Results / Conclusions` and recorded at `244` words. |
| `research checklist / reporting worksheet` | `papers/paper2/submission/P2_RESEARCH_CHECKLIST.md` | `ready in repo` | upload only if the journal workflow asks for a reporting checklist or keep as internal package support | Repo-local research checklist now stages STROBE/RECORD plus partial TRIPOD/TRIPOD+AI coverage against the current manuscript. |
| `title page` | `papers/paper2/manuscript/P2_TITLE_PAGE.md` | `needs human final check` | transfer title-page metadata only after confirming article-type label, author block, affiliations, corresponding author, and declarations | Journal target, working article type, title, short title, keywords, and counts are present. Human metadata remains unresolved locally. |
| `cover letter` | `papers/paper2/manuscript/P2_COVER_LETTER.md` | `needs human final check` | upload or paste after confirming final signer identity and signature block | Scientific framing is correct for `BMJ Open Ophthalmology`. The corresponding-author signature is still pending locally. |
| `data availability statement` | `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/common/DATA_AVAILABILITY_STATEMENT_STUBS.md` | `needs human final check` | select one final BMJ-facing data-availability route and transfer it into the portal/manuscript | BMJ requires a `Data Availability Statement`. Repo-local stubs now exist, but repository or archive details, release identifier, and access route remain unresolved locally. |
| `code availability` | `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md` | `needs human final check` | select one final code / reproducibility-artifact route and keep it aligned with the data-availability posture | Do not imply unrestricted reuse or public access unless confirmed. |
| `ethics / governance wording` | `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md` | `needs human final check` | transfer only institutionally accurate wording confirmed for submission | Ethics / IRB / waiver / consent / governance language remains unresolved locally. Do not infer or paraphrase institutionally sensitive wording. |
| `patient and public involvement statement if requested by portal` | `papers/common/PATIENT_PUBLIC_INVOLVEMENT_STATEMENT_STUBS.md` | `needs human final check` | use only if the portal or journal requests a PPI statement | No explicit PPI route is closed locally; final yes/no wording remains a human confirmation task. |
| `AI disclosure` | `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/common/AI_USE_DISCLOSURE.md` | `needs human final check` | insert the final yes/no AI-use statement where the portal or manuscript workflow requires it | Repo-local stubs now exist, but the journal memo still requires human confirmation of use versus non-use and final placement. |
| `funding / COI / acknowledgements / CRediT` | `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/manuscript/P2_TITLE_PAGE.md` | `needs human final check` | transfer only once the final human declarations are closed | No nil-funding or nil-COI wording should be assumed unless explicitly confirmed. |
| `figure files` | `papers/paper2/figures/P2_SUBMISSION_ASSEMBLY_PLAN.md`; `papers/paper2/figures/P2_FIGURE_TABLE_SELECTION.md`; `papers/paper2/figures/P2_CAPTIONS.md`; `papers/paper2/figures/P2_PRODUCTION_SPECS.md` | `missing final asset` | export and name final figure files before upload | The recommended main-text figure set is `Figure 2`, `Figure 3`, `Figure 4`, and `Figure 5`. Production specs now exist for the current set, but all entries still show `ready to export = no` and `ready to submit = no`, and no staged figure asset is present locally. |
| `table files` | `papers/paper2/figures/P2_SUBMISSION_ASSEMBLY_PLAN.md`; `papers/paper2/figures/P2_FIGURE_TABLE_SELECTION.md`; `papers/paper2/figures/P2_CAPTIONS.md`; `papers/paper2/figures/P2_PRODUCTION_SPECS.md` | `missing final asset` | export and name final table files before upload | The recommended main-text table set is currently `Table 4` only under the `5 total figures/tables` cap. Production specs now exist for the current table target, but no exported or staged table asset is present locally. |
| `supplementary files if used` | `papers/paper2/figures/P2_SUBMISSION_ASSEMBLY_PLAN.md`; `papers/paper2/submission/P2_JOURNAL_ADAPTATION.md`; `papers/common/SUBMISSION_MASTER_CHECKLIST.md` | `needs human final check` | decide at the portal whether any supplementary package is actually being uploaded | Supplementary policy remains `not clearly specified` locally. Do not depend on supplement as overflow. |

## Current 5-item main-text lock used by the repo

The current assembly packet supports this recommended main-text set under the operational BMJ cap:

1. `Figure 2`
2. `Figure 3`
3. `Figure 4`
4. `Figure 5`
5. `Table 4`

Any change to that set is a manual editorial decision and must preserve:

- provenance visibility;
- replay-window and block-reason visibility;
- governance-state visibility;
- ranking stability as `model-conditioned`, not therapeutic superiority;
- explicit non-claims and limitations.

## Manual checks at submission portal

- Confirm the final submission-site article-type label.
- Confirm whether the portal requests separate upload of:
  - title page
  - cover letter
  - data availability statement
  - ethics/governance wording
  - AI-use disclosure
- Confirm whether the portal asks for any field not explicitly documented in the current repo.
- If the portal requests an undocumented field, treat it as `manual check at submission portal`; do not infer a value from nearby text.

## Current repo-facing readiness summary

- `ready in repo`:
  - structured abstract source text
  - research checklist / reporting worksheet
  - journal-facing framing and target alignment
  - local `5-item` assembly plan
  - figure/table production specs for the current recommended main-text set
- `needs human final check`:
  - title page metadata
  - article-type label
  - cover-letter signoff
  - declarations
  - data/code availability wording
  - ethics/governance wording
  - PPI yes/no route if requested
  - AI-use yes/no route and placement
  - supplementary decision
- `missing final asset`:
  - final uploadable manuscript file
  - final figure files
  - final table files

## Boundary reminder

Nothing in this upload map should be used to push `Paper 2` toward:

- causal inference;
- comparative-effectiveness framing;
- therapeutic-superiority claims;
- threshold approval claims;
- clinical-readiness or deployment framing.
