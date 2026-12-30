# Phase 4 – Feature Specification

This specification is an implementation-oriented baseline. Priority is relative to the pilot; a P0 feature is not release-ready until the acceptance and security conditions below pass.

## F-01 – Identity, Tenant Membership, and Access Policy (P0)

**Purpose:** authenticate staff and family users and enforce explicit tenant/family/entity/resource scope.

**Roles:** Platform Administrator, Tenant Administrator, Relationship Manager, Investment Operations, Analyst/Reviewer, Family Principal, Family Member/Delegate, External Professional. Assign role permissions centrally; do not encode one-off permissions in UI.

**Behavior:** user authenticates through approved OIDC provider with MFA. Server resolves user, active Tenant membership, role, explicit grants, resource scope, sensitivity, and grant validity. The same policy evaluates API read/write, search, counts, exports, report creation, background jobs, object upload/download, and support access. Family context selector changes user intent only; it is never evidence of authority.

**Acceptance:** deny by default; expired/revoked grants fail immediately; no user-controlled tenant scope; list/count/search do not leak inaccessible records; object URLs are short-lived and scoped; all privileged grant changes are audited; negative cross-Tenant and cross-family tests cover every resource family.

**Failure:** if identity or policy cannot be evaluated, fail closed. Return safe non-enumerating responses for inaccessible resources.

## F-02 – Family, Party, Entity, and Relationships (P0)

**Data:** Family, Party, Person, Legal Entity, relationship/ownership rows, effective dates, source evidence, status, jurisdiction where applicable.

**Behavior:** create/edit in draft; validate mandatory identifiers and dates; allow multiple persons/entities, trusts, partnerships, and family links; preserve version history. A relationship may represent legal title, economic entitlement, family role, or another approved category. Each has distinct semantics and does not imply application permissions.

**Acceptance:** no overlapping conflicting effective-date rows unless explicitly permitted; ownership percentage is in range and may remain unknown; changes retain source/reviewer; family transfer between Tenants is not a normal edit and requires a controlled migration.

## F-03 – Unified Asset, Account, Portfolio, and Liability Register (P0)

**Asset coverage:** equities, fixed income, cash, deposits, pensions/study funds, real estate, crypto, venture/private-company holdings, private credit, buyout/venture funds, and SPV-held assets. Capture and reporting support do not imply a live connector or native accounting treatment.

**Fields:** asset class, display name/identifier, family and owning Party, account/portfolio links, institution/manager, country, local currency, quantity/share where relevant, value or valuation reference, as-of/effective date, source, reviewer, status, and notes under an approved sensitivity policy.

**Acceptance:** money is `NUMERIC`/decimal; currency is explicit; missing data is represented as missing, not zero; value has source/date/basis; local and base currency are not conflated; private asset estimates are labeled; valid/historical revisions remain queryable. Batch totals must reconcile to approved source/control totals within an explicitly configured tolerance.

## F-04 – Deterministic Calculation and FX (P0)

**Responsibilities:** total assets, liabilities, net worth, currency conversion, commitment balance, capital-call/distribution totals, exposure weights, and any approved liquidity/risk calculations.

**Contract:** functions are deterministic for the same versioned inputs and configuration. Store formula version, cutoff time, source FX rate/date/provider, rounding mode, base currency, and output. LLM output is not an input to an authoritative calculation until an authorized user approves a structured record.

**Acceptance:** decimal arithmetic; edge tests for zero, negative where valid, missing FX, stale value, rounding, out-of-order events, and duplicates; reports disclose valuation date and missing/stale sources.

## F-05 – Alternative-Investment Operations (P0)

**Records:** manager/product/fund; strategy/vintage; commitment and investor; calls with due/paid status; distributions; NAV/valuation; associated documents and tasks.

**Lifecycle:** proposed → active → fully called/realized → closed, with event statuses defined separately. Rejected/voided events remain visible in audit history and are not counted in totals. Corrections create revisions; they do not silently rewrite an approved report's historical input.

**Out of scope:** fund accounting, capital call collection, subscription execution, allocation, investor suitability determination, payment initiation, custody, SPV administration.

## F-06 – Import, Extraction, Reconciliation, and Analyst Review (P0)

**Input:** user-uploaded CSV/XLSX/PDF and later approved file types. Preserve original bytes, SHA-256, uploader, Tenant/Family, received time, file classification, and parser version.

**Pipeline:** upload quarantine → validation/malware scan → parser/optional AI → candidate records with source coordinates and confidence → mapping/reconciliation → analyst correction → authorized approval → transactional commit.

**Acceptance:** error reports identify row/field/reason; no partial silent success; duplicate submission is idempotent; AI extraction is visibly a draft; source excerpt/page/row is inspectable; reviewer action and before/after values are audited; invalid or low-confidence critical values block approval or require documented exception.

## F-07 – Document Vault and Secure Sharing (P0)

**Capabilities:** private object storage, metadata, classification, document versions, links to domain records, search within authorized scope, malware status, retention/legal hold, controlled upload/download.

**Acceptance:** no public bucket or permanent public URL; download endpoint revalidates access and emits an audit event; expiry/revocation is effective; visibility labels do not replace server authorization; object integrity hash is checked; unsupported or unsafe content stays quarantined.

## F-08 – Tasks and Approvals (P0)

Create, assign, due-date, status, priority, optional approval step, family/resource reference, and comments/history. Approval tasks identify the required role and authorized actor. Task lists and notifications are scoped; workflow state cannot be changed by merely hiding a UI control.

## F-09 – Periodic Reporting and Family Access (P1; portal decision open)

Build a report snapshot from approved inputs at a specified cutoff; show base currency, FX/as-of, omitted data, and illustrative/estimated markers; generate draft; route to authorized reviewer; approve immutable version; distribute notification only; require authentication/MFA and policy checks to view/download. Never send financial attachments through email or WhatsApp.

**Acceptance:** report totals reproduce from stored input snapshot and formula version; family member cannot access team-only content; link has expiry, revocation and no bearer-only access; generation/approval/view/export are audited.

## F-10 – Risk, Scenario, and Forecast Screens (Conditional / not MVP by default)

The prototype and investor one-pager contain risk, stress tests, allocation scenarios, and multi-year private-market forecasts. These are not established as validated MVP functionality by the initiation plan. Default implementation state: disabled or clearly labeled demonstration. Activation requires approved methodology, input provenance, independent calculation verification, model governance, user disclosures, and legal/compliance review.

## Feature dependency graph

Identity and access precede all sensitive resources. Party/family relationships precede account and holdings. Currency/provenance precede deterministic reporting. Document quarantine precedes import extraction. Reconciliation and review precede authoritative writes. Approved data precedes report calculation and narrative. Audit infrastructure precedes sensitive administration and distribution.

## Cross-cutting acceptance requirements

- Each feature defines authorization matrix, audit event, data classification, retention class, failure state, and owner.
- Error states are explicit and retry semantics are idempotent.
- Source attribution and timestamp survive imports, calculations, exports, and reports.
- Responsive layouts follow `mockup.html`; the prototype's local persistence/sample data are not production behavior.
- Accessibility and Hebrew/English behaviors meet the approved Phase 6 requirements.
