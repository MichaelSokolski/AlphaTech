# Phase 1 — Product Understanding

## 1. Product statement

AlphaTech Family Office is a secure wealth-operations platform for Family Office operators. It creates a permission-aware, source-linked record of families, people, legal entities, accounts, portfolios, assets, private-market obligations, documents, work items, and approved reports. Its purpose is to reduce manual consolidation and improve traceability—not to replace custodians, fund administrators, accounting systems, investment professionals, or regulated financial services.

## 2. Problem and opportunity

Families with material wealth commonly hold assets across multiple banks, brokers, fund managers, trusts, companies, partnerships, real estate, and jurisdictions. Information arrives as statements, notices, spreadsheets, emails, meeting notes, and PDFs with different structures and reporting dates. Small operating teams must normalize these sources manually, reconcile conflicting values, explain stale or missing information, and distribute reports without exposing information to the wrong household member.

The operational consequences are:

1. Repeated manual collection and re-keying of the same information.
2. No single, time-aligned view of holdings, liabilities, capital commitments, liquidity, and evidence.
3. Weak provenance: an operator may be unable to explain which source, date, transformation, or reviewer produced a figure.
4. Complex legal and beneficial ownership is confused with visibility rights.
5. Sensitive documents and reports move through channels whose access and retention are difficult to control.
6. Expensive integrations can delay value and still fail to cover private or manually reported assets.

The product opportunity is a reusable operating layer that accepts manual and file-based data first, preserves its lineage, then adds selected integrations after real workflow and vendor feasibility are known.

## 3. Product context and system boundary

The platform serves a licensed or otherwise appropriately governed Family Office operation. It may support a single-family office, a multi-family operator, or a later virtual-family-office service, but the pilot tenancy and customer cohort are not yet approved.

**Inside the proposed product boundary:** workflow and records; scoped access; source-document vault; validated imports; deterministic calculations; operational tasks; report drafting, review, approval, and secure access; optional AI-assisted extraction under human review.

**Outside the product boundary:** custody and money movement; execution of trades; fund or SPV administration; tax or legal advice; autonomous investment advice; automated determination of investor eligibility; authoritative bank records; replacement of an investment committee or licensed professional.

## 4. Users and permissions intent

| Persona | Primary goals | Typical capabilities | Main risk to control |
|---|---|---|---|
| Platform administrator | Maintain platform configuration and diagnose service health | Manage platform-level settings; time-bounded support access | Privileged access must not imply routine client-content access |
| Tenant / FO administrator | Configure an operator and manage its client cohort | Create families, invite users, assign roles, configure workflows | Accidental over-grant or cross-family visibility |
| Relationship manager | Coordinate ongoing family service | View assigned families, tasks, approved reports, meeting context | Oversharing across assigned families |
| Investment operations | Maintain investment records and operational events | Update holdings, calls, distributions, valuations, evidence | Duplicate or misclassified financial events |
| Analyst / data reviewer | Normalize, reconcile, correct, and approve source data | Review import drafts and their source locations; approve within delegated scope | Unreviewed extraction becoming authoritative |
| Family principal | View household-level information and complete approved actions | Read permitted reports, holdings, and documents; approve where authorized | Seeing another person's restricted information |
| Family member / delegate | Access explicitly shared parts of a family record | Restricted read/action scope by resource and validity period | Access being inferred from kinship or ownership |
| External professional | Review specific evidence for a defined engagement | Time-limited access to selected documents or records | Persistent or transitive access beyond engagement |

Role names are not a complete authorization policy. The final model combines roles with tenant, family, entity, resource, action, sensitivity, and validity attributes. A family relationship or ownership percentage never automatically grants system access.

## 5. Primary user problems and jobs

- **As an operator,** I need to answer “what is recorded for this family, as of when, and from which source?” without rebuilding an ad-hoc spreadsheet.
- **As an analyst,** I need to transform an unfamiliar statement into reviewable candidate records while retaining a direct path back to source evidence.
- **As investment operations,** I need to distinguish commitments, paid calls, distributions, and valuations so the remaining obligation and cash planning are reproducible.
- **As a family principal,** I need a current, understandable view of information explicitly shared with me without seeing team-only working material.
- **As a tenant administrator,** I need to grant and revoke access with evidence of who approved the change.

## 6. Core use cases

1. **Establish a family workspace:** create a family/client; add natural persons and legal entities; record relationship and effective dates; set base currency; assign users and narrowly scoped grants.
2. **Register a complete wealth picture:** record accounts, portfolios, assets, holdings, liabilities, local currency, source, as-of date, and review status. Support public securities, cash, pension/study funds, real estate, digital assets, private-company interests, funds, and SPV-held assets as records.
3. **Maintain alternative investments:** record fund/product, manager, vintage/strategy, investor interest, commitment, capital calls, distributions, NAV/valuation, due dates, and evidence. This is an operational register, not fund administration.
4. **Ingest and reconcile information:** upload a supported file, map or extract candidate values, identify duplicates and mismatches, correct fields, and approve them before the operational model changes.
5. **Manage service work:** assign tasks, due dates, approval steps, and reminders; retain status history and links to the affected family or record.
6. **Prepare and deliver reporting:** calculate from approved records at a defined cutoff, show source/freshness and missing information, route a draft to a reviewer, publish an immutable approved version, and provide family access using current authorization and MFA.
7. **Measure human work before automation:** capture time, correction, and exception metrics for the operator and analyst so future automation targets real recurring work.

## 7. Functional capability map

| Capability | Product responsibility | Key invariant |
|---|---|---|
| Identity and access | Authenticate users and decide every access request | Deny by default; server-side policy applies at every data boundary |
| Family and party registry | Represent families, people, legal entities, relationships | Legal ownership, economic entitlement, family relationship, and access are separate |
| Asset and portfolio register | Represent account/portfolio/asset/holding/valuation/liability | Currency, source, effective/as-of time, and review status are explicit |
| Alternative-investment operations | Track commitments and cash-flow events | No implied custody, execution, or fund administration |
| Document vault | Store versioned evidence and scoped relationships | Binary objects are private; every retrieval re-checks authorization |
| Import/reconciliation | Convert source files into reviewable candidates | Import/AI output is never authoritative before explicit human approval |
| Calculation/reporting | Produce reproducible totals and approved snapshots | Money uses decimal arithmetic and versioned deterministic formulas |
| Tasks/audit | Coordinate work and evidence meaningful changes | Audit history is distinct from mutable operational logs |

## 8. Domain vocabulary

- **Tenant:** the operating Family Office/customer boundary on the shared platform.
- **Family / Client:** the household or client workspace served by a Tenant.
- **Party:** an individual, legal entity, or family participating in ownership or a relationship.
- **Legal ownership:** a legally documented relationship between parties or an asset.
- **Economic entitlement / beneficial ownership:** an economic interest, which may differ from legal title.
- **Access grant:** an explicit authorization for a user to perform an action on a scoped resource during a validity period.
- **Asset:** a financial or non-financial holding represented in the register.
- **Holding:** an ownership/exposure position in an asset, potentially through an account or portfolio.
- **Valuation / NAV:** a dated value from a source or method; it is not necessarily a live market price.
- **Commitment / capital call / distribution:** the committed amount, a request to fund some amount, and a return of value respectively; each has its own lifecycle and evidence.
- **Source record:** an immutable original file or externally received payload and its provenance metadata.
- **Extraction:** a parser/AI-generated candidate that is quarantined pending review.
- **Approved snapshot:** a reproducible report input set at a specific cutoff and calculation version.

## 9. Product quality attributes

Security isolation and auditability are first-order requirements. Financial data must retain precision, currency, source, and as-of semantics. The service must support Hebrew/English and RTL/LTR web presentation. It must degrade to manual processing when AI or notification vendors fail. Reports must indicate freshness, estimates, and missing data rather than imply completeness. The interfaces must be usable by operators with mixed technical proficiency and accessible by keyboard and assistive technology.

## 10. Assumptions and non-claims

The initiation document recommends approximately 14–18 weeks to a pilot, with a smaller scope possibly delivered sooner; these are planning estimates, not commitments. The investor one-pager describes a broader vision including risk analytics and private-market forecasting. The mockup demonstrates screens and illustrative values but is not a production application, data source, calculation validation, security control, or integration. The launch jurisdiction, pilot family, selected cloud region, and regulated service perimeter remain open.
