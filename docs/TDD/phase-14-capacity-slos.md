# Phase 14 – Scalability, Performance, and Capacity Plan

All figures below are preliminary pilot-planning assumptions from the MVP proposal, not measured production capacity, an SLA, or a customer commitment. Re-baseline with actual file samples and approved retention.

## 14.1 Planning envelope

| Dimension | Provisional envelope | Sizing implication |
|---|---:|---|
| Operator tenants | 1 | Tenant isolation still enforced as if multiple tenants exist |
| Pilot families | Up to 10 | Family-scoped queries and report generation |
| Named users | Up to 100 | Managed OIDC and user/grant lifecycle |
| Concurrent sessions | Up to 20 | Stateless web/API replicas, pooled DB connections |
| Structured rows | Up to 100,000 holdings, valuations, and event rows in year one | Relational indexing and bounded reports |
| Documents | Up to 250 GB/year | Object-storage lifecycle, egress and backup budget |
| Import input | Up to 5,000 rows or 50 MB/file | Upload limits, parser memory/time cap, queue worker |
| Standard report | One family/reporting period at a time initially | Snapshot and worker isolation; benchmark before scale |

If actual pilot data exceeds these values materially, adjust design and estimates before rollout. These assumptions do not establish a maximum supported production tenant count.

## 14.2 Proposed service-level objectives

| Service indicator | Proposed target | Measurement definition |
|---|---|---|
| Monthly core Web/API availability | 99.5% | Successful authenticated synthetic checks; maintenance/upstream exclusions explicitly defined |
| Common scoped read latency | p95 ≤ 500 ms | Server duration, by route class, excluding browser/network |
| Ordinary write latency | p95 ≤ 1 s | Synchronous validation/DB commit, excluding asynchronous work |
| Standard family report | ≤ 2 minutes | Accepted job to artifact ready; report size/workload fixed in benchmark |
| Import state visibility | ≤ 10 seconds | Durable state change to visible API status |
| Server 5xx ratio | <1% monthly | Denominator excludes validation/authentication client errors |

Before adoption, approve SLI query, maintenance window, upstream exclusions, reporting cadence, error-budget policy, and customer communication. Do not market the targets as an SLA without business/legal authorization.

## 14.3 Scaling topology

Web and API are stateless and horizontally scalable behind a managed load balancer. Background workers scale separately from web requests using queue age/depth, CPU, and concurrency. The database is a managed PostgreSQL service sized from benchmark and connection budget; scale vertically first, then evaluate read replicas for non-authoritative reporting. Object storage absorbs document volume; lifecycle and retention drive cost.

Start with one approved data region and managed multi-zone services if available. No active-active multi-region architecture is proposed for the MVP. Regional recovery is backup/restore until availability and budget requirements justify a more complex failover posture.

## 14.4 Database and cache strategy

- Index tenant/family filters, lifecycle status, as-of timestamps, report period, event foreign keys, and idempotency/source identifiers.
- Require cursor pagination and bounded time ranges for high-volume lists/audit search.
- Use connection pooling with maximum aggregate connections across API and workers.
- Apply query and statement timeouts; instrument slow queries without logging bound restricted values.
- Avoid shared cache for family-level data initially. CDN is only for static public assets.
- If caching is later introduced, cache keys include tenant, family, authorization policy version, record version, and locale where applicable; revocation invalidates access immediately.
- No Redis, sharding, or partitioning before evidence. Consider time-partitioning audit/events only after measured volume and retention query patterns.

## 14.5 Asynchronous processing and backpressure

Import, scanning, AI, PDF generation, and notifications run asynchronously with durable queue, idempotency key, retry schedule, maximum attempts, dead-letter path, and operator-visible state. Bound per-Tenant concurrency to prevent noisy-neighbor impact. Reject or pause oversized jobs before memory exhaustion. Apply provider quotas and budget guards. A queue is not the source of truth for approved financial records; PostgreSQL holds state and outbox.

## 14.6 Bottlenecks and capacity triggers

Likely bottlenecks: PDF parsing/OCR CPU and memory; report joins and PDF rendering; large audit searches; FX recalculation; database connection saturation; object storage egress; AI latency and quota; single-region dependencies.

Initial review triggers (to be calibrated): sustained p95 breach for 15 minutes; database CPU or storage >70%; queue oldest-message age >5 minutes; error budget burn; document growth >2× monthly planning; a single Tenant exceeding worker quota; or report generation above target at envelope scale. A trigger initiates measurement and plan review, not automatic expensive scale-out.

## 14.7 Load-test model

Use synthetic families with varied asset classes, currencies, relationships, histories, documents, and ACLs. Exercise concurrent scoped reads, holdings edits, import submission/review, approval transactions, report generation, audit queries, and provider delays. Verify p95/p99, DB pool saturation, queue age, memory/CPU, duplicate rates, and no cross-family leakage. Include cold start and failure/recovery cases.

## 14.8 Availability and recovery

Proposed RPO ≤24h and RTO ≤8h remain provisional. Availability of identity and storage must be considered separately from API health. Document service dependency map, recovery owner, recovery sequence, data integrity checks, status communication, and customer support process. Verify restore against actual database and object-store versions before customer launch.
