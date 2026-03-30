# P1 Final Availability Audit v1

## Purpose

Compare every active Paper 1 surface that currently mentions software companion,
code availability, data availability, archive readiness, public release posture,
disclosures, or title-page submission wording.

The goal is editorial synchronization only.
This audit does not invent:

- DOI
- software license freeze
- canonical public repository URL freeze
- archive completion
- final public software release

## Editorial Rule

- `consistent_keep`: wording is already aligned with the final frozen point7 family
- `rewrite_needed`: wording is close but still drifts from the final family
- `human_input_pending`: the surface is structurally correct but still needs final human values
- `external_fact_blocked`: the surface touches facts that remain unresolved outside the repo

## Surface Audit

| surface | active role | current reading | classification | action |
|---|---|---|---|---|
| `papers/paper1/p1_v2/sections/09_software_companion.tex` | main-manuscript companion/availability prose | already honest about blocked archive/public-release facts, but did not yet state that the final URL/tag/access route is still a human submission decision | `rewrite_needed` | freeze one final manuscript block that names the governed companion, no-new-dataset boundary, and pending final access-route decision |
| `papers/paper1/p1_v2/sections/11_appendix_artifacts.tex` | short manuscript annex | already honest and bounded, but should echo the same point7 availability family more explicitly | `rewrite_needed` | align appendix wording with the same pre-submission holding route and explicit unresolved facts |
| `papers/paper1/manuscript/P1_TITLE_PAGE.md` | portal/title-page metadata source | declaration lines still frame availability wording as a point1-era draft rather than the point7 frozen family | `rewrite_needed` | point to the frozen pre-submission availability wording and the new human decision packet |
| `papers/paper1/submission/P1_DISCLOSURES.md` | journal-facing declarations source | contains a draft template, but not yet the final frozen pre-submission wording family | `rewrite_needed` | freeze the exact code/data availability holding statements and narrow the remaining human inputs |
| `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md` | route-selection source | route menu is useful, but the active frozen wording is not yet called out as the current pre-submission route | `rewrite_needed` | add one canonical holding statement and mark the A/B/C/D routes as later human choices only |
| `papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md` | portal operations map | already honest that availability still needs human confirmation | `rewrite_needed` | point directly to the frozen holding wording and the human decision packet |
| `papers/paper1/submission/P1_UPLOAD_ORDER_CHECKLIST.md` | portal execution checklist | already lists unresolved fields but does not yet name the human decision packet | `rewrite_needed` | align checklist with the new point7 handoff packet |
| `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md` | canonical wording source | already close, but still leans on raw status labels instead of the final point7 wording family | `rewrite_needed` | freeze the final manuscript block plus a separate pre-submission availability block |
| `docs/research/P1_AVAILABILITY_STATEMENT_VARIANTS.md` | editorial variant bank | variants are valid, but the current repo-frozen route was not yet called out as the active one | `rewrite_needed` | add one “current frozen pre-submission variant” and preserve the other variants as optional later routes |
| `docs/research/P1_ARTIFACT_PACK_v1.md` | companion-pack boundary source | already honest and aligned | `consistent_keep` | no wording change needed beyond cross-reference compatibility |
| `docs/implementation/ARCHIVE_AND_DOI_READINESS_v1.md` | archive-readiness truth surface | states the unresolved archive facts honestly | `consistent_keep` | keep as the governing external-facts blocker source |
| `docs/implementation/RESEARCH_SOFTWARE_METADATA_PACK_v1.md` | metadata truth surface | states unresolved DOI/license/URL facts honestly | `consistent_keep` | keep as metadata evidence surface |
| `data/contracts/archive_readiness_status_v1.json` | machine-readable archive truth | unresolved external facts remain blocked | `external_fact_blocked` | cite but do not override |
| `data/contracts/public_release_candidate_status_v1.json` | machine-readable public-release truth | public release remains blocked | `external_fact_blocked` | cite but do not override |
| `papers/paper1/submission/P1_DISCLOSURES.md` funding / COI / AI sections | declarations needing final values | structure exists but final values are human-owned | `human_input_pending` | keep placeholders explicit and route them to the decision packet |

## Final Audit Conclusion

- The correct point7 closure is not a public-release route selection.
- The correct point7 closure is one frozen pre-submission wording family that:
  - states the governed companion surface clearly;
  - states that the manuscript reports no new empirical dataset;
  - states that DOI/license/public-URL/archive/public-release facts remain unresolved;
  - states that the final public URL, release tag, and access route still require human confirmation at submission.
- Human-owned decisions remain explicit rather than hidden inside manuscript prose.
