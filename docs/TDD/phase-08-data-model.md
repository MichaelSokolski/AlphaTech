# Phase 8 – Data Model and Persistence Design

## 8.1 Source of truth and database decision

The canonical structured store is proposed to be PostgreSQL. Family structures, ownership, access grants, holdings, alternative-investment events, source provenance, and report snapshots are relational and require cross-entity validation and transactional consistency. Use private object storage for source binaries and generated artifacts; PostgreSQL stores metadata, hash, classification, version, and resource relationships.

The repository's [`datamodel.html`](../../datamodel.html) is the interactive ERD and currently models a Party supertype, ownership, grants, accounts, assets, commitments, imports, and optional prototype analytics. This document resolves intended semantics; the ERD must be updated if approved schema choices diverge.

## 8.2 Entity relationship overview

```mermaid
erDiagram
  TENANT ||--o{ FAMILY : serves
  TENANT ||--o{ MEMBERSHIP : contains
  APP_USER ||--o{ MEMBERSHIP : holds
  PARTY ||--o| PERSON : specializes
  PARTY ||--o| LEGAL_ENTITY : specializes
  PARTY ||--o| FAMILY_PARTY : specializes
  FAMILY ||--o{ PARTY : groups
  PARTY ||--o{ OWNERSHIP : owns
  PARTY ||--o{ OWNERSHIP : is_owned
  FAMILY ||--o{ ACCOUNT : has
  FAMILY ||--o{ PORTFOLIO : groups
  ASSET_CLASS ||--o{ ASSET : classifies
  ASSET ||--o{ HOLDING : held_in
  PARTY ||--o{ HOLDING : owns
  ASSET ||--o{ VALUATION : valued_by
  COMMITMENT ||--o{ CAPITAL_CALL : called_by
  COMMITMENT ||--o{ DISTRIBUTION : returns
  FAMILY ||--o{ DOCUMENT : scopes
  DOCUMENT ||--o{ DOCUMENT_VERSION : versions
  DOCUMENT ||--o{ IMPORT_BATCH : sources
  IMPORT_BATCH ||--o{ EXTRACTION : proposes
  FAMILY ||--o{ REPORT : snapshots
  APP_USER ||--o{ ACCESS_GRANT : receives
```

## 8.3 Logical schema

Conventions: primary keys are UUID; monetary values are `NUMERIC(24,8)` or a business-justified precision; currency is `CHAR(3)` ISO 4217; dates are `DATE` when calendar dates and `TIMESTAMPTZ` for instants; mutable entities have created/updated timestamps and an optimistic-lock `version`; tenant-owned records have non-null `tenant_id`.

### Tenancy, identity, authorization

- `tenant(id, name, status, home_region, settings_json, created_at)`
- `app_user(id, oidc_issuer, oidc_subject, person_id nullable, email_ref, status, locale, last_login_at)`
- `membership(id, tenant_id, user_id, status, joined_at, unique(tenant_id,user_id))`
- `role(id, tenant_id nullable, code, display_name, scope_type, policy_version, status)`
- `role_permission(role_id, action, resource_type)`; use explicit rows rather than unrestricted permission JSON for enforceable permissions.
- `access_grant(id, tenant_id, user_id, family_id nullable, entity_id nullable, document_id nullable, resource_type, resource_id nullable, action, valid_from, valid_to nullable, granted_by, reason, revoked_at nullable)`

Grant uniqueness and overlap policy must be defined. Every authorization decision records the policy/version and resource classification where audit requires it.

### Family, Party, and ownership

- `family(id, tenant_id, display_name, base_currency, status, service_owner_user_id nullable, opened_at, closed_at nullable)`
- `party(id, tenant_id, family_id nullable, kind, display_name, status)`
- `person(party_id, preferred_name nullable, legal_name_ref nullable, contact_ref nullable, locale nullable)`
- `legal_entity(party_id, legal_name, entity_type, jurisdiction, identifier_ref nullable, status)`
- `ownership(id, tenant_id, family_id, owner_party_id, owned_party_id, relationship_type, interest_kind, percentage nullable, valid_from, valid_to nullable, source_document_id nullable, review_status)`

Party specialization must be constrained to exactly one applicable subtype. `interest_kind` distinguishes legal title, economic/beneficial interest, family relationship, control, or another reviewed relationship; it never creates an access grant. Percentages must be between 0 and 100; effective periods must be valid and overlapping interests require domain-specific validation.

### Accounts, assets, and liabilities

- `institution(id, tenant_id nullable, name, provider_type, country nullable, status)`
- `account(id, tenant_id, family_id, owner_party_id, institution_id nullable, account_type, account_ref_token nullable, currency, status)`
- `portfolio(id, tenant_id, family_id, owner_party_id, name, base_currency, status)`
- `asset_class(id, code, name, category, is_alternative, status)`; controlled reference data.
- `asset(id, tenant_id, family_id, asset_class_id, name, identifier nullable, institution_id nullable, country nullable, local_currency, status, source_system nullable)`
- `holding(id, tenant_id, family_id, asset_id, owner_party_id, account_id nullable, portfolio_id nullable, quantity nullable, ownership_pct nullable, local_value nullable, currency, as_of, source_document_id nullable, review_status, version)`
- `valuation(id, tenant_id, asset_id, amount, currency, as_of, basis, source_type, source_document_id nullable, reliability, approved_by nullable, approved_at nullable, version)`
- `liability(id, tenant_id, family_id, institution_id nullable, asset_id nullable, balance, currency, due_date nullable, source_document_id nullable, as_of, review_status)`
- `liability_party(liability_id, party_id, share_pct nullable)` for multiple liable parties.

Validate that asset, holding, account, portfolio, family, and owner Party belong to the same Tenant and compatible Family scope. Avoid storing full bank account numbers unless justified; prefer tokenized/last-four references.

### FX and financial events

- `fx_rate(id, currency, base_currency, rate, effective_at, source, source_ref nullable, approved_by nullable, unique(currency,base_currency,effective_at,source))`
- `fund(id, tenant_id, family_id nullable, manager_institution_id nullable, name, strategy nullable, vintage_year nullable, currency, status)`
- `commitment(id, tenant_id, family_id, fund_id, asset_id nullable, investor_party_id, amount, currency, signed_on nullable, status, source_document_id nullable, version)`
- `capital_call(id, tenant_id, commitment_id, source_ref nullable, amount, currency, issued_at nullable, due_at, paid_at nullable, status, source_document_id nullable, idempotency_key)`
- `distribution(id, tenant_id, commitment_id, source_ref nullable, amount, currency, declared_at nullable, paid_at, distribution_type, status, source_document_id nullable, idempotency_key)`
- `transaction(id, tenant_id, account_id nullable, asset_id nullable, capital_call_id nullable, distribution_id nullable, event_type, amount, currency, value_date, source_document_id nullable, source_ref nullable, status)`

A transaction/event may reference no more than one mutually exclusive event origin unless a specific reconciled relationship is modeled. Enforce unique upstream source keys where available; where absent, use a reviewed duplicate-resolution workflow, not a guessed natural key.

### Documents, imports, work, reporting, audit

- `document(id, tenant_id, family_id, title, category, classification, visibility_scope, uploaded_by, created_at, retention_class, legal_hold)`
- `document_version(id, tenant_id, document_id, version_no, object_key, sha256, media_type, size_bytes, scan_status, created_at, unique(document_id,version_no))`
- `document_link(id, tenant_id, document_id, resource_type, resource_id, access_scope)`
- `import_batch(id, tenant_id, family_id, document_version_id, method, parser_version, model_version nullable, idempotency_key, status, submitted_by, started_at, completed_at nullable, handling_seconds nullable)`
- `extraction(id, tenant_id, import_batch_id, source_locator, target_type, target_id nullable, field_name, proposed_value_json, confidence nullable, corrected_value_json nullable, disposition, reviewer_id nullable, reviewed_at nullable)`
- `task(id, tenant_id, family_id, assignee_user_id nullable, title, task_type, due_at nullable, status, priority, resource_type nullable, resource_id nullable, created_by)`
- `report(id, tenant_id, family_id, period_start, period_end, cutoff_at, calculation_version, data_snapshot_ref, artifact_document_id nullable, language, status, approved_by nullable, approved_at nullable)`
- `report_delivery(id, tenant_id, report_id, user_id, channel, token_hash, expires_at, revoked_at nullable, opened_at nullable)`
- `audit_log(id, tenant_id nullable, actor_user_id nullable, action, resource_type, resource_id nullable, event_at, request_id, source, result, before_hash nullable, after_hash nullable, metadata_minimized)`

## 8.4 Constraints and tenancy enforcement

Every tenant-owned table includes `tenant_id` and required composite references (for example `(tenant_id,family_id)` and `(tenant_id,asset_id)`) so cross-Tenant references are rejected by the database. Set application context on each transaction and enforce PostgreSQL RLS as defense in depth. App roles cannot bypass RLS; migrations use a separate controlled role. Ensure connection-pool reset prevents tenant context bleed between requests.

Access policy is checked in application code for action/resource semantics and in RLS for tenant/family row scope. RLS does not replace authorization for field-level sensitivity, export, storage, or role checks. Test both layers independently.

## 8.5 Data lifecycle and consistency

Import lifecycle: `created → uploaded → quarantined → scanning → parsing → needs_mapping/needs_review → approved/rejected/failed`. Approved input creates versioned domain facts inside one transaction. Drafts never contribute to official totals.

Valuations and ownership are time-versioned; corrections append/revise with actor, reason, and source. Report snapshots pin record versions, cutoff, calculation version, FX inputs, and explicit exclusions. Audit is append-only. Business rows may be soft-deactivated; deletion follows legal retention, reference integrity, and legal-hold policy.

Authoritative financial data and grants use ACID transactions. Background events and analytics are at-least-once/idempotent. Derived display summaries may be recomputed and can be eventually consistent only when freshness is surfaced. There is no distributed transaction with a provider.

## 8.6 Indexes and query design

Initial indexes: family lists `(tenant_id,family_id,status,updated_at)`; assets `(tenant_id,family_id,asset_class_id)`; valuations `(tenant_id,asset_id,as_of DESC)`; events `(tenant_id,commitment_id,value_date)`; tasks `(tenant_id,family_id,status,due_at)`; imports `(tenant_id,family_id,status,created_at)`; audit `(tenant_id,event_at DESC)` and resource lookup; unique idempotency/source reference. All foreign keys are indexed as needed for joins and deletes.

Use bounded cursor pagination and explicit report date ranges. Do not return an unbounded family graph. Review `EXPLAIN (ANALYZE, BUFFERS)` against representative synthetic volumes; indexes must not leak cross-tenant information through global result counts.

## 8.7 Migrations, partitions, backup

Use versioned SQL migrations, immutable once promoted, executed by a privileged deployment identity. CI runs clean install, upgrade from previous version, constraint checks, and rollback/forward-fix rehearsal. Production changes follow expand → deploy-compatible code → backfill → validate → contract.

No sharding or partitioning at pilot volume. Reassess time partitioning of audit/events based on retention and query measurements. Proposed encrypted managed backups/PITR and object versioning require selected-provider verification. Test complete restore of relational data, documents, KMS access, hashes, grants, and report artifacts. Backup cadence, retention, and RPO/RTO remain owner decisions.

## 8.8 Data-model open issues

Finalize multi-family versus single-family representation; decide party supertype semantics; define historical ownership validation; classify identifying fields; define event source/idempotency keys; establish FX source/approval and rounding; determine retention/legal hold; reconcile this schema with the interactive ERD before implementation.
