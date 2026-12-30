# Phase 11 — Data Governance and Privacy

## 11.1 Governance roles and record of processing

Before live data, identify for each processing activity: the family/operator/company role; controller/business owner; processor/subprocessor; purpose; lawful basis/consent where required; data categories; recipients; hosting and support locations; retention; transfer mechanism; rights process; and security owner. The relationship between platform company, FO operator, and family is not yet contractually settled.

Maintain a data inventory and data-flow record linked to the schema, external vendors, architecture trust boundaries, and privacy notices. Review it when a new integration, AI feature, analytics event, export, jurisdiction, or customer type is introduced.

## 11.2 Classification and handling

| Class | Examples | Minimum handling |
|---|---|---|
| Public | Business material explicitly approved for publication | Owner approval; integrity/version record |
| Internal | Generic configuration, non-sensitive runbooks | Workforce access; no credentials |
| Confidential | Pseudonymous workflow metrics and internal operating data | Need-to-know access, restricted export, retention limit |
| Restricted | Family identities/relationships, financial records, legal documents, account references, reports, grants, AI source/result | Encryption in transit/at rest, explicit scope, MFA where appropriate, sensitive-access audit, no secondary use by default |

Customer uploads default to Restricted. Reclassify only through an authorized, documented decision. A “family-visible” label is a sharing attribute, not a lower sensitivity classification.

## 11.3 Purpose limitation and minimization

For each form and import template, document why each field is needed and whether it is mandatory, optional, or intentionally not collected. Do not collect bank login credentials, payment-card information, health data, or national identifiers unless a specific lawful purpose and protection are approved. Prefer tokenized institution references and minimized contact fields.

Keep distinct representations for:

- source-reported value and its file/page/row;
- normalized candidate value;
- human-corrected and approved value;
- system-calculated value with formula version;
- derived report presentation value.

Do not overwrite provenance when values are corrected or translated.

## 11.4 Retention, deletion, and legal hold

No exact retention period is approved. Establish schedules separately for customer records, source documents, report artifacts, identity/audit records, analytics, queue payloads, temporary extraction data, and backups. For every schedule specify event that starts the clock, legal hold exception, deletion method, owner, verification evidence, and backup expiry behavior.

Termination procedure: revoke users and integration credentials; provide approved export; preserve legally required records/holds; delete active records and objects on the agreed schedule; let backups expire under documented lifecycle; record completion evidence. Do not claim immediate erasure from immutable backup copies.

## 11.5 Data-subject and customer rights workflows

Design a verified request intake for access, correction, export, restriction, or deletion where required. Verify requester identity and authority without disclosing record existence. Track scope, legal review, affected primary/derived data, vendor requests, deadlines, exceptions, completion evidence, and communication. A correction must preserve audit history and report-snapshot integrity.

## 11.6 Privacy by design and operational controls

- Tenant/family-scoped data access and periodic grant reviews.
- Minimized event/log/trace payloads; redact identifiers and content before export.
- Synthetic data in dev/test; production data never copied to local development.
- Least-privilege vendor and support access; JIT, purpose, approval, expiry, audit.
- Privacy review before a new feature, vendor, region, analytics event, or AI flow.
- Data-processing/subprocessor register, DPA and transfer assessment.
- Breach detection, escalation, legal notification decision, evidence preservation, and customer communication runbook.
- User-facing notice describes processing, sharing, AI assistance, and retention accurately.

## 11.7 AI-specific data governance

The default is manual processing until an AI vendor and data pathway have documented approval. If enabled:

1. Restrict use to document extraction and narrative drafting on approved/calculated values.
2. Send only the minimum excerpt and contextual fields needed; do not send whole family portfolios by default.
3. Contractually verify no training, zero retention or approved retention, region, subprocessors, deletion, access controls, and breach obligations.
4. Keep source documents and raw prompt/output out of routine logs and analytics.
5. Retain only the structured candidate, provenance, provider/model/prompt version, reviewer changes, and decision evidence under an approved schedule.
6. Do not use customer data for training, fine-tuning, evaluation corpus, or general product improvement without separate written approval and lawful basis.
7. Disable the capability if contract, region, quota, provider configuration, or data classification cannot be verified.

## 11.8 Ownership and approval matrix

| Decision/control | Accountable owner | Required contributors |
|---|---|---|
| Data purpose, required fields, quality | Product/business owner | FO operations, analyst |
| Controller/processor roles, legal basis, retention | Legal/privacy lead | Business sponsor, vendor manager |
| Classification, access policy, breach response | Security/privacy lead | Platform/tenant administrators |
| Vendor and transfer approval | Legal/privacy lead | Security, engineering, procurement |
| AI processing approval and disable criteria | Privacy/security lead | Product, AI owner, legal |
| Customer export/deletion request | Contractually designated controller | Platform processor, legal |

## 11.9 Open decisions

Confirm jurisdictions, data roles, retention durations, backup expiry, data residency, subprocessor list, subject-rights SLA, audit immutability capability, and whether any family data can be processed by external AI. These remain launch blockers, not implementation details to assume.
