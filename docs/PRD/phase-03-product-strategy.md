# Phase 3 — Product Strategy

## Product vision

Build the trusted operational record and workflow layer for family wealth administration: a small professional team can maintain a source-linked, permission-aware view of complex family assets and service work without creating a separate spreadsheet system for every reporting cycle.

## Value proposition

AlphaTech combines:

1. **One multi-asset operational register** across public markets, cash, real estate, pensions/study funds, digital assets, private companies, private credit, buyout/venture funds, and SPV-held positions.
2. **A family-aware access model** that treats legal title, economic interest, and view rights independently.
3. **Evidence-first operations:** source files, valuation dates, analyst review, corrections, approvals, and report snapshots remain traceable.
4. **Human-supervised automation:** controlled extraction assists repetitive document work while people remain accountable for accepted financial facts.
5. **A lean entry path:** start with manual/file intake and a narrow pilot, then add integrations and operator-scale features after real usage is measured.

The distinction is not “AI replaces the Family Office.” The product aims to make the operational record and repeatable process better controlled; investment judgment, legal interpretation, and regulated decisions remain with appropriately qualified people.

## Target segments and jobs-to-be-done

| Segment | Trigger / job | Initial product fit | Not promised |
|---|---|---|---|
| Single Family Office | Consolidate multi-entity wealth after a liquidity event or generational transition | Family structure, holdings, evidence, commitments, reporting | Replacing the bank, accountant, or investment adviser |
| Small Multi-Family Office | Serve several families using shared operational workflows | Tenant/family isolation, templates, assigned relationship managers | Unlimited scale or self-service SaaS in the pilot |
| Virtual Family Office | Offer tiered shared services to smaller households | Potential later service model if legal and operational perimeter is approved | Pooling investors or creating eligibility through software |
| Investment access operator | Organize opportunity information and onboarding evidence | Future workflow capability after distribution/licensing review | Marketplace, fundraising, custody, subscriptions, or money collection by default |

## Positioning and alternatives

The product occupies the operating and evidence layer between households and their existing institutions. Common alternatives include spreadsheets and shared drives, custodian portals, specialist family-office products, fund administrator portals, portfolio accounting systems, and custom consulting tools. The supplied market/product comparison in the prototype is not a verified competitive study. Before making comparative, pricing, or performance claims, conduct current buyer interviews and evidence-based vendor evaluation.

## Strategic principles

- Product-first and reusable, not a bespoke one-client spreadsheet replacement.
- Tenant-ready data boundaries from the beginning, even if the pilot uses one Tenant.
- Modular domain design with explicit ownership; avoid premature microservices.
- Integration-first at the boundary, but do not make integration availability a prerequisite for the first useful workflow.
- Deterministic calculations; AI only for bounded, inspectable assistance.
- Human approval for uncertain or material records and all report publication.
- Auditability and source lineage are product capabilities, not optional compliance add-ons.
- “Document all asset classes” means register them with evidence; it does not imply live connectivity or active asset management.

## Business goals and strategic sequence

### Pilot objectives

1. Validate that operators can establish a family record and maintain representative financial records without re-keying data for each report.
2. Demonstrate isolation between families and users through adversarial access tests.
3. Measure the effort required for file intake, reconciliation, report preparation, and corrections.
4. Determine whether AI extraction improves operator throughput after review effort is counted.
5. Establish the data model, audit, and operating controls needed for a future multi-family service.

### Expansion hypotheses

After a successful pilot, test in sequence: repeated workflows across more families; selected fund/bank connectors; client portal depth; reporting templates; controlled analytics; then SaaS/white-label or investment-access workflows only after commercial and regulatory validation.

## KPI specification

| KPI | Definition | Instrumentation / source | Baseline and pilot target |
|---|---|---|---|
| Pilot adoption | Distinct weeks with at least one completed in-scope workflow by an assigned operator | Workflow events and roster | Baseline and numeric goal approved before pilot |
| Required-field completeness | Required fields with a validated value or explicit missing-data disposition ÷ required fields | Data-quality query by family and asset class | Source initiation document suggests ≥90%; validate field set and denominator at Discovery |
| Reconciliation resolution | Material source-to-ledger discrepancies resolved or explicitly accepted ÷ discrepancies identified | Reconciliation cases | Establish from sample files |
| Report labor reduction | Change in median hands-on operator minutes per approved report against baseline | Time study; exclude machine wait and show both | Agree a meaningful target before pilot |
| Report cycle time | Time from period close/cutoff to approved report publication | Report lifecycle timestamps | Set after workflow sample |
| AI correction rate | Candidate fields edited/rejected ÷ candidate fields reviewed, by criticality and document type | Review events; no raw document in analytics | No universal target; critical-field tolerance and pilot threshold require approval |
| Provenance coverage | Approved material values linked to source/effective date/reviewer ÷ approved material values | Data lineage audit | Target defined with reporting owner |
| Access-control quality | Unauthorized test cases denied and zero cross-family disclosure defects | CI security suite and penetration test | 100% of in-scope negative tests pass; zero open critical isolation defects |
| User confidence | Structured satisfaction score and qualitative issue themes | Post-pilot survey/interviews | Instrument and threshold approved before pilot |

Do not present activity volume alone as product value. Metrics must be segmented by asset class, import path, user role, and confidence where possible, with privacy-preserving aggregation.

## Scope and guardrails

**MVP:** one operator Tenant; deliberately small family cohort; identity/MFA; family/person/entity and separate ownership/access relations; all required asset classes through controlled manual/file capture; private investments and operational events; document vault; tasks; audit; deterministic reports; analyst-reviewed AI only when approved.

**Explicit exclusions:** custody, execution, money transfer, fund/SPV administration, tax calculation, autonomous investment advice, eligibility decisions, unrestricted bank feeds, AI agents, advanced data warehouse, native mobile, billing/self-service onboarding, unvalidated predictive risk/return recommendations.

## Strategy risks and response

- **Overclaiming versus current maturity:** distinguish one-pager vision, mockup, pilot scope, and deployed capability in all customer materials.
- **Scope pressure from broad asset coverage:** support asset registration without claiming specialized servicing, live price coverage, or complete accounting semantics.
- **Automation bias:** show source locations, draft state, confidence and reviewer; track correction burden.
- **Pilot data is not representative:** sample actual redacted documents and household structures before locking schema and thresholds.
- **Regulatory ambiguity:** treat counsel's service-perimeter approval as a launch prerequisite; software does not confer investor status.
