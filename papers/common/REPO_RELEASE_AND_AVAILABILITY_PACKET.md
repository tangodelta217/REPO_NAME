# Repo Release And Availability Packet

## Purpose

Consolidated packet of unresolved human-supplied values for:

- repository metadata;
- archive metadata;
- code availability wording;
- data availability wording;
- ethics / IRB / waiver / governance wording.

This packet is editorial only.
It does not invent URLs, release tags, archive identifiers, ethics approvals, waiver status, consent status, or institutional governance language.

## Source scan used for this pass

- `papers/paper1/submission/P1_DISCLOSURES.md`
- `papers/paper2/submission/P2_DISCLOSURES.md`
- `papers/common/JOURNAL_TARGET_MATRIX.md`
- `papers/paper1/submission/P1_JOURNAL_ADAPTATION.md`
- `papers/paper2/submission/P2_JOURNAL_ADAPTATION.md`
- `papers/common/FINAL_SUBMISSION_AUDIT.md`

## Drafts created in this pass

- `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`
- `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`
- `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`

## Operational rule

Do not claim any of the following unless explicitly confirmed by humans:

- public repository access;
- controlled-access pathway;
- availability on reasonable request;
- non-public availability due to governance constraints;
- archive deposit;
- release identifier;
- ethics approval;
- waiver;
- consent status;
- institutional governance wording.

Keep unresolved fields unresolved.

## Repo metadata still needed

| item_id | paper | status | human input needed | destination files to patch later | notes |
|---|---|---|---|---|---|
| `RA-01` | `P1` | `required human input` | Repository URL | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper1/submission/P1_DISCLOSURES.md` | Do not assume public versus restricted access from manuscript type alone. |
| `RA-02` | `P1` | `required human input` | Release tag / version identifier | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper1/submission/P1_DISCLOSURES.md` | Use exact release naming only. |
| `RA-03` | `P2` | `required human input` | Repository URL if the release is repository-backed | `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | Leave blank if the authoritative citation path is archive-only or controlled-access only. |
| `RA-04` | `P2` | `required human input` | Release tag / version identifier | `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | Keep distinct from any archive identifier. |

## Archive metadata still needed

| item_id | paper | status | human input needed | destination files to patch later | notes |
|---|---|---|---|---|---|
| `RA-05` | `P1` | `required human input` | Archive identifier only if one will be cited | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper1/submission/P1_DISCLOSURES.md` | Do not invent DOI, accession, or persistent identifier. |
| `RA-06` | `P2` | `required human input` | Archive identifier / release identifier / accession if one exists | `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | `P2` may need an archive or controlled package identifier even if repository access is restricted. |
| `RA-07` | `P2` | `required human input` | Controlled-access pathway or request route if applicable | `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md` | Do not imply open access if the real route is mediated or restricted. |

## Code availability wording still needed

| item_id | paper | status | human input needed | destination files to patch later | notes |
|---|---|---|---|---|---|
| `RA-08` | `P1` | `required human input` | Final code-availability route | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper1/submission/P1_DISCLOSURES.md` | Choose one route only after confirming access posture: `public repository`, `controlled access`, `reasonable request`, or `not publicly available due to governance constraints`. |
| `RA-09` | `P2` | `required human input` | Final code/reproducibility-artifact route | `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | Keep `research-only` and `release-backed` wording visible. |

## Data availability wording still needed

| item_id | paper | status | human input needed | destination files to patch later | notes |
|---|---|---|---|---|---|
| `RA-10` | `P1` | `required human input` | Final research-materials / data-availability route | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper1/submission/P1_DISCLOSURES.md` | `P1` does not report a new empirical dataset, but availability wording still needs an exact final posture. |
| `RA-11` | `P2` | `required human input` | Final BMJ-facing Data Availability Statement route | `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | BMJ requires a Data Availability Statement. Do not let the statement imply unrestricted reuse unless confirmed. |
| `RA-12` | `P2` | `required human input` | Exact restriction language if access is limited | `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md` | Restriction language must match governance and legal constraints. |

## Ethics / governance wording still needed

| item_id | paper | status | human input needed | destination files to patch later | notes |
|---|---|---|---|---|---|
| `RA-13` | `P2` | `required human input` | Ethics committee / IRB name | `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | Leave blank unless exact institutionally approved name is known. |
| `RA-14` | `P2` | `required human input` | Approval / determination number | `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | Do not fabricate protocol or approval IDs. |
| `RA-15` | `P2` | `required human input` | Exact approval / exemption / waiver / non-human-subject determination status | `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | Select one route only after institutional confirmation. |
| `RA-16` | `P2` | `required human input` | Consent wording if required | `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | Do not infer waiver of consent from waiver of ethics review. |
| `RA-17` | `P2` | `required human input` | Data-governance owner and restriction wording | `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`; `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md` | Keep governance wording institutionally exact and consistent across ethics and availability sections. |

## Journal-facing alignment notes

- `P1` / `Vision Research`:
  - Keep Elsevier Option C posture visible.
  - If something cannot be shared, explain why in journal-conformant language.
  - Do not imply that theoretical scope automatically means public release.
- `P2` / `BMJ Open Ophthalmology`:
  - Keep a `Data Availability Statement` explicit.
  - Supplementary policy is still `not clearly specified`; do not rely on supplement wording as an access workaround.
  - Keep `research-only`, `observational`, `release-backed`, and `model-conditioned` language intact.

## Patch destinations summary

- `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md`
- `papers/paper1/submission/P1_DISCLOSURES.md`
- `papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md`
- `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md`
- `papers/paper2/submission/P2_DISCLOSURES.md`

## Residual operational risk

- If availability wording is finalized before governance wording is confirmed, `P2` can drift into an over-open access posture.
- If release identifiers are cited inconsistently across drafts and disclosures, submission metadata can diverge.
- If institutional ethics language is paraphrased instead of copied accurately, `P2` can acquire avoidable compliance risk.
