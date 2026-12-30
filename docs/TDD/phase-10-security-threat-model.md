# Phase 10 – Security Architecture and Threat Model

## 10.1 Security objectives

Protect confidentiality of family, personal, financial, and legal records; prevent cross-Tenant and cross-family access; preserve integrity and reproducibility of financial records and reports; maintain attributable evidence for sensitive actions; and preserve availability without weakening authorization or data handling when dependencies fail.

Security is a release property. UI filtering, a successful login, database row-level security alone, or encryption at rest alone are not sufficient evidence.

## 10.2 Threat model scope

**Assets:** identity/session tokens; Tenant and Family records; ownership relationships; holdings/valuations/cash-flow events; source files/reports; access grants; AI prompts/results; integration secrets; audit events; backup encryption keys.

**Actors:** family user; external professional; operator/analyst; Tenant administrator; platform support administrator; malicious internet user; compromised identity/vendor; insider; malicious or malformed document.

**Trust boundaries:** user browser ↔ edge/WAF; edge ↔ Web/API; API ↔ PostgreSQL/object storage/queue/audit; worker ↔ AI/notification/financial provider; production ↔ CI/CD and support plane; primary service ↔ backups.

## 10.3 Authentication and session controls

- Use managed OpenID Connect Authorization Code with PKCE; validate issuer, audience, signature, nonce, state, expiry, and key rotation.
- MFA is mandatory for staff/admins and for report/download or other sensitive access as policy determines. Step-up authentication is required for role changes, exports, high-risk sharing, and privileged support.
- Prefer phishing-resistant MFA for privileged users when the provider supports it.
- Use Secure, HttpOnly, SameSite cookies or a reviewed BFF session model; never put bearer tokens in localStorage or URLs.
- Limit session duration and idle time; support session revocation, device/session listing, logout and account disabling.
- Rate limit login and recovery; monitor brute-force and unusual geography/device patterns according to approved privacy policy.
- Local application passwords are not stored unless the identity-provider design is explicitly rejected and a separate credential-security review approves an alternative.

## 10.4 Authorization model

RBAC answers “which actions may this role perform?” ABAC answers “on which Tenant, Family, entity, resource, sensitivity, and validity period?” Every operation evaluates principal, action, resource, scope, status, and policy version. Deny by default.

| Role | Example permitted scope | Sensitive actions requiring additional control |
|---|---|---|
| Platform administrator | Platform configuration and service diagnostics | Customer-content access requires JIT approval, reason, expiry, and audit |
| Tenant administrator | Tenant setup, user/grant management | New admin grant, bulk export, policy change |
| Relationship manager | Assigned Families and service tasks | Report approval/export according to delegation |
| Investment operations | Assigned investment and event records | Material event correction or approval |
| Analyst/reviewer | Assigned imports and source evidence | Approval may require separate reviewer |
| Family principal/member | Explicitly shared resources in Family | Financial approval only if specifically delegated |
| External professional | Exact document/resource grant and expiry | No inherited family-wide access |

Check policy on collection filters, counts, detail, search, exports, notifications, report snapshots, background jobs, object upload/download, and support tools. Do not rely on obscurity, role names alone, or client-supplied tenant/family IDs.

## 10.5 Data and application protection

- TLS 1.2+ externally and encrypted internal channels where supported.
- Managed encryption at rest for database, queue, object storage, logs, backups, and snapshots; KMS key separation and rotation.
- Field encryption/tokenization for government/account identifiers if collection is approved.
- Managed secret storage, workload identity, least privilege, rotation, and audited access.
- Strict request schemas and size limits; parameterized SQL; output encoding; CSP/security headers; CORS allowlist; CSRF for cookie sessions; safe redirect rules.
- Upload quarantine, MIME/content validation, malware scanning, decompression/page/resource limits; never execute spreadsheet macros.
- Outbound egress allowlist and SSRF controls for provider connectors.
- Per-user, per-Tenant, and endpoint rate/quotas; separate worker concurrency and queue backpressure.
- Dependency/image/IaC scanning, patch SLAs, code review, SAST, and secure build provenance.

## 10.6 Audit architecture

Audit events include login outcomes, role/grant changes, privileged support, sensitive reads/downloads, exports, imports, AI extraction/edit/review/approval, material record changes, report generation/approval/delivery, and security configuration changes.

Each event carries event ID, UTC time, actor (or explicit anonymous/unknown), Tenant scope where known, action, resource type/ID, request/job ID, source, outcome, and minimal before/after hashes or references. Do not duplicate raw document content, credentials, or unnecessary personal data into audit.

Use a distinct append-only store or append-only database permissions and protected export/retention. Application principals may insert but not update/delete historical events. Protect audit integrity using managed immutable retention/WORM or equivalent control if available; monitor gaps, clock drift, write failure, and suspicious access. Retention period must be legally approved.

## 10.7 STRIDE threat register

| STRIDE | Threat scenario | Primary controls | Residual risk / verification |
|---|---|---|---|
| Spoofing | Stolen password/session, forged webhook or look-alike sender convinces family user | OIDC/MFA, secure cookies, rate limit, signed callback, verified sending domain, step-up | Phishing/device compromise remains; test session theft/revocation and callback replay |
| Tampering | User changes import values, queued job, ownership, or published report | Strict schema, source hashes/locations, version checks, transaction, immutable approved snapshot, audit | Incorrect source can still be approved; test tamper and reviewer correction |
| Repudiation | Actor denies data change, report approval, or document download | Append-only actor/time/result/request evidence, reliable time sync, identity events | Provider or log retention dependency; verify completeness across async lifecycle |
| Information disclosure | IDOR, cross-family search, object URL leak, cache mis-key, over-privileged support | Central policy + RLS, composite Tenant FKs, private storage, short URL, no restricted shared cache, JIT support | Authorization logic/configuration defect; run negative tests and penetration exercise |
| Denial of service | Large file, OCR loop, API flood, expensive reports or provider quota exhaustion | WAF, bounds, per-scope quota, worker isolation, timeout, circuit breaker, budget alarms | Regional/vendor outage and unpredictable demand; test load and dependency failure |
| Elevation of privilege | Mass assignment, role confusion, grant self-escalation, stale support access | Allowlist writes, SoD, dual control for high-risk actions, JIT/expiry, access reviews | Admin collusion/policy defect; test escalation paths and audit alerting |

## 10.8 OWASP/API threat mitigations

Address broken access control, cryptographic failures, injection, insecure design, misconfiguration, vulnerable components, authentication failure, integrity failures, logging/monitoring gaps, and SSRF through threat-linked design reviews and tests. API-specific controls include object-level authorization on every identifier, bounded pagination/filtering, safe error schemas, rate limiting, content-type validation, request-size controls, replay protection, and no secret-bearing responses.

## 10.9 Security test and residual-risk gate

Before any real customer data: threat-model review; authorization matrix tests for every endpoint/resource; cross-Tenant/family tests for search, counts, exports, jobs, reports, and storage; MFA/session/revocation tests; upload and webhook abuse cases; dependency/IaC/container scans; backup access review; log redaction test; and independent penetration testing of exposed APIs/UI/configuration.

Critical findings block launch. High findings require remediation or a written, time-limited, owner-approved risk acceptance with compensating controls. Residual risks feed Phase 13 and the operational runbooks.
