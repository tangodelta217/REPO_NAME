# Figure and Table Art Direction

## Purpose

Shared production-direction document for `Paper 1` and `Paper 2`.

This file is:

- docs-only;
- editorial-only;
- science-preserving;
- intended to reduce visual ambiguity before human export.

It does not:

- create image binaries;
- authorize new claims;
- invent data;
- renumber figures or tables;
- permit supplementary material as overflow.

## Shared visual posture

- Keep `Paper 1` visually framed as `foundational / theoretical / scientific specification`.
- Keep `Paper 2` visually framed as `empirical / research-only / observational / model-conditioned`.
- Prefer manuscript-legibility over visual drama.
- Keep the main-text boundary visible inside each asset rather than offloading it to caption-only language.
- Use neutral scientific graphics, not commercial or clinic-marketing rhetoric.

## Non-negotiable rules

| rule | operational instruction | applies to |
|---|---|---|
| no clinical-promo visuals | No clinician hero images, device glamour shots, patient-pathway marketing icons, traffic-light triage graphics, or polished app-dashboard rhetoric. | `P1`, `P2` |
| no unsupported causal arrows | Use arrows only for declared model relations, observation flow, provenance gating, or replay sequencing. Do not draw treatment-to-outcome arrows that look causal unless the label itself says `model-conditioned`, `observation`, or `effective exposure`. | `P1`, `P2` |
| no best-treatment visual rhetoric | Do not use podiums, medals, trophy colors, winner columns, or large ordinal callouts that imply a settled therapeutic ladder. | `P2` |
| no pass/fail compression | Keep `evaluable`, `blocked`, `empty`, `not-run`, and `insufficient-evidence` as distinct categories. Do not collapse them into `success/failure` or `available/unavailable`. | `P2` |
| no validation creep | Do not use ROC-style motifs, calibration-plot rhetoric, validation badges, or benchmark-comparison framing for `P1` conceptual pieces. | `P1` |
| no normative inflation | Do not visually present percentiles, operating manifolds, or frozen population references as mandatory clinical norms or universal cutoffs. | `P1` |
| main text carries the boundary | Any essential non-use, caveat, exclusion, or claims-boundary element needed to keep the manuscript honest must be visible in the asset itself or in a nearby table cell. | `P1`, `P2` |

## Visual encoding of truth status

Use a visible status marker when a figure or table includes mixed truth levels.
The encoding should survive grayscale printing and must not depend on color alone.

| truth status | recommended visual treatment | wording tag to show | visual treatment to avoid |
|---|---|---|---|
| `established evidence` | solid border or solid label chip | `Established evidence` | green checkmarks or approval-style badges |
| `working hypothesis` | dashed border or dashed-side rule | `Working hypothesis` | colors or icons that imply partial proof has already become validation |
| `design decision` | solid border with a small corner tag or side label | `Design decision` | presenting the choice as physiological truth |
| `speculation` or `out of scope` | dotted or muted border plus explicit text tag | `Speculation` or `Not claimed here` | hiding the distinction in footnotes only |

## Caveat and non-use treatment

- Use one consistent caveat treatment per paper, such as a narrow side band, footer strip, or corner box.
- Keep caveat wording short and blunt.
- Acceptable labels include:
  - `Research-only`
  - `Model-conditioned`
  - `Not a clinical norm`
  - `Blocked state visible`
  - `Not causal`
  - `Not therapeutic superiority`
- Caveat treatment should be visible but not dominant. It should read as part of the figure, not as warning-tape decoration.
- Do not hide essential caveats in tiny footnotes or caption-only clauses when the visual itself is high-risk.

## Arrow logic

### Allowed arrow semantics

- state update;
- observation mapping;
- effective control input;
- provenance to replay-eligibility gating;
- training-cut to replay-cut sequencing;
- reference manifold to operating-point context.

### Prohibited arrow semantics unless explicitly negated

- treatment causes improvement;
- ranking identifies best treatment;
- operating point implies clinical norm;
- blocked means failure;
- replay equals treatment effect.

### Label rule

If an arrow could be overread, label it directly with one of:

- `observation`
- `effective exposure`
- `model-conditioned replay`
- `replay eligibility gate`
- `reference only`

## Governance-state presentation

- Always display governance states as discrete semantic categories.
- Use a categorical legend, not a numeric gradient.
- Use pattern plus color where possible:
  - `evaluable`: solid neutral fill
  - `blocked`: hatched fill
  - `empty`: open or lightly outlined fill
  - `not-run`: crosshatch or dotted fill
  - `insufficient-evidence`: muted fill with diagonal marker
- Do not let `blocked` inherit a red-danger meaning and do not let `evaluable` inherit a green-approved meaning.
- If space is tight, preserve the full legend and reduce decorative elements first.

## P1-specific direction

- Figures should look like theory or scientific framing, not validation workflow.
- Prefer boxes, brackets, state blocks, section anchors, and reading rules over measured-performance motifs.
- If percentiles or operating-point references appear, label them as `reference framing`, `context-setting`, or `operating point`.
- Avoid words such as `normal`, `abnormal`, `safe`, `target`, or `pass`.
- Do not use comparative modality bars that imply a treatment ladder.

## P2-specific direction

- Figures should look like release-backed reporting artifacts, not therapeutic scoreboards.
- Provenance and blocked-state visibility should take visual priority over polish.
- Ranking visuals must show caveat channels with similar visual weight to the ranking output itself.
- If a visual includes strata, do not sort them into a single winner-take-all hierarchy across the full page.
- If a visual includes blocked windows, keep them visible in the same figure rather than in a hidden appendix.

## Preventing percentile and operating-point overreach

- Label reference curves as `reference`, `operating point`, or `context-setting only`.
- If shaded bands are used, avoid green healthy-zone styling.
- Do not place a child icon or a target icon inside percentile bands.
- If `Table 2` in `P1` includes reading rules, the figure or table should also include a `must not be read as` column or callout.

## Preventing P2 Figure 5 from becoming a league table

- Do not title the visual with `best`, `winner`, `top treatment`, `superior`, or `optimal`.
- Do not use medal colors or rank numbers as the dominant mark.
- Keep strata separated by `analysis track` and `device context`.
- Keep blocked or unsupported strata visible in the same panel family.
- Place caveat labels adjacent to the ranking output, not only in a distant footnote.
- If ordering is shown within a stratum, keep the ordering local to that stratum and pair it with a visible `model-conditioned` and `replay-eligible only` tag.

## Tables

- Tables should look manuscript-facing, not like internal engineering dumps.
- Use explicit column titles that distinguish:
  - what the item is;
  - how it should be read;
  - what it must not be read as.
- Avoid checkmarks, red Xs, or compliance-checklist styling for claims-boundary tables.
- Use grouped row headers when truth hierarchy or limitation types matter.
- Keep `Table 3` and `Table 4` in `P1` visually strong enough to remain main-text anchors.
- Keep `Table 4` in `P2` visibly tied to exclusions and non-claims rather than to post hoc footnotes.

## Typography and labeling

- Match manuscript language per paper and do not mix languages within a single asset.
- Define abbreviations at first use in the figure or table if they are central to interpretation.
- Use the canonical terminology from `papers/common/CROSS_PAPER_TERMINOLOGY.md`.
- Keep equation notation exact where it appears, especially `x_t = [L_t, C_t, N_t]^T`, `mu_t`, `beta_C`, `beta_N`, `Regime A` through `Regime D`.

## Export and staging posture

- Vector-first export is preferred for figures when human tooling allows it.
- Final extension remains a human choice unless journal packaging later fixes it.
- Every staged asset should remain traceable to:
  - manuscript section served;
  - caption intent;
  - source artifact list;
  - filename stem from `papers/common/ASSET_EXPORT_HANDOFF.md`.
- No asset should be marked ready to submit until the human export step resolves the final format and staging path.

## Production QA checklist

- Does the asset preserve the current numbering?
- Is the visual posture consistent with the paper scope?
- Are non-claims and caveats visible in the asset rather than caption-only?
- Are any arrows overreadable as causal?
- Are governance states still discrete and visible?
- Does `P1` still look foundational rather than validating?
- Does `P2` still avoid therapeutic league-table rhetoric?
- Could a reviewer misread the piece as clinical readiness, threshold approval, or best-treatment evidence within 5 seconds?

If the answer to the last question is `yes`, the design is not ready for export.
