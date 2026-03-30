# P1 Reference Gap Audit

## Scope

Live audit of the `P1_v2` bibliography after hardening the manuscript source.

This audit now answers a narrower question than the older drafting spine:

- which external sources are actually cited in the live manuscript;
- whether each cited source is bibliographically complete and verified;
- which older spine candidates were intentionally kept out because the current manuscript does not cite them.

## Live cited references

| citation_key | live manuscript status | verification status | missing fields or decisions | notes |
|---|---|---|---|---|
| `Wolffsohn2019IMITrials` | `cited_in_text_and_listed` | `resolved_verified` | `none` | DOI, journal, year, volume, issue, and page range verified via Crossref and PubMed |
| `Wildsoet2019IMIInterventions` | `cited_in_text_and_listed` | `resolved_verified` | `none` | DOI, journal, year, volume, issue, and page range verified via Crossref and PubMed |
| `Jones2025IMIInstrumentation` | `cited_in_text_and_listed` | `resolved_verified` | `none` | DOI, journal, year, volume, issue, and article number verified via Crossref and PubMed |
| `Penaranda2024Cycloplegia` | `cited_in_text_and_listed` | `resolved_verified` | `none` | DOI, journal, year, volume, issue, and article number verified via publisher and PubMed metadata |
| `Wu2009ResidualFlattening` | `cited_in_text_and_listed` | `resolved_verified` | `none` | DOI, journal, year, volume, issue, and page range verified via Crossref and PubMed |

## Explicitly excluded from the numbered bibliography

These sources remain outside the numbered reference list because the live manuscript does not cite them directly:

- `Liang 2025` prevalence framing
- `IMI Impact of Myopia`
- `IMI Defining and Classifying Myopia`
- `IMI Pathologic Myopia`
- `CLEERE 2025` axial-length curves
- `Tideman et al. 2018` percentile curves
- `TRIPOD`
- `TRIPOD+AI`
- `PROBAST+AI`

Their exclusion is intentional. They may remain useful in source-pack governance or later editorial work, but this hardening pass does not pad the bibliography with uncited carryover.

## Gap status

- `resolved_verified`: `5`
- `resolved_partial`: `0`
- `unresolved_human_check`: `0`

## Conclusion

The live `P1_v2` manuscript no longer has an open bibliographic completion gap for the sources it actually cites.
