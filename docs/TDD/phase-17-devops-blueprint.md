# Phase 17 — DevOps Architecture and Delivery Blueprint

## 17.1 Deployment topology

Cloud vendor and production region are deliberately unselected. The choice depends on customer data residency, local counsel, provider agreements, service availability, operational skills, cost, and AI processing region.

```mermaid
flowchart TB
  CLIENT[Browser] --> EDGE[DNS / TLS / WAF]
  EDGE --> STATIC[Static Web Assets / CDN]
  STATIC --> APP[Web/API Runtime]
  APP --> DB[(Private Managed PostgreSQL)]
  APP --> STORE[(Private Object Storage)]
  APP --> QUEUE[Managed Queue]
  QUEUE --> WORKER[Isolated Worker Runtime]
  WORKER --> AI[Approved AI API, optional]
  WORKER --> MAIL[Notification Adapter]
  APP --> TELEMETRY[Metrics, traces, redacted logs]
  DB --> SNAP[Encrypted Backup / PITR]
  STORE --> VERSIONS[Object Versioning / Retention]
```

Public edge exposes HTTPS only. Database, queue, and object storage use private service endpoints/network policies where available. Outbound egress is limited to declared providers. Sensitive API responses and downloads are `no-store`; CDN caches only versioned public static content.

## 17.2 Runtime and containerization

Package API and worker as separate immutable images with multi-stage builds, minimal supported base, non-root user, read-only filesystem where feasible, pinned dependencies, SBOM, provenance, and image vulnerability scan. Secrets are injected at runtime by workload identity/secret manager, never baked into the image.

Use managed container/app hosting or a serverless container runtime for pilot. Do not add Kubernetes, service mesh, or sidecars without operational need. Configure CPU/memory/request/file limits, liveness/readiness checks, graceful shutdown, bounded concurrency, and separate API/worker scaling.

## 17.3 Repository, environments, and branching

Use a single GitHub monorepo by default: `apps/web`, `apps/api`, `apps/worker`, `packages/domain`, `packages/adapters`, `migrations`, `infra`, `tests`, and `docs`. Main branch protected, PR review required, CI gates required, CODEOWNERS for security/data/infra, release tags and documented versioning. Production changes never originate from unreviewed work.

Dev, Test/Staging, and Production are separate environments/accounts/projects with distinct identities, databases, keys, queues, buckets, domains, and secrets. Synthetic or approved redacted data only outside Production. Access to Production is JIT, least privilege, time-limited, and audited.

## 17.4 CI/CD pipeline

1. **Pull request validation:** lint, static types, unit/domain tests, migration checks, API/OpenAPI compatibility, secret and dependency scans, SAST, IaC policy, container build, SBOM, artifact signing.
2. **Build once:** produce immutable artifact identified by commit SHA and digest; never rebuild separately for Production.
3. **Deploy development:** automated where safe, with synthetic fixtures and health check.
4. **Promote staging:** deploy same image/digest; execute integration, security, accessibility, performance and UAT suites.
5. **Production approval:** manual gate with change record, risk status, backup freshness, approvals, and release owner.
6. **Progressive deployment:** rolling or canary by capability; readiness/liveness and error budget observed; immediate application rollback path.
7. **Database migration:** expand-compatible schema first; backfill/reconcile; deploy compatible code; contract only after old-version removal and verified rollback/forward-fix plan.

Build/CI credentials are short-lived and scoped. Pipeline output must redact secrets and sensitive metadata.

## 17.5 Infrastructure as Code and configuration

Terraform is the proposed baseline, not an approved vendor-specific design. IaC owns network, identities, compute, DB, queue, object storage, KMS, monitoring, alerts, backups, budgets, and policy. State is remote, encrypted, locked, access-restricted, and audited. Review plan and policy check before apply; separate plan from privileged apply identity.

Application configuration is environment-specific and versioned without secret values. Secret manager holds credentials and key references. Apply rotation and revocation tests. Never embed credentials in client bundles, logs, images, local development defaults, or committed plan files.

## 17.6 Observability and incident readiness

Instrument OpenTelemetry traces with request/job IDs and non-identifying correlation fields. Tenant IDs may be used only in pseudonymous/restricted form with approved retention; never record names, account numbers, holdings, source text, prompts, or exact financial values in telemetry.

Dashboards: service availability/latency/error budget; per-route p95/p99; DB connections/CPU/storage; queue age/dead letters; import/report job states; object growth/egress; auth denials; provider latency/quota; AI correction/cost aggregates; backup freshness; audit write failures.

Alerts require severity, accountable owner, action/runbook, escalation and suppression policy. Audit events are separate from mutable operational logs. Define on-call, severity matrix, customer communications, incident evidence preservation, privacy/security escalation, and post-incident review before pilot.

## 17.7 Backup, disaster recovery, and resilience

Proposed targets remain provisional: RPO ≤ 24h and RTO ≤ 8h. Verify actual provider backup/PITR, multi-zone availability, object version recovery, encryption-key recovery, cross-account separation, and costs. Run a full restore exercise of DB and representative object versions; verify tenant relationships, ACLs, file hashes, report snapshots, and log/audit availability.

No active-active regional failover is recommended for the pilot. Document region outage decision, restore order, DNS/identity dependencies, status communication, and customer approval before selecting region strategy.

## 17.8 Cost engineering and FinOps

Cost is material to a funded MVP. Tag by environment and component; estimate monthly base/peak for frontend/compute, PostgreSQL, object capacity/requests, backup, egress, WAF/security, logs/metrics, AI tokens, and notification vendors. Configure budget and anomaly alerts before provider usage. Establish per-file, per-Tenant, worker concurrency, and model-token quotas. Product/Engineering owner reviews actual cost per family/report/import monthly. Budget cap and escalation thresholds require business approval.

## 17.9 Deployment and readiness gates

Do not deploy real-customer capability until cloud/provider and region are approved; privacy/contract gates pass; secrets and IAM are reviewed; isolation tests pass; backup/restore is proven; monitor/alert/runbooks exist; SLO/RPO/RTO are accepted; deployment rollback is tested; UAT is signed; and open Critical/High risks are resolved or formally accepted.
