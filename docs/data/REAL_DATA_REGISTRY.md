# Real Data Registry

## Purpose

Este documento hace `live scouting` de cohortes reales prioritarias para `Myopia Digital Twin`.
Su objetivo es priorizar ingestiones futuras sin descargar datos privados ni asumir acceso no verificado.

## Scope Of This Pass

Fecha de scouting en vivo: `2026-03-29`.

Fuentes usadas en esta pasada:

- papers primarios o cohort profiles;
- paginas oficiales de cohorte o colaboracion cuando existen;
- registros oficiales del estudio cuando ayudan a inferir la ruta de acceso.

No se usaron fuentes de baja calidad cuando hubo fuente primaria razonable.

## Truth Labels

### Evidence Established

- variables reportadas en el paper o cohort profile;
- longitudinalidad;
- presencia o ausencia visible de `AL`, `cycloplegic refraction`, `K/corneal data`, `treatment provenance`, `multimodal imaging`;
- rutas de acceso explicitamente publicadas por la cohorte o estudio.

### Design Decision

- el ranking ejecutivo del repo;
- la priorizacion por utilidad para `priors`, `treatment benchmarking`, `onset/premyopia`, `multimodal restriction` y `external validation`.

### Speculation

- que un dataset probablemente contenga una variable no descrita publicamente;
- que un acceso `unknown` se vaya a convertir en `on request`.

## Executive Takeaways

- No se verifico en esta pasada una cohorte pediatrica longitudinal paciente-nivel, plenamente abierta, con `AL + cycloplegic SER + K/corneal + treatment provenance`.
- `ACES` sigue siendo la mejor primera busqueda real para el repo por equilibrio entre `AL`, `cycloplegic SER`, `K/corneal`, seguimiento longitudinal y utilidad para `priors / onset / external validation`.
- `Generation R` emerge como el mejor target europeo de historia natural y colaboracion formalmente publicada.
- `Generation R` queda ahora preparado en el repo como `placeholder_ready`, pero solo en modo `validation-only collaboration extract`; no hay todavía mapping canónico congelado a `patient_longitudinal`.
- `DIMS 36-month`, `MASS Spain` y `BLINK` son los targets mas utiles para benchmarking terapéutico, pero con acceso menos claro o dependiente de colaboracion.
- `ROAM` es muy valioso para `multimodal restriction`, pero debil para el par canonico `AL + cycloplegic SER`.
- El target `GTES-derived open physiological growth dataset` sigue siendo util, pero es un resumen fisiologico derivado, no una cohorte clinica paciente-nivel.

## Registry Sync Manifest

<!-- REGISTRY_SYNC_MANIFEST_START -->
{
  "registry_dataset_ids": [
    "aces_anyang_childhood_eye_study",
    "generation_r_rotterdam_cohort",
    "dims_36m_open_raw_target",
    "mass_spain_collaboration_target",
    "scorm_singapore_myopia_cohort",
    "blink_bifocal_lenses_in_nearsighted_kids",
    "roam_oct_longitudinal",
    "real_study",
    "gtes_derived_open_physiological_growth"
  ],
  "real_world_priority_order": [
    "aces_anyang_childhood_eye_study",
    "generation_r_rotterdam_cohort",
    "dims_36m_open_raw_target",
    "mass_spain_collaboration_target",
    "scorm_singapore_myopia_cohort",
    "blink_bifocal_lenses_in_nearsighted_kids",
    "roam_oct_longitudinal",
    "real_study"
  ],
  "open_lane_priority_order": [
    "gtes_derived_open_physiological_growth"
  ],
  "executive_target": "aces_anyang_childhood_eye_study"
}
<!-- REGISTRY_SYNC_MANIFEST_END -->

## Comparative Table

| Dataset | Access | Pediatric longitudinal fit | AL | Cycloplegic SER | K / corneal | Treatment provenance | Multimodal imaging | Country / site | Main repo utility | Main missing fields / gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| ACES / Anyang Childhood Eye Study | on request / consortium-mediated | Strong annual school-cohort follow-up | yes | yes | yes | not systematically verified | retinal and OCT substudies reported | China / Anyang | best current natural-history anchor for priors, onset and external validation | treatment provenance weak; access path is request-driven, not open download |
| Generation R | collaboration / open collaboration policy | Strong population cohort with repeated ophthalmic assessments | yes | yes | yes | not verified | eye MRI and ocular imaging subprograms reported | Netherlands / Rotterdam | best European natural-history target; strong for onset and transportability | treatment provenance weak; not a myopia-control trial; current repo placeholder is validation-only, not full ingest |
| DIMS 36-month follow-up cohort | on request likely, raw public dump not verified | Strong treatment follow-up with treatment switch information | yes | yes | partial / not fully verified as repeated raw field | yes | no multimodal imaging verified in primary sources used here | Hong Kong | top treatment benchmarking target | public raw access not verified; corneal fields not yet confirmed for reusable raw adapter |
| MASS Spain / MiSight Assessment Study Spain | collaboration | Strong randomized treatment plus rebound follow-up | yes | yes | yes | yes | no multimodal imaging verified in primary sources used here | Spain / Madrid-Mostoles network | best Spanish collaboration target for treatment benchmarking | sample size smaller; access collaboration-first, not open |
| SCORM / Singapore Cohort Study of the Risk Factors for Myopia | unknown / collaboration plausible | Very strong natural-history pediatric longitudinal cohort | yes | yes | yes | no | no multimodal imaging verified in primary sources used here | Singapore | high-value natural-history and onset target | public access route not verified in this pass |
| BLINK / Bifocal Lenses In Nearsighted Kids | unknown | Strong randomized treatment cohort | yes | yes | not verified in primary source used here | yes | choroidal and ancillary imaging substudies exist | USA / multicenter | strong treatment stress-test and model falsification target | access route unclear; K/corneal not yet confirmed |
| ROAM / Role of Outdoor Activity in Myopia | unknown | Good longitudinal multimodal cohort | yes | not verified as canonical cycloplegic SER intake in this pass | not verified | no | yes | Australia / Brisbane | best candidate for multimodal restriction sidecars | weak fit to canonical `AL + cycloplegic SER` ingest |
| REAL Study | unknown | Emerging, not yet mature longitudinal target | yes | yes | yes | not verified | not verified | USA / multicenter pilot | strategic future U.S. transportability target | currently pilot/feasibility oriented, not a mature released cohort |
| GTES-derived open physiological growth dataset | open derived summary | Derived physiology summary, not child-level raw cohort | yes | partial | partial | no | no | China-derived summary | best low-friction open scaffold for priors and QA | not patient-level; not suitable for treatment benchmarking or external validation claims |

## Primary-Source Notes By Dataset

### ACES / Anyang Childhood Eye Study

Evidence established:

- The cohort profile describes grade 1 and grade 7 cohorts with repeated annual follow-up.
- Published ACES papers report cycloplegic autorefraction, axial length and keratometry or corneal-radius-related analyses.
- Retinal and OCT-linked substudies are public enough to justify `multimodal imaging = yes`.
- The China Cohort Consortium provides an official cohort page and institutional contact route, but not an open raw download.

Access interpretation for the repo:

- Treat as `on request`.
- Practical route: cohort-consortium request / investigator contact, not open file download.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC8927561/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4916489/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5061357/
- https://chinacohort.bjmu.edu.cn/project/27/

### Generation R

Evidence established:

- The ophthalmic protocol paper reports noncycloplegic and cycloplegic autorefraction, axial length, corneal radius and eye MRI in children.
- The official collaboration page states that the study has an open policy for collaboration and gives a named contact.

Access interpretation for the repo:

- Treat as `collaboration`.
- This is stronger than `unknown` because the cohort publishes a concrete collaboration route, but it is not an open dataset.
- The repo now treats it as `placeholder_ready` only for a collaboration-scoped validation contract, not for a frozen canonical adapter.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC11137448/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6002955/
- https://generationr.nl/researchers/collaboration/

### DIMS 36-month follow-up cohort

Evidence established:

- The 36-month follow-up paper reports axial length and cycloplegic spherical equivalent over time.
- Trial structure includes original DIMS wearers and control-to-DIMS switchers, so treatment provenance is strong.
- The 2-year trial paper reports corneal power at baseline, but this scouting pass did not verify a reusable raw corneal longitudinal field for the 36-month dataset.

Access interpretation for the repo:

- Treat as `on request likely`.
- Do not claim `open raw` until a raw release or repository is verified.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC9340033/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5492901/

### MASS Spain / MiSight Assessment Study Spain

Evidence established:

- The randomized trial and rebound follow-up both report axial length and cycloplegic autorefraction.
- The trial paper reports corneal power and central corneal thickness at study visits.
- Treatment provenance is rich because the groups and continuation/discontinuation pathways are explicit.

Access interpretation for the repo:

- Treat as `collaboration`.
- This is the highest-value Spanish treatment target currently visible from primary sources.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC9267297/
- https://pubmed.ncbi.nlm.nih.gov/33460537/

### SCORM / Singapore Cohort Study of the Risk Factors for Myopia

Evidence established:

- SCORM publications describe longitudinal follow-up with cycloplegic autorefraction and ocular biometry.
- Corneal curvature is explicitly reported in SCORM analyses.
- The official SERI material confirms SCORM as a major long-running myopia cohort, but this pass did not find a public data-access page with concrete request instructions.

Access interpretation for the repo:

- Treat as `unknown`.
- The cohort is scientifically high-value, but access should not be oversold without a formal request route.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC7012865/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4877414/
- https://www.snec.com.sg/research-innovation/Documents/SERI%20Research%20A5%20Brochure_online%20FA%20highresFINAL.pdf

### BLINK / Bifocal Lenses In Nearsighted Kids

Evidence established:

- The randomized clinical trial reports cycloplegic spherical equivalent and axial length in children.
- Treatment provenance is strong by design.
- Ancillary BLINK publications include choroidal and related imaging signals, which makes the cohort attractive for stress-testing multimodal sidecars.

Access interpretation for the repo:

- Treat as `unknown`.
- This pass did not verify a public raw-sharing route in a primary source.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC8213493/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8894066/

### ROAM / Role of Outdoor Activity in Myopia

Evidence established:

- ROAM is longitudinal and rich in retinal / OCT-related structure and environmental measurements.
- The primary sources used in this pass did not verify canonical cycloplegic SER ingest, so it remains a multimodal sidecar target rather than a first-line canonical-fit cohort.

Access interpretation for the repo:

- Treat as `unknown`.

Sources:

- https://pubmed.ncbi.nlm.nih.gov/39177994/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7442863/

### REAL Study

Evidence established:

- The current publication is a feasibility / pilot dataset with axial length, cycloplegic refraction and corneal power measurements.
- The program is strategically useful for future U.S. transportability, but not yet a mature released longitudinal cohort.

Access interpretation for the repo:

- Treat as `unknown`.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC12101886/

### GTES-derived open physiological growth dataset

Evidence established:

- The repo uses this label for an open derived physiology scaffold, not for participant-level GTES data.
- It is useful for priors and QA but must not be represented as real-world external validation.

Access interpretation for the repo:

- Treat as `open`, but only for the derived summary object already scoped by the repo.

Sources:

- https://pmc.ncbi.nlm.nih.gov/articles/PMC12357225/
- https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8E2F1C6D46EEA72482FB0698A54CF67F/S183242741200120Xa.pdf/guangzhou_twin_project_an_update.pdf

## Repo Ranking

### 1. ACES

Why first:

- strongest current mix of `AL + cycloplegic SER + K/corneal + annual longitudinality`;
- high value for `priors`, `onset/premyopia` and `external validation`;
- access looks realistic through a cohort-mediated request path.

### 2. Generation R

Why second:

- strongest European cohort found in this pass with explicit collaboration policy;
- useful for onset, natural-history transportability and multimodal sidecars;
- includes ocular biometry plus eye-imaging capacity.
- the repo can now validate a collaboration-scoped placeholder extract without claiming a finished ingest mapping.

### 3. DIMS 36-month follow-up cohort

Why third:

- very high treatment-benchmarking value;
- strong treatment provenance and longitudinal structure;
- practical next step after ACES if the project wants treatment falsification rather than natural-history anchoring.

### 4. MASS Spain

Why fourth overall, first in Spain:

- best visible Spanish collaboration target;
- excellent treatment provenance and rebound-related follow-up;
- direct geographic and collaboration relevance for the repo.

### 5. SCORM

Why fifth:

- scientifically rich natural-history cohort with good canonical variables;
- access path is less explicit than ACES or Generation R in this pass.

### 6. BLINK

Why sixth:

- strong treatment RCT with good stress-test value;
- access and corneal-field clarity are weaker than DIMS or MASS in public materials found here.

### 7. ROAM

Why seventh:

- ideal for multimodal restriction work;
- weaker fit to the canonical pair `AL + cycloplegic SER`.

### 8. REAL Study

Why eighth:

- strategically important, but still early and not yet a mature longitudinal ingestion target.

### Open / Low-Friction Side Lane

`GTES-derived open physiological growth dataset` remains the best low-friction open scaffold, but it is not a substitute for a real cohort.

## Missing-Field Summary

### Highest-priority gaps that still matter operationally

- `ACES`: treatment provenance is the main missing pillar.
- `Generation R`: treatment provenance is weak or absent for myopia-control benchmarking.
- `DIMS`: reusable longitudinal corneal raw fields are not yet verified from public primary materials.
- `MASS Spain`: multimodal imaging is not established from the sources used here.
- `SCORM`: access route is the main gap, not the ocular phenotype.
- `BLINK`: keratometry/corneal-field availability and data-sharing route remain unclear.
- `ROAM`: canonical cycloplegic SER is the main blocker.
- `REAL`: cohort maturity and release path are the main blockers.

## Executive Recommendation

If the project can actively pursue only one real dataset first, pursue `ACES`.

Reason:

- it is the best overall fit to the repo canon;
- it helps the repo where it is currently weakest in the real world: `priors`, `onset`, `external validation` and bridge-to-clinical longitudinal ingestion;
- the repo already has `ACES` placeholder adapter infrastructure, so the next bottleneck is access, not internal plumbing.

If the project can pursue a second track in parallel:

- choose `Generation R` for European natural-history / collaboration;
- choose `MASS Spain` or `DIMS` if treatment benchmarking becomes the immediate Paper 2 priority.

## Contact Plan For On-Request Or Collaboration Targets

### ACES

Suggested route:

- first contact the China Cohort Consortium route to confirm request workflow;
- then ask whether ACES exposes axial length, cycloplegic refraction, keratometry/corneal variables, device lineage and any retinal/OCT substudies at participant level.

Public contacts found in this pass:

- `chinacohort@163.com`
- https://chinacohort.bjmu.edu.cn/project/27/

### Generation R

Suggested route:

- send a collaboration request with a narrow scope: longitudinal pediatric ocular biometry for mechanistic modeling, no clinical efficacy claims, pseudonymized extracts only;
- ask explicitly about access to cycloplegic refraction, axial length, corneal radius and imaging sidecars.

Public contacts found in this pass:

- `v.jaddoe@erasmusmc.nl`
- `generationr@erasmusmc.nl`
- https://generationr.nl/researchers/collaboration/

### DIMS 36-month

Suggested route:

- contact the corresponding trial group to ask whether de-identified participant-level longitudinal exports can be shared on request;
- ask specifically whether repeated corneal variables exist in reusable form, because that is still the main unverified field for adapter design.

Public route found in this pass:

- published study pages at `The Hong Kong Polytechnic University / CEVR` investigator group
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9340033/

### MASS Spain

Suggested route:

- approach as a collaboration rather than a generic data request;
- pitch it as treatment benchmarking and rebound falsification under a non-causal, model-conditioned framework;
- ask for de-identified longitudinal AL, cycloplegic SER, corneal variables and treatment continuation/discontinuation history.

Public contact clue found in this pass:

- corresponding author listed in the paper: `alicia.ruiz@universidadeuropea.es`
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9267297/

## Draft Outreach Email

Use this as a starting point for `ACES`, `Generation R`, `DIMS` or `MASS`, adapting only the dataset-specific paragraph.

```text
Subject: Collaboration / data-access inquiry for pediatric longitudinal myopia dataset

Dear [PI / data access team],

I am writing from the Myopia Digital Twin research project, which develops a deterministic, mechanistic and audit-friendly model of pediatric axial myopia progression.

We are evaluating external longitudinal datasets that include axial length, cycloplegic refraction, and related ocular biometry, with the goal of:
- calibrating or stress-testing frozen population priors,
- evaluating constrained fitting under sparse visit schedules,
- benchmarking abstention-aware, model-conditioned outputs,
- and exploring multimodal restriction sidecars without making causal or clinical-efficacy claims.

We are not seeking identifiable data, and we are not requesting unrestricted redistribution rights. A de-identified, researcher-governed extract would be sufficient.

For planning purposes, could you please clarify:
1. whether participant-level longitudinal access is possible;
2. whether the dataset includes repeated axial length, cycloplegic refraction, and keratometry/corneal measures;
3. whether treatment provenance, device lineage, or imaging sidecars are available;
4. what governance, ethics, data-use agreement, or cost requirements apply.

If helpful, we can share a one-page variable map describing the exact fields needed for a minimal adapter.

Best regards,
[Name]
[Institution]
[Project / lab]
[Contact information]
```

## Brief Changelog

- Replaced the earlier coarse snapshot with a live-scouting comparative table.
- Added `Generation R`, `SCORM` and `BLINK` as high-value targets not previously surfaced clearly.
- Tightened the access language: `DIMS` is no longer described as potentially open-raw without verification.
- Added missing-field analysis, executive ranking and contact-plan language.
- Added a machine-readable sync manifest so docs and `registry.yaml` cannot drift silently.
