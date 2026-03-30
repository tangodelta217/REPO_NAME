# Submission Master Checklist

## Uso

Checklist binaria reusable para Paper 1 y Paper 2.

| item_id | item | status | notes |
|---|---|---|---|
| SMC-01 | title page complete | `PASS/FAIL/TBD` | `TBD` |
| SMC-02 | abstract complete and journal-conformant | `PASS/FAIL/TBD` | `TBD` |
| SMC-03 | keywords present | `PASS/FAIL/TBD` | `TBD` |
| SMC-04 | cover letter prepared | `PASS/FAIL/TBD` | `TBD` |
| SMC-05 | figure pack complete | `PASS/FAIL/TBD` | `TBD` |
| SMC-06 | table pack complete | `PASS/FAIL/TBD` | `TBD` |
| SMC-07 | supplementary files complete | `PASS/FAIL/TBD` | `TBD` |
| SMC-08 | authorship, COI, funding, acknowledgements complete | `PASS/FAIL/TBD` | `TBD` |
| SMC-09 | data and code availability statement complete | `PASS/FAIL/TBD` | `TBD` |
| SMC-10 | AI disclosure complete if required | `PASS/FAIL/TBD` | `TBD` |
| SMC-11 | journal formatting requirements checked | `PASS/FAIL/TBD` | `TBD` |
| SMC-12 | references cleaned under `REFERENCE_POLICY.md` | `PASS/FAIL/TBD` | `TBD` |
| SMC-13 | final manuscript boundary check passed | `PASS/FAIL/TBD` | `TBD` |

## P1 status snapshot

- Paper: `Paper 1`
- Target journal for this pass: `Vision Research`
- Scope of this pass: `internal submission-ready editorial packaging`

| item_id | item | status | notes |
|---|---|---|---|
| SMC-01 | title page complete | `TBD` | `Journal, article type, running head, and counts are aligned; author list, corresponding author details, and affiliations remain pending human confirmation.` |
| SMC-02 | abstract complete and journal-conformant | `PASS` | `P1 abstract is now unstructured and capped at 182 words for Vision Research.` |
| SMC-03 | keywords present | `PASS` | `Seven manuscript-safe keywords are present in P1 title page.` |
| SMC-04 | cover letter prepared | `PASS` | `Vision Research-specific cover letter drafted; final signer identity remains pending human confirmation.` |
| SMC-05 | figure pack complete | `TBD` | `The P1 main-text figure set is locked conceptually and production specs/export checklist exist, but final exported figure files are still missing.` |
| SMC-06 | table pack complete | `TBD` | `The P1 main-text table set is locked conceptually and production specs/export checklist exist, but final exported table files are still missing.` |
| SMC-07 | supplementary files complete | `TBD` | `A technical supplement exists locally and is cited from the main text, but whether it is uploaded externally remains a human journal-package decision.` |
| SMC-08 | authorship, COI, funding, acknowledgements complete | `TBD` | `All four items still require explicit human confirmation.` |
| SMC-09 | data and code availability statement complete | `TBD` | `Journal-conformant draft statements and repo-local stubs exist, but repository URL, release tag, and access posture remain pending human confirmation.` |
| SMC-10 | AI disclosure complete if required | `TBD` | `Elsevier-conformant draft disclosure and repo-local stubs are present, but final yes/no usage confirmation is still pending human confirmation.` |
| SMC-11 | journal formatting requirements checked | `PASS` | `Primary-journal abstract, AI, and data-policy constraints have been transferred into the P1 package.` |
| SMC-12 | references cleaned under `REFERENCE_POLICY.md` | `TBD` | `Drafting-spine references are present, but final journal-style reference pass is still pending.` |
| SMC-13 | final manuscript boundary check passed | `PASS` | `No validation, causal, readiness, or absolute-efficacy claims were added during this pass.` |

## P2 status snapshot

- Paper: `Paper 2`
- Target journal for this pass: `BMJ Open Ophthalmology`
- Scope of this pass: `internal submission-ready editorial packaging`

| item_id | item | status | notes |
|---|---|---|---|
| SMC-01 | title page complete | `TBD` | `Journal target, working article type, keywords, and count framework are aligned; authorship, affiliations, corresponding author details, and final declarations remain pending human confirmation.` |
| SMC-02 | abstract complete and journal-conformant | `PASS` | `P2 abstract has been converted to a structured BMJ-style abstract and is capped at 244 words.` |
| SMC-03 | keywords present | `PASS` | `Six manuscript-safe keywords are present in P2 title page.` |
| SMC-04 | cover letter prepared | `PASS` | `BMJ Open Ophthalmology-specific cover letter drafted; final signer identity remains pending human confirmation.` |
| SMC-05 | figure pack complete | `TBD` | `The current 5-item main-text lock is documented as Figures 2-5 plus Table 4, but the final exported figure files are still missing.` |
| SMC-06 | table pack complete | `TBD` | `The current 5-item main-text lock leaves only Table 4 in main text, but the final exported table asset is still missing.` |
| SMC-07 | supplementary files complete | `TBD` | `Supplementary policy is not clearly specified in the imported memo; any supplement package remains pending human decision.` |
| SMC-08 | authorship, COI, funding, acknowledgements complete | `TBD` | `All four items still require explicit human confirmation.` |
| SMC-09 | data and code availability statement complete | `TBD` | `BMJ-facing draft statements and repo-local stubs exist, but repository links, release identifiers, access pathway, and governance wording remain pending human confirmation.` |
| SMC-10 | AI disclosure complete if required | `TBD` | `A journal-consistent AI disclosure draft and repo-local stubs are present, but final yes/no usage confirmation and placement remain pending human confirmation.` |
| SMC-11 | journal formatting requirements checked | `PASS` | `Primary-journal abstract, word-count, figure/table-cap, data-availability, AI-policy constraints, and a repo-local research checklist have been transferred into the P2 package.` |
| SMC-12 | references cleaned under `REFERENCE_POLICY.md` | `TBD` | `Final journal-style reference pass is still pending.` |
| SMC-13 | final manuscript boundary check passed | `PASS` | `No causal, therapeutic-superiority, readiness, or unsupported-generalization claims were added during this pass.` |

## Final manuscript boundary check

Para marcar `SMC-13 = PASS`, el manuscrito no debe:

- convertirse en clinical trial report;
- introducir causalidad no soportada;
- introducir readiness clínica;
- inventar validación o performance externa;
- promocionar `beta_C` como eficacia clínica absoluta;
- presentar contrafactuales como no model-conditioned.

## Additional Repo-Local Package Artifacts

- `papers/paper1/manuscript/P1_HIGHLIGHTS.md`: highlights file prepared for workflows that request it.
- `papers/paper2/submission/P2_RESEARCH_CHECKLIST.md`: repo-local staging checklist for STROBE/RECORD plus partial TRIPOD/TRIPOD+AI coverage.
- `papers/common/DATA_AVAILABILITY_STATEMENT_STUBS.md`: non-inventive stubs with human-input markers for `P1` and `P2`.
- `papers/common/PATIENT_PUBLIC_INVOLVEMENT_STATEMENT_STUBS.md`: PPI stubs with explicit human confirmation markers.
- `papers/common/AI_USE_DISCLOSURE.md`: common disclosure policy plus current repo-local stub language.
- `papers/common/FINAL_GAP_REPORT.md`: current technical-editorial gap audit and blocker summary.
