# Consent And Assent Package v1

## Scope

This package provides repo-ready research text blocks and checklists for parental permission and child assent for the pilot. Local IRB/IEC and jurisdictional law control the final approved wording.

## Hard Boundaries

- research-only;
- no PHI in repo-facing artifacts;
- no automated treatment recommendation;
- no promise of direct clinical benefit;
- no site should use this package without local ethics review and legal adaptation.

## Truth Labels

### Evidence Established

- research involving children requires parental permission and assent from children capable of providing it, subject to local law and IRB/IEC review;
- assent should reflect the age, maturity, and psychological state of the child;
- informed consent must occur before research participation and should be documented clearly.

### Working Hypothesis

- clear separation of research, routine care, and software analysis boundaries improves family understanding and reduces overclaim.

### Design Decision

- the repo package provides modular text for parent permission, child assent, privacy explanation, withdrawal, and re-consent rather than a jurisdiction-specific legal form.

### Speculation

- any assumption that one universal consent form is sufficient across jurisdictions, languages, or IRB categories.

## Package Components

1. Parent permission information sheet and signature block.
2. Child assent script for younger children.
3. Child assent script for older children/adolescents.
4. Optional re-consent and amendment notice language.
5. Privacy and data-use explanation.
6. Documentation checklist for the site.

## Parent Permission Information Sheet Template

### Study Title

Pilot validation of a deterministic digital twin workflow for pediatric myopia research.

### Why Your Child Is Being Invited

Your child is being invited because they have attended or may attend visits related to myopia monitoring or myopia treatment. The study is collecting research data about eye measurements over time. The main measurement of interest is axial length, which is a structural measurement of the eye. Cycloplegic refraction is the canonical refractive measurement when it is performed.

### What This Study Is

This is a research study. It is not a clinical care protocol and it does not automatically decide treatment for your child. Any treatment choices remain between you and your child’s clinical care team.

### What Will Happen If You Agree

Depending on the local site workflow, the study may include:

- review of existing deidentified clinical records;
- collection of research data during future clinic visits;
- recording of axial length, cycloplegic refraction when performed, keratometry if available, treatment history, device information, and visit metadata;
- review of orthokeratology use, washout status, and possible residual optical effects;
- recording of adverse events and protocol deviations if they occur.

### What Will Not Happen

- the software will not automatically recommend treatment for your child;
- the study will not replace clinical judgment;
- the study will not use your child’s name or other direct identifiers in repo-facing data files.

### Risks And Discomforts

Potential burdens may include those already associated with routine pediatric myopia visits and related study documentation, such as:

- temporary blur, light sensitivity, or discomfort when cycloplegic drops are used as part of the local clinical/research workflow;
- inconvenience from extra time needed for measurements or documentation;
- privacy risk if research data were mishandled, which the study seeks to reduce through deidentification and restricted access;
- risks associated with usual clinical care or prescribed myopia management remain under the treating clinician and are not created by the software itself.

Local site documents must describe any locally applicable treatment-specific risks using IRB-approved wording.

### Benefits

Your child may or may not receive direct benefit from participating. The study may help researchers understand how to collect myopia data more consistently and how to evaluate measurements in an auditable way. Participation does not guarantee better vision, slower progression, or better treatment selection.

### Privacy

Research data exported for repo-compatible analysis will use a study code instead of direct identifiers. The site will keep any linkage between the study code and the patient identity in a restricted local file, if such a linkage file is needed at all. Repo-facing datasets must not include direct PHI.

### Voluntary Participation

Participation is voluntary. You may refuse participation or withdraw permission at any time, subject to local regulations and any limits already explained by the site for data that have already been collected or deidentified.

### Costs And Compensation

`[SITE TO COMPLETE: describe whether there are extra costs, reimbursements, or no compensation.]`

### Questions Or Problems

`[SITE TO COMPLETE: PI contact, study coordinator contact, IRB/IEC contact, urgent clinical contact route.]`

## Parent Permission Signature Block Template

I have read or had explained to me the information above. I have had the opportunity to ask questions. I understand that this is research and not an automated treatment program. I voluntarily give permission for my child to participate.

- Parent/guardian name: `[local form field]`
- Signature: `[local form field]`
- Date: `[local form field]`
- Relationship to child: `[local form field]`
- Person obtaining permission: `[local form field]`
- Date/time obtained: `[local form field]`

If required locally:

- Witness signature: `[local form field]`
- Interpreter signature: `[local form field]`

## Child Assent Script Template: Younger Child Version

Hello. We are doing a research study about how children’s eyes change over time. If you join, we may write down measurements from your eye visits, like the length of the eye and glasses-related measurements. Some visits may use drops that make focusing blurry for a while. We will also write down which devices were used and whether anything unusual happened during the visit.

This study is for research. A computer program may help researchers look at the measurements later, but it does not decide your treatment by itself.

You do not have to be in the study. You can say no. If you say yes now, you can change your mind later.

Do you have any questions?

Assent response:

- Child agrees: `[local form field]`
- Child does not agree: `[local form field]`
- Person obtaining assent: `[local form field]`
- Date: `[local form field]`

## Child Assent Script Template: Older Child / Adolescent Version

You are being asked to join a research study about myopia, or short-sightedness, in children. The study collects eye measurements over time. The main structural measurement is axial length. When cycloplegic refraction is done, that is the main refractive measurement used for the research dataset.

This study is separate from normal treatment decisions. The study software does not automatically choose treatment for you. Your doctor or optometrist remains responsible for clinical care.

If you join, the study may use measurements from your visits, record what devices were used, note whether you have worn orthokeratology lenses recently, and document any side effects or unusual visit problems. Your research records should use a study code instead of your name in the repo-facing dataset.

You can ask questions now or later. You can say no. If you say yes, you can still stop later, subject to the local rules that have been explained to you.

Assent documentation:

- Child/adolescent assent: `[local form field]`
- Signature or mark if required locally: `[local form field]`
- Date: `[local form field]`
- Person obtaining assent: `[local form field]`

## Re-Consent / Amendment Language Template

We are asking you to review updated study information because the research protocol, data handling, or study procedures have changed. Please review the updated information and ask any questions before deciding whether to continue participation.

## Site Documentation Checklist

- [ ] Current IRB/IEC-approved parent permission form filed.
- [ ] Current IRB/IEC-approved child assent materials filed.
- [ ] Version number and date visible on all forms.
- [ ] Non-English versions approved if applicable.
- [ ] Documentation of who obtained permission/assent.
- [ ] Date and time of permission/assent recorded.
- [ ] Copy offered or provided to parent/guardian as required locally.
- [ ] Withdrawal documentation workflow defined.

## Required Local Adaptations Before Use

- local legal age rules;
- one-parent versus two-parent permission rule if applicable;
- non-English speaker process;
- compensation language;
- injury language if required locally;
- contact details;
- data sharing statement consistent with local sponsor policy.

## Related Repo Documents

- `docs/clinical/PILOT_STUDY_PROTOCOL_v1.1.md`
- `docs/clinical/DATA_MANAGEMENT_PLAN_v1.md`
- `docs/clinical/ADVERSE_EVENT_AND_REFERRAL_SOP_v1.md`

## External References

1. OHRP Informed Consent FAQs. https://www.hhs.gov/ohrp/regulations-and-policy/guidance/faq/informed-consent/index.html
2. OHRP Research with Children FAQs. https://www.hhs.gov/ohrp/regulations-and-policy/guidance/faq/children-research/index.html
3. OHRP Subpart D summary. https://www.hhs.gov/ohrp/regulations-and-policy/regulations/45-cfr-46/common-rule-subpart-d/index.html
4. ICH E6(R3) Step 4 Final Guideline. https://database.ich.org/sites/default/files/ICH_E6%28R3%29_Step4_FinalGuideline_2025_0106.pdf
