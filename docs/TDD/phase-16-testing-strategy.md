# Phase 16 – Testing Strategy

## 16.1 Test objectives

Verify that approved product behavior is correct, financial figures are reproducible, sensitive information remains within Tenant/Family scope, import and report workflows preserve provenance, accessibility works in supported locales, and provider or infrastructure failures do not bypass controls or silently lose work.

Every test links to a requirement, architecture decision, threat, or risk ID. Test results are retained as release evidence without customer payloads.

## 16.2 Test layers and owners

| Layer | Scope | Owner / execution |
|---|---|---|
| Domain unit | Ownership semantics, auth policy decisions, decimal formulas, rounding, date validity, lifecycle transitions, idempotency | Backend; every PR |
| DB/migration integration | Constraints, composite Tenant FKs, RLS, transaction rollback, migration upgrade, pool context reset | Backend + DevOps; PR and release |
| Adapter integration | Object quarantine/signing, queue retries, OIDC claims/session, AI/email contract behavior | Backend; mock/sandbox credentials only |
| API contract | OpenAPI compatibility, schema validation, safe errors, pagination/filter bounds, status codes, idempotency | Backend + QA |
| Authorization/security | Role-action-resource matrix, cross-Tenant/family, IDOR, exports/search/jobs/reports, revoked grants, support JIT | Security + Backend; release blocking |
| Web component/E2E | Family setup, import review, investment event, report approval, family read-only access, task workflows | Frontend + QA |
| Accessibility/localization | Keyboard paths, focus, semantic labels, screen-reader announcements, contrast, zoom/reflow, Hebrew RTL, English LTR, mixed-direction financial values | Frontend + QA |
| File/data | MIME/size/parser limits, malware quarantine, duplicate import, row errors, source locator, correction history | QA + Security |
| AI evaluation | Golden-set accuracy, citations, abstention, adversarial injection, language parity, model/version regression | AI owner + Analyst |
| Performance/reliability | Phase 14 load envelope, p95/p99, DB pool, report/import saturation, queue backlog, provider failure | QA + DevOps |
| DR/restore | PostgreSQL, object versions, keys, ACLs, hashes, report artifacts, observed RPO/RTO | DevOps + Security |

## 16.3 Financial calculation tests

Use independent expected-value fixtures and decimal arithmetic. Include: base/local currency conversions; missing/stale FX; rounding mode at boundary; net assets less liabilities; ownership percentages; duplicate or reversed transactions; commitment minus valid calls; distributions in different currency; valuation effective date; missing values; corrected historical input; and formula-version comparison.

Critical calculations require an independent review by a finance-domain owner. Property-based tests may cover invariants (for example, totals do not double count the same source event), but do not replace reviewed examples.

## 16.4 Authorization test matrix

For each resource class (Family, Party, entity, account, holding, valuation, document, import, extraction, task, report, audit), test:

- permitted role + correct Tenant/Family/resource scope;
- same role with wrong family or Tenant;
- missing, expired, revoked, or suspended grant;
- family member versus operator data;
- external professional with one-document access only;
- collection/search/count/export/download/background-worker access;
- attempted resource-ID substitution and mass assignment;
- policy or membership change between job creation and job execution.

Expected denial must not reveal resource name, financial amount, or existence where policy requires non-enumeration.

## 16.5 File, provider, and AI test corpus

Use synthetic/redacted representative bank, manager, valuation, and meeting-summary files. Cover malformed/corrupt, oversized, macro-enabled, unsupported encoding, duplicate file, missing sheet, negative/ambiguous amount, multiple currencies, injected instructions, and stale report. Never send live customer content to generic CI or an unapproved provider.

Provider tests simulate timeout, 429/Retry-After, 5xx, invalid signature, replay, quota exhaustion, model/schema drift, revoked secret, duplicate callback, and partial completion. Verify explicit failure and safe manual recovery.

## 16.6 Accessibility and UX verification

Automated axe-equivalent checks are necessary but insufficient. Manually test complete keyboard-only journeys, visible focus, screen-reader names/roles/announcements, RTL/LTR switching, mixed Hebrew/Latin/number content, table navigation, charts with text alternatives, error recovery, dialogs, mobile reflow, 200% zoom, and reduced motion. Use approved browsers/screen readers and record findings.

## 16.7 Performance, resilience, and DR

Use the signed-off Phase 14 workload profile. Measure p50/p95/p99 per route, DB queries, CPU/memory, queue age, document bytes, report duration, and cost. Apply provider outage and DB/queue/object-store fault injection in isolated non-production environments. Run restore of a consistent DB + object set and verify hashes, scopes, key access, and report reproducibility.

## 16.8 CI and release gates

**Pull request:** formatting/lint/type checks; unit tests; OpenAPI diff; migration tests; SAST; dependency/license/secret scans; IaC policy; container build/scan.

**Staging:** integration, full authorization matrix, E2E, accessibility, upload and report tests, performance envelope, provider sandbox contract tests.

**Before pilot data:** independent security review/penetration test, Legal/Privacy approval, restore rehearsal, operational runbook, UAT with approved sample set, report sign-off, access review, and AI gate if AI is enabled.

Block release for any unresolved cross-Tenant leak, financial-calculation defect, data-loss issue, Critical vulnerability, or unreviewed report integrity issue. High severity requires a documented exception with accountable approver, compensating control, expiration, and remediation plan.
