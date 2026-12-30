# Phase 7 — System Architecture

## 7.1 Architecture decision record

**Decision proposed:** deploy a modular monolith for the pilot, with a web/API application and a separately scaled asynchronous worker, backed by PostgreSQL, private object storage, and a managed queue. Use clean/hexagonal boundaries around domain logic and vendor adapters.

**Context:** the domain has highly related transactions (family scope, holdings, commitments, approvals, audit, and report snapshots); the planned core team is small; early load estimates are modest; the MVP prioritizes correctness and iteration over independent deployment.

**Why not microservices:** distributed transactions and eventual consistency would complicate approvals, tenant isolation, report cutoffs, and audit evidence before independent scaling or team ownership exists. Microservices increase deployment, tracing, identity, network, and on-call costs. Extract a module only after measured load or independent availability/ownership requirements justify the operational boundary.

**Why not an unstructured monolith:** explicit modules, private interfaces, dependency direction, and ownership tests reduce cross-domain coupling and make later extraction feasible.

## 7.2 Logical topology and trust boundaries

```mermaid
flowchart LR
  USER[FO staff / family users] -->|OIDC + MFA, HTTPS| EDGE[DNS / WAF / TLS edge]
  EDGE --> WEB[Responsive Next.js web app]
  WEB -->|REST JSON /api/v1| APP[FastAPI modular application]
  APP --> POLICY[Central authorization policy]
  APP --> DB[(PostgreSQL OLTP)]
  APP --> OBJECT[(Private versioned object storage)]
  APP --> OUTBOX[Transactional outbox]
  OUTBOX --> QUEUE[Managed queue]
  QUEUE --> WORKER[Isolated worker pool]
  WORKER --> AI[Approved AI endpoint, optional]
  WORKER --> NOTIFY[Email / notification provider]
  APP --> AUDIT[Append-only audit sink]
  DB --> BACKUP[Encrypted backup / PITR]
```

Trust boundaries exist between user device and edge, edge and application, application and data services, worker and external providers, and production service and backup/operations identities. Every boundary carrying restricted data requires authenticated identity, minimized payload, TLS, explicit authorization, and auditable configuration.

## 7.3 Component responsibilities

| Component | Responsibility | Must not do |
|---|---|---|
| Web client | Render approved UX, collect user intent, present validation/status/source data | Enforce security only by hiding controls; store client financial data persistently in browser |
| Identity adapter | OIDC callback/session lifecycle, claim normalization, MFA assurance | Treat provider group claims as complete resource authorization |
| API/use cases | Validate identity/scope; orchestrate domain transaction and policy checks | Accept client-supplied tenant as authority |
| Family/party module | Family, person, legal entity, ownership/relationship history | Derive access rights from kinship or ownership |
| Portfolio module | Accounts, assets, holdings, liabilities, valuations, FX | Treat estimates as live prices or hide stale data |
| Alternatives module | Funds/products, commitments, calls, distributions, NAV events | Execute subscriptions, custody, payments, or fund accounting |
| Import module | Source artifact, parsing, extraction draft, reconciliation and approval state | Write AI/parser suggestions directly to authoritative records |
| Document module | Metadata, classification, versions, links, access mediation | Expose public object paths |
| Calculation/report module | Versioned deterministic formulas and reproducible snapshots | Let LLM output determine numeric facts |
| Workflow module | Task state, assignee, due date, approval steps | Make UI status equivalent to financial approval |
| Audit module | Append-only business/security evidence | Permit application code to rewrite historical events |
| Worker | Idempotent import, scan, report, and notification jobs | Bypass current authorization or use stale unscoped messages |

## 7.4 Technology choices and alternatives

- **Frontend — Next.js + TypeScript:** route-level web application, responsive layout, strict types, and fit with the HTML prototype. Use server-rendered shells only for non-sensitive assets; authenticated wealth data is fetched after session/policy checks and marked non-cacheable. Alternative: React/Vite SPA if hosting constraints or team skills strongly favor it.
- **Backend — Python + FastAPI:** typed request/response schemas, generated OpenAPI, mature data/file tooling, and isolated AI adapters. Domain calculations remain ordinary deterministic Python/decimal or equivalent tested code. Alternative: NestJS if the team has materially stronger TypeScript backend expertise; do not run two backend stacks in the pilot.
- **Relational store — PostgreSQL:** joins, foreign keys, RLS, constraints, and ACID transactions match ownership and authorization data. Alternative document DB is rejected for the transactional core; use object storage for documents.
- **Identity — managed OIDC provider with MFA:** avoids custom password, recovery, and phishing-resistant-auth implementation. Provider and hosting region remain unselected.
- **Object storage and queue — managed cloud primitives:** private/versioned evidence and durable asynchronous jobs without storing large binary files or blocking web requests.
- **Runtime:** managed container/app runtime or serverless container for pilot; no Kubernetes until deployment scale/operational autonomy justify it.

## 7.5 Module/package structure and dependency rules

```text
apps/
  web/                 # Next.js routes, feature views, design-system components
  api/                 # FastAPI composition root, middleware, versioned routers
  worker/              # queue consumers and scheduled jobs
packages/
  domain/              # entities, value objects, policies, calculation contracts
  application/         # use cases, transaction boundaries, ports
  adapters/            # PostgreSQL, object storage, OIDC, AI, notifications
  contracts/           # OpenAPI schemas, event schemas, shared constants
  migrations/          # versioned SQL migrations
tests/
  unit/ integration/ contract/ e2e/ security/ performance/ ai-eval/
docs/
  PRD/ TDD/ Delivery-Guide/
```

The domain package cannot import cloud SDKs, web framework objects, or provider-specific AI types. Adapters implement declared ports and are injected at the composition root. Keep repositories only where they isolate a domain query/write boundary. Avoid event sourcing and generic workflow frameworks in the pilot.

## 7.6 API and session design

Use REST JSON under `/api/v1`. OIDC Authorization Code + PKCE creates an application session using secure, HttpOnly, SameSite cookies or an approved BFF pattern; do not persist bearer credentials in localStorage. CSRF protections are required for cookie-authenticated mutations. Validate issuer, audience, signature, nonce, state, expiry, and MFA assurance; support session revocation and logout.

Conventions: UUID identifiers; UTC RFC 3339 timestamps; ISO 4217 currency; decimal money serialized as a string; explicit `as_of`, `effective_at`, `source_id`, `review_status`; cursor pagination; strict sort/filter allowlists; correlation ID; idempotency key on retryable create/approve operations. Errors use stable machine code, safe text, field details, and request ID, never stack trace or restricted values. Use 401 for unauthenticated, policy-safe 403/404 for inaccessible resources, 409 for conflicting state, 422 for invalid input, 429 with Retry-After, and 5xx for server faults.

Key use-case endpoints:

| Endpoint | Action | Side effect / rule |
|---|---|---|
| `POST /api/v1/families` | Create family draft | Tenant scope derived from session; audit creation |
| `POST /api/v1/families/{id}/grants` | Create scoped access grant | Admin policy and separation-of-duty checks |
| `POST /api/v1/imports` | Begin import and receive upload/job reference | Idempotency; quarantine; no authoritative writes |
| `GET /api/v1/imports/{id}/review` | Fetch review candidates | Family-scoped; each source coordinate is permission checked |
| `POST /api/v1/imports/{id}/approve` | Approve reviewed candidates | Revalidate source/version and current policy; atomic write plus outbox |
| `POST /api/v1/reports` | Create report draft | Snapshot cutoff and calculation version recorded |
| `POST /api/v1/reports/{id}/approve` | Publish an approved report version | Authorized reviewer; immutable artifact; recipients revalidated |
| `GET /api/v1/documents/{id}/download` | Obtain/download protected content | Re-check scope; short-lived URL; audit view/download |

Breaking API changes require `/v2` or a compatibility migration with deprecation period. OpenAPI is versioned and checked in CI.

## 7.7 Data flow, transactions, and eventing

Interactive mutation: authenticate → derive principal/Tenant → authorize action and resource scope → validate body and state transition → open transaction → write domain record and audit/outbox → commit → return resource version.

Asynchronous flow: outbox dispatcher publishes a versioned event with event ID, tenant/family scope, aggregate ID/version, and correlation ID. Worker verifies schema, idempotency, and current authorization context before work. Processing state is durable; retries are bounded, exponential with jitter, and only for transient failures; poison messages go to a dead-letter queue with an operator runbook.

The outbox table is written atomically with the business record. Do not promise exactly-once delivery; implement at-least-once delivery with deduplication. Use synchronous DB transactions for financial state, grants, approvals, and report snapshot metadata. External provider calls never participate in a database transaction.

## 7.8 Failure and consistency design

- DB or authorization store unavailable: fail closed; do not fall back to stale authorization cache.
- AI unavailable/quota exceeded: preserve source and allow manual review.
- Notification vendor unavailable: keep report available to authenticated portal users; queue a generic notification retry.
- Object store unavailable: make document/report access unavailable, never substitute a public location.
- Queue lag: expose job age and backpressure; interactive CRUD remains available if safe.
- Retries: only idempotent transient calls; no retry for validation, authorization, conflicts, or permanent vendor errors.
- Caches: CDN only for static public assets; no shared restricted-record cache in MVP. If later added, scope key and authorization version are mandatory.
- Strong consistency: access control, financial records, and approvals. Eventual consistency: non-authoritative analytics and background job status only, with freshness shown.

## 7.9 Mobile, offline, and distribution

No native mobile app or app-store release pipeline is in MVP. Responsive Web covers desktop, tablet, and phone. No offline writes or local financial-data persistence; a future mobile client must reuse the same versioned API and server policy.

## 7.10 Recovery objectives (provisional)

Planning target only: RPO ≤ 24 hours and RTO ≤ 8 hours for the MVP. These are not approved SLOs or vendor commitments. Validate backup/PITR, object version recovery, encryption keys, regional outage procedures, and staffing through a restore exercise before customer data is accepted.
