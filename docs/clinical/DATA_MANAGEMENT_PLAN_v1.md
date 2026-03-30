# Data Management Plan v1

## Scope

This data management plan (DMP) governs pilot data capture, deidentification, auditability, QC, storage, export, and release preparation for repo-compatible research use.

## Truth Labels

### Evidence Established

- research data integrity depends on clear protocol documents, defined roles, controlled records, and operationally feasible processes;
- deidentification steps should be documented for traceability and accountability;
- pediatric research datasets require extra care around privacy, assent/permission documentation, and role-based access.

### Working Hypothesis

- a deidentified, schema-aligned, provenance-rich dataset is sufficient for pre-pilot v1 analysis without exposing PHI.

### Design Decision

- repo-facing exports will contain only deidentified study identifiers and auditable metadata required by the clinical input bridge;
- `environment_context` is captured as passive metadata only;
- raw source systems remain local to the site or sponsor environment and are out of scope for repo distribution.

### Speculation

- any claim that deidentification can guarantee zero reidentification risk in all contexts;
- any attempt to operationalize environmental variables as model inputs in v1.

## Data Classes

### Core Clinical Visit Data

- deidentified subject, site, and visit IDs;
- visit date or approved date handling policy;
- patient age in years;
- eye-level AL, SE, and keratometry if available;
- cycloplegia status and refractive canonicality;
- treatment context and orthokeratology status;
- device session context and device metadata;
- quality flags and deviation indicators;
- passive `environment_context`.

### Safety Data

- AE log entries aligned with `data/schemas/pilot_adverse_event.schema.json`;
- deidentified narratives only;
- referral and action tracking without PHI.

### Operational QC Data

- device QC log;
- examiner training records;
- protocol deviation log;
- manifest of exports and transfers.

## Data Sources

- site EHR or source clinical record, if used;
- paper or electronic pilot CRF;
- instrument output or validated transcription of instrument results;
- AE and deviation logs;
- device QC records;
- training and delegation records.

## Data Flow

1. Source data are collected or abstracted at the site.
2. Local study IDs are assigned.
3. A linkage file, if needed, is stored locally under restricted access.
4. Research CRF or electronic capture form records only deidentified study-facing data fields.
5. QC review checks completeness, canonicality, and provenance.
6. A site export is produced in a repo-compatible, deidentified form.
7. Export manifest, checksum if used locally, and version tag are recorded.

## PHI And Deidentification Policy

Repo-facing datasets must not contain:

- names;
- full date of birth unless locally approved and then transformed before export;
- addresses;
- phone numbers;
- emails;
- medical record numbers;
- direct images of faces;
- free text that reveals identity.

Required deidentification controls:

- use `study_subject_id`, `site_id`, `visit_id`, and `event_id`;
- keep any identity linkage file local and access-restricted;
- review free-text narratives before export;
- document any variable transformation used to reduce identifiability.

## Data Dictionary And Schema Alignment

The site dataset should align to:

- `data/schemas/pilot_visit.schema.json`
- `data/schemas/pilot_adverse_event.schema.json`

If the site uses additional operational fields, they should be:

- documented in a local data dictionary;
- kept separate from repo-required fields when possible;
- mapped explicitly before export.

## Access Control

Minimum role separation:

- PI or delegated clinician for clinical oversight;
- study coordinator for workflow operations;
- data manager for deidentified export control;
- device/QC lead for instrument records;
- statistician or analyst for approved research dataset access.

Access rules:

- least privilege;
- named users only;
- documented provisioning and deprovisioning;
- no shared generic accounts for data edits where avoidable.

## Data Entry And Correction Rules

- original entries must remain reconstructable through audit trail or version history;
- corrections require date, operator identity or code, and reason;
- protocol deviations must be logged separately, not silently overwritten;
- canonical versus noncanonical status must remain auditable.

## Device Metadata And Harmonization

For each relevant measurement modality, capture:

- manufacturer;
- model;
- software version;
- site device ID;
- operator code;
- measurement order;
- time of day;
- harmonization status.

If device stack changes longitudinally:

- do not backfill sameness by assumption;
- record the change explicitly;
- document harmonization review outcome.

## Environment Context

The following are permitted as passive, auditable fields only:

- `outdoor_time_band`
- `near_work_band`
- `light_exposure_context`
- `school_intensity_proxy`

These fields:

- may be missing;
- must not be used to operationalize `u_ENV` in v1;
- must remain clearly labeled as observational metadata.

## AE And Deviation Handling

- AEs must be logged promptly according to local IRB/site requirements and the repo AE SOP;
- protocol deviations must be logged as operational events, even when the visit remains stored;
- urgent clinical care and referral remain outside the software and under licensed clinical governance.

## Transfer, Storage, And Backup

- local source data remain in approved site systems;
- research exports should be stored in sponsor or research-controlled folders with restricted access;
- transfer method must be documented;
- backup and disaster recovery follow local institutional policy and sponsor requirements.

## Retention And Destruction

- retention period must follow local law, sponsor policy, and IRB/IEC requirements;
- destruction or archival route must be documented before study closeout;
- repo-facing artifacts should retain version history sufficient for scientific traceability.

## Monitoring And QC Review

Minimum routine review:

- missingness review;
- schema alignment review;
- device provenance completeness review;
- orthokeratology washout and contamination completeness review;
- AE log reconciliation;
- deviation log reconciliation.

## Local Fields To Complete

- `[STORAGE_LOCATION]`
- `[TRANSFER_METHOD]`
- `[BACKUP_POLICY_REFERENCE]`
- `[RETENTION_PERIOD]`
- `[LINKAGE_FILE_OWNER]`
- `[DATA_EXPORT_OWNER]`
- `[DATA_REVIEW_FREQUENCY]`

## Related Repo Documents

- `docs/clinical/PILOT_STUDY_PROTOCOL_v1.1.md`
- `docs/clinical/PILOT_CRF_v1.md`
- `docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md`
- `docs/implementation/CLINICAL_INPUT_BRIDGE.md`

## External References

1. ICH E6(R3) Step 4 Final Guideline. https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106.pdf
2. WHO ICTRP overview and TRDS. https://www.who.int/clinical-trials-registry-platform/data/ and https://www.who.int/clinical-trials-registry-platform/network/who-data-set
3. NICHD DASH de-identification guidance. https://dash.nichd.nih.gov/sites/dash/files/2025-08/nichd-dash-data-and-biospecimen-catalog-de-identification-guidance.pdf
