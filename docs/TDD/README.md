# Technical Design Document (TDD)

**Stage 2 scope:** translate the proposed product scope into architecture, data, integration, security, privacy, compliance, risk, performance, AI, testing, and delivery designs. Provider-specific choices and numerical targets remain proposals until approved by business, legal, privacy, security, and engineering owners.

## Phase deliverables

| Phase | Artifact |
|---|---|
| 7 — System Architecture | [Architecture and component design](phase-07-system-architecture.md) |
| 8 — Data Model | [Schema and lifecycle design](phase-08-data-model.md) · [Interactive ERD](../../datamodel.html) |
| 9 — Integrations & Analytics | [Adapter contracts, flows, and instrumentation](phase-09-integrations-analytics.md) |
| 10 — Security & Threat Modeling | [Security controls and STRIDE model](phase-10-security-threat-model.md) |
| 11 — Data Governance & Privacy | [Classification, retention, privacy, and AI data handling](phase-11-data-governance.md) |
| 12 — Compliance | [Applicability register and approval gates](phase-12-compliance.md) |
| 13 — Risk Analysis | [Risk register and resilience hypotheses](phase-13-risk-register.md) |
| 14 — Scalability & Capacity | [Planning envelope and proposed SLOs](phase-14-capacity-slos.md) |
| 15 — AI/ML Lifecycle | [Model, prompt, evaluation, monitoring, and rollback](phase-15-ai-lifecycle.md) |
| 16 — Testing Strategy | [Verification matrix and release gates](phase-16-testing-strategy.md) |
| 17 — DevOps Architecture | [Deployment, CI/CD, observability, and recovery blueprint](phase-17-devops-blueprint.md) |

## Architecture baseline

The recommended pilot baseline is a modular monolith, PostgreSQL, private object storage, a durable background queue, managed OIDC/MFA, and a responsive web application. AI and notifications are optional adapters. There is no approved cloud vendor, region, AI provider, retention schedule, cost envelope, RPO/RTO, regulated perimeter, or external connector.

## Gate before implementation

Do not use real client data, select a production data region, or treat a provisional SLO/control as contractual until the Stage 2 decision log is approved. At minimum confirm: D-01–D-11 in the PRD; cloud/vendor and transfer assessment; retention and controller/processor roles; approved provider terms; SLO/RPO/RTO; legal perimeter; test evidence; and named control owners.

## Reading the documents

Open the generated `.html` version of any document for the styled browser view, or read the Markdown source directly. From the repository root, run `python3 docs/build_html.py` to regenerate the HTML pages after editing Markdown. The generator uses only the Python standard library.
