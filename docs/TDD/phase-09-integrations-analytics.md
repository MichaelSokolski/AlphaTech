# Phase 9 — Integrations and Product Analytics

## 9.1 Integration principles

1. Prefer controlled file intake before provider APIs unless a specific pilot institution has proven access, terms, stable data quality, and reconciliation value.
2. Isolate every vendor behind an adapter with typed inputs/outputs, versioned contracts, bounded timeouts, quotas, observability, and an exit/manual path.
3. Keep source payload, normalized candidate, and approved domain fact distinct.
4. No external connector can bypass authorization, review, audit, or tenant scope.
5. Treat all inbound provider data and document content as untrusted.

## 9.2 Provider and data-flow register

| Integration | Pilot status / purpose | Data direction and classification | Authentication | Processing and failure behavior |
|---|---|---|---|---|
| OIDC identity provider | Required, vendor not selected; login, MFA, session and identity lifecycle | Inbound identity claims and auth outcome; personal/confidential | OIDC Authorization Code + PKCE; issuer/audience/signature validation | Online auth; if provider unavailable, deny new login; revoke local session when user or Tenant membership is disabled |
| CSV/XLSX/PDF intake | Required; operator-provided statements/notices | Inbound Restricted financial/legal/personal content | Authenticated upload grant scoped to user, Tenant, Family and import ID | Quarantine then scan/parse asynchronously; malformed rows reported; no authoritative write without review |
| AI extraction API | Optional; candidate field extraction and constrained narrative draft | Minimum necessary document excerpt or approved structured values; Restricted | Workload identity or secret-manager credential; provider-specific authenticated TLS | Async; strict schema; quota/timeout; manual fallback; AI feature kill switch |
| Email provider | Optional; generic notification and secure access link | Outbound destination address and opaque short-lived URL; Confidential | Secret manager; sender-domain validation | Queue/retry; no financial attachments or detail; portal/report remains available if vendor fails |
| SMS / WhatsApp Business | Optional and legal/provider review required | Generic alert only; phone number and opaque link | Provider token and approved template/business account | No holdings, amounts, documents, instructions, or authentication factors; fallback to email/in-app notification |
| Bank/broker/custodian APIs | Not in pilot by default; possible later balances/positions/activity | Inbound restricted holdings, cash, transactions and metadata | Provider OAuth/client credential and data-only scopes; per-customer authorization | Connector-specific quotas/cursors; idempotent sync; reconciliation and stale status; no trade/payment scopes |
| Fund manager/administrator | Later; capital calls, distributions, statements, NAV | Inbound Restricted investment data and documents | Contracted API/file credential, least privilege | Async schedule; source lineage; duplicates and restatements create explicit versions |
| Market data / FX | Later; prices, reference data and FX | Inbound licensed data; vendor rights apply | Vendor credential; terms/redistribution constraints | Store source, effective timestamp, market calendar and license metadata; stale/missing rates block or warn per report policy |
| KYC/KYB/AML | Not included absent legal decision | Potentially highly sensitive identity/beneficial-owner results | Vendor-specific, purpose-limited; strict access | Human-authorized workflow only; no automated eligibility decision; data minimization and retention review required |
| E-signature | Later; signatures and completion evidence | Outbound/inbound legal documents and signature events | Contracted OAuth/API and webhook signature | Verify callbacks and replay protection; retain signed artifact/hash; never treat webhook alone as approval |
| Accounting / BI / warehouse | Later; export or reporting | Outbound minimized financial data | Per-destination credentials and export grants | Explicit user authorization, export audit and reconciliation; no implicit broad sync |

No payment, billing, or custody provider is required for the proposed MVP.

## 9.3 File-ingestion contract

Accepted format/version, size limits, encoding, sheet selection, date parsing, decimal separators, currency mapping, and required fields are configurable per source template. Every upload receives a `source_id`, content hash, `family_id`, submitting principal, source institution, period/as-of hint, and import schema version.

The upload path uses a short-lived, single-object, scoped authorization. The object first lands in quarantine. Validation includes extension/MIME agreement, size, archive expansion limits, macro policy, malware scanning, parser resource limits, and duplicate hash detection. XLSX formulas/macros are not executed. PDF processing is isolated and resource-bounded.

Parser output is a typed candidate set with row/page/field locators and normalization warnings. Invalid rows are preserved in an error report; the user sees accepted/rejected counts and the reason per field. Re-imports use an idempotency key and source references; partial acceptance is a deliberate user/reviewer action and is fully audited.

## 9.4 Adapter interface and operational contract

Each adapter exposes:

- `provider`, `integration_type`, supported API/schema versions, and configured scope;
- typed `request`/`response` and source metadata;
- `connectivity_status`, `last_success_at`, `cursor`/watermark, quota and expiry;
- normalized transient/permanent error codes without raw restricted response bodies;
- timeout, retry policy, idempotency key, correlation ID, and cancellation behavior;
- health/readiness and operator-facing remediation guidance.

Credentials are never stored in integration rows; only a secret reference is stored. Webhooks require signature verification, clock-skew policy, replay/idempotency protection, and an allowlist of event types. Provider responses are stored only under approved retention and classification.

## 9.5 AI service flow

A worker sends the minimum authorized content needed for an extraction task to a contracted enterprise endpoint only when the Tenant/system feature switch, data classification policy, and provider approval all permit it. The call is bounded by size, token, latency, concurrency, and cost quotas. Provider/model/prompt/schema versions are recorded. The result must conform to a strict schema and include source locators. It is stored as a draft; the analyst reviews before any material fact becomes authoritative.

No production endpoint or provider is selected. Verify zero-retention/no-training, processing region, subprocessors, abuse monitoring, logging, deletion, SLA, model version pinning, and contract before activation. Provider refusal/outage/quota exhaustion leaves a visible failed/manual-review state and never returns a success-shaped empty extraction.

## 9.6 Product analytics and KPI mapping

Use server-side first-party instrumentation from committed domain events. Analytics is not the audit system and is not an entitlement source. Proposed events:

| Event | Allowed properties | Product measure |
|---|---|---|
| `family_setup_completed` | pseudonymous family/tenant key, workflow version, duration bucket | Setup time and operator adoption |
| `import_submitted` | format, source category, row-count bucket | Intake volume and source mix |
| `import_review_completed` | elapsed-time bucket, corrected-field-count bucket, outcome | Analyst effort and correction rate |
| `required_field_status_recorded` | field category, complete/missing aggregate | Data completeness |
| `report_generated` / `report_approved` | period length, job duration, outcome | Report cycle time and success |
| `task_completed` | task category, elapsed-time bucket | Operational process throughput |
| `access_denied` | policy reason category and resource class | Security signal and policy usability |

Never include names, account/asset IDs, exact amounts, document content, contact information, prompt text, free text, or precise private-investment terms. Use pseudonymous identifiers with a documented re-identification barrier and retention period. Analytics delivery to a third party remains disabled until privacy/legal review. No A/B experimentation is planned for financial decision screens.

## 9.7 Integration acceptance criteria

Vendor term and security review; least-privilege scope; secret rotation; typed contract tests; timeout/rate/retry tests; duplicate/replay tests; redaction test; stale-data visibility; manual fallback; health monitoring; reconciliation evidence; and successful disable/decommission procedure. Integration credentials and live customer documents are prohibited in ordinary CI.
