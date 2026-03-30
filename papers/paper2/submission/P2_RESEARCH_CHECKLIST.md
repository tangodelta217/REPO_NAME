# P2 Research Checklist

## Scope

Repo-local staging checklist for `Paper 2` as `Original Research`.
This checklist is submission-facing and packaging-facing.
It does not change the scientific boundary of the manuscript.

## Framework use

- `STROBE`: primary reporting frame
- `RECORD`: primary reporting frame for frozen data-source lineage and reuse context
- `TRIPOD / TRIPOD+AI`: partial lenses only for outcome definition, applicability, and limitations

## Status legend

- `READY`
- `NEEDS_HUMAN_INPUT`
- `MISSING_ASSET`

## Checklist

| area | item | status | source of truth | note |
|---|---|---|---|---|
| design | study design and reporting frame are explicit | `READY` | `papers/paper2/manuscript/P2_MASTER.md` | IMRAD, research-only, observational, model-conditioned |
| data source | frozen release and cohort definition are explicit | `READY` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | freeze remains the empirical scope |
| provenance | episode construction and provenance ontology are explicit | `READY` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | switching, washout, contamination, device, cycloplegia remain visible |
| replay | replay-window construction is explicit | `READY` | `papers/paper2/manuscript/P2_MASTER.md` | horizons and eligibility logic are in main text |
| operational states | evaluable / gray zone / blocked / not-run / insufficient evidence are explicit | `READY` | `papers/paper2/manuscript/P2_MASTER.md` | blocked states remain results |
| endpoints | AL primary and SE secondary are explicit | `READY` | `papers/paper2/manuscript/P2_MASTER.md` | no drift into SE-primary reading |
| ranking | ranking is restricted to replay-eligible windows | `READY` | `papers/paper2/manuscript/P2_MASTER.md` | no therapeutic-superiority language |
| sensitivity | sensitivity analyses are explicit | `READY` | `papers/paper2/manuscript/P2_MASTER.md` | device, washout, cycloplegia, provenance remain stratified |
| figures/tables | current main-text lock is documented | `READY` | `papers/paper2/submission/P2_PORTAL_UPLOAD_MAP.md` | `Figure 2-5` plus `Table 4` |
| figures/tables | exported main-text assets exist | `MISSING_ASSET` | `papers/paper2/figures/P2_EXPORT_CHECKLIST.md` | all rows still show `exported = no` |
| metadata | authorship, affiliations, corresponding author, funding, COI, CRediT are closed | `NEEDS_HUMAN_INPUT` | `papers/paper2/manuscript/P2_TITLE_PAGE.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | remains blocked by human declarations |
| ethics | ethics / IRB / governance wording is closed | `NEEDS_HUMAN_INPUT` | `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md` | no institutional wording may be inferred |
| data sharing | final data and code availability route is closed | `NEEDS_HUMAN_INPUT` | `papers/paper2/submission/P2_DISCLOSURES.md`; `papers/common/DATA_AVAILABILITY_STATEMENT_STUBS.md` | release route and identifiers remain open |
| PPI | patient and public involvement statement is closed | `NEEDS_HUMAN_INPUT` | `papers/common/PATIENT_PUBLIC_INVOLVEMENT_STATEMENT_STUBS.md` | explicit yes/no statement still required |
| AI | AI disclosure route is closed | `NEEDS_HUMAN_INPUT` | `papers/common/AI_USE_DISCLOSURE.md`; `papers/paper2/submission/P2_DISCLOSURES.md` | use/no-use and placement remain human decisions |

## Packaging rule

`Paper 2` is not technically upload-ready while any row remains `MISSING_ASSET` or while declaration rows remain `NEEDS_HUMAN_INPUT`.
