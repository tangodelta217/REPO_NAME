# P1 Final Submission Package Audit v1

## Purpose

Freeze the final package classification for `P1` point 5.

This audit is editorial only.
It does not change equations, proofs, bibliography content, or the scientific claim boundary.

## Evidence Established

- The active manuscript surface is `papers/paper1/p1_v2/P1_v2_main.tex` with compiled output `papers/paper1/p1_v2/P1_v2_main.pdf`.
- The active `P1_v2` manuscript embeds Appendix A, Appendix B, and Appendix C directly in the main manuscript source.
- The active `P1_v2` source currently contains no `\includegraphics` and no standalone figure files.
- The active `P1_v2` source currently contains manuscript tables directly in LaTeX rather than as separate upload assets.
- A separate arXiv-facing source bundle exists under `release/p1_v2_arxiv/`.
- A separate ancillary companion pack exists under `release/p1_ancillary_pack/`.

## Working Hypothesis

- `P1` needs one target-neutral editorial submission bundle, one arXiv-facing source bundle, and one bounded ancillary companion pack.
- Historical planning notes, production specs, and draft source-maps should not remain inside the final frozen submission package if they are not part of the actual uploadable surface.

## Design Decision

- `main submission` means the frozen manuscript asset plus the minimal editorial inputs needed to transfer the paper into a submission portal.
- `ancillary` means the governed companion pack and its manifest, not a dump of internal repo planning notes.
- `exclude_from_submission_package` means surfaces that may still exist in the repo but should not ride inside the final frozen submission package.
- `keep_repo_only` means useful local governance or planning material that remains valuable in-repo but is not submission material.

## Speculation

- A later human-driven prompt may still adapt filenames or portal-specific packaging for a concrete venue, but that should not change the frozen repo-side package classification below.

## Surface Classification

| surface | current local path | classification | rationale |
|---|---|---|---|
| main compiled manuscript PDF | `papers/paper1/p1_v2/P1_v2_main.pdf` | `include_in_main_submission` | This is the frozen manuscript asset for editorial submission packaging. |
| main manuscript TeX source | `papers/paper1/p1_v2/P1_v2_main.tex` | `exclude_from_submission_package` | The target-neutral submission bundle does not need full source because the arXiv-facing source package freezes that separately. |
| manuscript sections | `papers/paper1/p1_v2/sections/*` | `exclude_from_submission_package` | Same rationale as above; source belongs to the arXiv package, not the target-neutral editorial bundle. |
| live appendix material | `papers/paper1/p1_v2/sections/10_appendix_proofs.tex`, `11_appendix_artifacts.tex`, `12_appendix_crosswalk.tex` | `include_in_main_submission` | Appendix material is already embedded in the frozen manuscript PDF. |
| proof appendix extended surfaces | `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex`, `docs/research/P1_PROOF_APPENDIX_v1.md` | `include_as_ancillary` | These remain useful audit companions but are not needed as separate main-submission assets. |
| title page input | `papers/paper1/manuscript/P1_TITLE_PAGE.md` | `include_in_main_submission` | Portal-facing metadata surface. |
| abstract input | `papers/paper1/manuscript/P1_ABSTRACT.md` | `include_in_main_submission` | Portal-facing metadata surface. |
| cover letter input | `papers/paper1/manuscript/P1_COVER_LETTER.md` | `include_in_main_submission` | Editorial submission surface, still human-gated. |
| disclosures | `papers/paper1/submission/P1_DISCLOSURES.md` | `include_in_main_submission` | Needed for honest transfer of funding/COI/AI/ethics wording. |
| data/code availability draft | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md` | `include_in_main_submission` | Needed for final human choice of availability route. |
| upload map | `papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md` | `include_in_main_submission` | Operable editorial map for the frozen package. |
| final naming plan | `papers/paper1/submission/P1_FINAL_FILE_NAMING_PLAN.md` | `include_in_main_submission` | Names the frozen upload surfaces without inventing missing external facts. |
| upload-order checklist | `papers/paper1/submission/P1_UPLOAD_ORDER_CHECKLIST.md` | `include_in_main_submission` | Portal-side operational bridge. |
| package audit | `papers/paper1/submission/P1_FINAL_SUBMISSION_PACKAGE_AUDIT_v1.md` | `include_in_main_submission` | Governs what belongs in the frozen package. |
| assembly decision | `papers/paper1/submission/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md` | `include_in_main_submission` | Governs how the package is assembled. |
| submission-status contract | `data/contracts/p1_manuscript_submission_status_v1.json` | `include_in_main_submission` | Machine-readable editorial state for the frozen package. |
| manuscript changelog | `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md` | `include_in_main_submission` | Audit trail for the editorial freeze. |
| arXiv manifest | `release/p1_v2_arxiv/p1_v2_arxiv_manifest.json` | `include_in_main_submission` | Bridges the target-neutral bundle to the separately frozen source package. |
| ancillary manifest | `release/p1_ancillary_pack/p1_ancillary_manifest.json` | `include_in_main_submission` | Bridges the target-neutral bundle to the separately frozen ancillary pack. |
| figure assets directory | `papers/paper1/figures/*` | `keep_repo_only` | Figure/table planning docs remain useful locally, but the active `P1_v2` manuscript does not currently freeze separate figure uploads. |
| proof-status decision note | `papers/paper1/submission/P1_PROOF_STATUS_EDITORIAL_DECISION_v1.md` | `keep_repo_only` | Historical editorial governance, not required in the final package once the manuscript and changelog are frozen. |
| repo-facing language audit/decision | `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_AUDIT_v1.md`, `P1_REPO_FACING_LANGUAGE_DECISION_v1.md` | `keep_repo_only` | Historical point4 governance, not required as submission material. |
| source maps / reference notes | `papers/paper1/sources/*` | `keep_repo_only` | Useful for repo-side editorial provenance, not portal upload material. |
| companion statement | `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md` | `include_as_ancillary` | Companion-surface explanation belongs with ancillary materials rather than the target-neutral submission bundle. |
| artifact pack policy | `docs/research/P1_ARTIFACT_PACK_v1.md` | `include_as_ancillary` | Defines the ancillary selection itself. |
| claim-artifact-test crosswalk | `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md` | `include_as_ancillary` | Full specificity belongs in the companion pack, not the main submission bundle. |
| arXiv source bundle contents | `release/p1_v2_arxiv/source_bundle/*` | `exclude_from_submission_package` | These belong to the arXiv-facing source package, not to the target-neutral submission bundle. |
| ancillary pack contents | `release/p1_ancillary_pack/contents/*` | `include_as_ancillary` | Frozen companion material. |
| archive/public release contracts | `data/contracts/archive_readiness_status_v1.json`, `data/contracts/public_release_candidate_status_v1.json` | `include_as_ancillary` | Honest availability/release boundary support, but not main submission files. |
| archive/public release notes | `docs/implementation/ARCHIVE_AND_DOI_READINESS_v1.md`, `docs/implementation/PUBLIC_RELEASE_CANDIDATE_PACKET_v1.md` | `include_as_ancillary` | Companion boundary documentation only. |
| disclosure/upload helper notes | `papers/paper1/submission/P1_STATUS_LINE_OPTIONS_v1.md`, `P1_HUMAN_INPUTS_FORM.md`, `P1_RESPONSE_TO_REVIEWERS_SEED.md` | `exclude_from_submission_package` | These are support surfaces or future-response scaffolds, not final package contents. |
| build logs, aux files, pdf copies inside source bundles | `*.aux`, `*.log`, `*.out`, `*.pdf` under source build roots | `exclude_from_submission_package` | Build artifacts are forbidden in the source bundle and are not submission material. |
| backups and temporary files | `*~`, `.DS_Store`, `__pycache__`, `.synctex.gz` | `exclude_from_submission_package` | Junk and transient artifacts must stay out. |

## Result

Point 5 packaging should freeze three distinct surfaces:

- one target-neutral editorial submission bundle;
- one separately frozen arXiv source bundle;
- one separately frozen ancillary companion pack.
