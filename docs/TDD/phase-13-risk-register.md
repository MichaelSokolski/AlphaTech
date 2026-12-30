# Phase 13 — Architecture Risk Register

Ratings are preliminary planning assessments, not measured incident probabilities. Owners and acceptance thresholds must be assigned at Discovery. “Pilot” does not reduce the severity of a confidentiality or financial-integrity failure.

## 13.1 Register

| ID | Risk / scenario | Likelihood | Impact | Affected components | Mitigation and verification | Residual risk / owner |
|---|---|---|---|---|---|---|
| R-01 | Cross-Tenant or cross-family disclosure through IDOR, search, report, export, storage, cache, or async job | Medium | Critical | API, RLS, workers, object store, reports | Central policy, composite tenant keys, RLS, private objects, no shared restricted cache, negative authorization matrix, penetration testing | Logic/configuration defect remains; Security + Backend |
| R-02 | Stale, incomplete, duplicate, or misclassified source data produces a misleading wealth report | High | High | Imports, portfolio, FX, calculations, reporting | Provenance, as-of freshness, missing-data state, reconciliation, deterministic formula/version, human approval, UAT with redacted representative files | Source owner may be wrong; FO Operations + Product |
| R-03 | AI extraction hallucination or prompt injection is accepted as a fact | Medium | High | AI adapter, worker, review UI, calculations | Quarantine, strict schema, source locator, no autonomous write, analyst review, adversarial corpus, provider off switch, manual fallback | Human reviewer error and model variation; AI owner + Analyst |
| R-04 | Regulatory activity exceeds software-recordkeeping boundary without proper controls | Medium | Critical | Product scope, onboarding, investment access, messaging | Legal perimeter gate, role-authorized human decisions, feature flags, disclosures, no execution/money movement | Law and business model may evolve; Business sponsor + Counsel |
| R-05 | Privacy obligations or controller/processor roles are misidentified | Medium | High | Data flows, contracts, retention, vendors | Data map, counsel review, DPA, rights workflow, subprocessor/transfer review, named owner | Jurisdiction/customer specifics change; Privacy lead |
| R-06 | Compromised staff identity or support misuse enables broad data access | Medium | High | IdP, admin, support tools | MFA/step-up, least privilege, JIT support, approval/reason/expiry, audit, regular access review | Insider collusion/phishing; Security + Tenant admin |
| R-07 | Database or object-store failure causes loss or prolonged unavailability | Low | High | PostgreSQL, object storage, KMS, backup | Multi-zone managed service where chosen, encrypted backups/PITR, object versioning, combined restore drills, documented RPO/RTO | Region-wide and key-provider outage; DevOps |
| R-08 | AI, identity, notification, or queue vendor outage blocks workflows | Medium | Medium | External adapters and workers | Manual fallback, durable queue, timeout, circuit breaker, bounded retries, vendor exit plan | Delayed reporting/provider lock-in; Engineering |
| R-09 | Unexpected document volume, expensive parsing, or AI usage causes cost/queue exhaustion | Medium | Medium | Object storage, OCR/AI workers, egress | File/page/token limits, per-Tenant quotas, budget alerts, concurrency caps, cost-per-job metric | Usage and provider pricing vary; FinOps owner |
| R-10 | Restricted data leaks in logs, analytics, notifications, or browser persistence | Medium | High | Telemetry, messaging, Web client | Field allowlist, redaction tests, generic notices, no localStorage, no sensitive CDN cache, telemetry review | Endpoint compromise or configuration drift; Security |
| R-11 | Mockup/one-pager claims are mistaken for validated, live capability | Medium | High | Product, reports, sales/demo environments | Label illustrative data, version claims, disable unvalidated analytics, separate MVP capability matrix from vision, approval of public claims | Human misrepresentation; Product + Business |
| R-12 | Tenant model/ownership schema cannot represent actual trust/legal structures | Medium | High | Party/ownership, permissions, migration | Sample structures, dated relation model, legal review, model validation workshop, migration plan | Unusual trust/jurisdiction cases; Data owner |
| R-13 | Performance degrades from unbounded report joins, audit history, or import workload | Medium | Medium | API, PostgreSQL, workers | Query budgets, cursor paging, indexes, query plans, separate workers, load test, trigger-based review | Growth beyond planning envelope; Engineering |
| R-14 | Report snapshot cannot be reproduced after data/formula changes | Low | High | Calculation, FX, report artifacts | Pin input versions, cutoff, formula and FX, immutable artifact, reproducibility tests | Missing historical reference data; Reporting owner |

## 13.2 Failure hypotheses and expected behavior

| Failure | Expected system response | Validation |
|---|---|---|
| Identity provider unavailable | Deny new authentication; do not bypass MFA; existing session obeys configured lifetime | Dependency outage test |
| Authorization database/policy unavailable | Fail closed on sensitive reads/writes | Fault injection and deny-path test |
| Database unavailable | Explicit errors, no partial write, queue pauses safely | Transaction rollback / recovery test |
| AI provider unavailable | Preserve source and draft state; route to manual process | Adapter timeout/quota tests |
| Notification provider unavailable | Queue generic notice retry; maintain authenticated report access | Outbox and duplicate-send test |
| Queue poison message | Dead-letter, alert, preserve payload under approved retention, operator runbook | Poison-message integration test |
| Object storage unavailable | Do not serve from unprotected copy; show unavailable state | Storage fault test |
| FX/source conflict | Hold report or require explicit exception per approved policy | Reconciliation boundary test |
| Backup restore fails | Block live-data readiness until corrective restore is verified | Scheduled restore exercise |

## 13.3 Resilience and chaos hypotheses

In non-production, test identity, DB, queue, AI and object-store timeouts; worker crash after external call; duplicate message delivery; expired credentials; large files; slow report queries; and partial restore. Verify no cross-Tenant leakage, no duplicate monetary event, clear user status, alert ownership, and recovery without manual data mutation.

## 13.4 Risk governance

Each risk must have an accountable owner, action, due date, evidence, residual rating, acceptance authority, expiration/review date, and link to threat/test/runbook. Reassess at design gate, before UAT, before pilot data, after a material incident, and whenever a feature/vendor/jurisdiction changes.
