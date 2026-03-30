# P1 Reference Gap Audit

## Scope

Conservative local-only audit of the `Paper 1` reference spine.

This audit:

- uses only metadata already present inside the repo;
- does not invent authors, titles, years, journals, DOIs, URLs, volumes, or pages;
- does not change claims or citation scope by itself.

## Reference status table

| ref_id | reference as currently carried for P1 | local status | local evidence source(s) | missing fields or decisions | notes |
|---|---|---|---|---|---|
| `P1-REF-01` | `Wolffsohn JS, Flitcroft DI, Gifford KL, et al. IMI Clinical Myopia Control Trials and Instrumentation Report. IOVS 2019;60:M132-M160.` | `complete locally` | `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_CLOSURE_AUDIT_v1.md`; `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` | `none required for a conservative journal-style pass` | PMID and URL also exist locally if later needed. |
| `P1-REF-02` | `Norton TT, Siegwart JT Jr. IMI Experimental Models of Emmetropization and Myopia.` | `partially complete locally` | `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_SOURCE_SPINE_v1.md` | `year`; `journal`; `volume`; `pages or article id`; `DOI or URL if required by final journal workflow` | Only author names and title are presently local in the reviewed P1 stack. |
| `P1-REF-03` | `Wildsoet CF, Chia A, Cho P, et al. IMI Interventions for Controlling Myopia Onset and Progression Report.` | `partially complete locally` | `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_SOURCE_SPINE_v1.md` | `year`; `journal`; `volume`; `pages or article id`; `DOI or URL if required by final journal workflow` | Local repo support is title-level and partial-author only. |
| `P1-REF-04` | `Jonas JB, Ang M, Cho P, et al. IMI Pathologic Myopia.` | `partially complete locally` | `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_SOURCE_SPINE_v1.md` | `year`; `journal`; `volume`; `pages or article id`; `DOI or URL if required by final journal workflow` | Local repo support is title-level and partial-author only. |
| `P1-REF-05` | `Collins GS, Reitsma JB, Altman DG, Moons KGM. Transparent Reporting of a multivariable prediction model for Individual Prognosis or Diagnosis (TRIPOD).` | `partially complete locally` | `papers/paper1/manuscript/P1_MASTER.md` | `year`; `journal`; `volume`; `pages or article id`; `DOI or URL if required by final journal workflow` | No richer local metadata was found in the reviewed local artifacts. |
| `P1-REF-06` | `Collins GS, Dhiman P, Andaur Navarro CL, et al. TRIPOD+AI statement. BMJ 2024;385:e078378.` | `complete locally` | `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_CLOSURE_AUDIT_v1.md`; `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `none required for a conservative journal-style pass` | PMID and URL also exist locally if later needed. |
| `P1-REF-07` | `Moons KGM, Wolff RF, Riley RD, et al. PROBAST and related methodological work, with PROBAST+AI used only as a limited framing source where applicable.` | `missing key metadata` | `papers/paper1/manuscript/P1_MASTER.md`; `docs/paper1/PAPER1_CLOSURE_AUDIT_v1.md`; `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `human decision on whether this remains a composite drafting note or is split into one or more formal references`; `exact title target(s)`; `year`; `journal`; `volume`; `pages or article id` for any non-PROBAST+AI item | Local repo has metadata for `PROBAST+AI`, but the current P1 entry is still a composite spine note rather than a clean single citation. |

## Non-bibliography review notes

- `papers/paper1/manuscript/P1_ABSTRACT.md` contains no explicit bibliography entries.
- The requested path `papers/paper1/submission/P1_COVER_LETTER.md` is not present locally.
- The active cover-letter artifact reviewed for this pass is `papers/paper1/manuscript/P1_COVER_LETTER.md`, and it contains no explicit bibliography entries.

## Local-only conclusion

- `P1-REF-01` and `P1-REF-06` can be carried in a cleaner local form without invention.
- `P1-REF-02` through `P1-REF-05` still need a human bibliographic completion pass.
- `P1-REF-07` still needs a human decision before final journal styling because it is not yet a clean one-reference item.
