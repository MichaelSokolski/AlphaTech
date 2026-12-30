# Phase 2 – Clarifying Questions and Decision Register

This phase is a formal decision gate. Proposed defaults are planning recommendations only. Product, business, legal, privacy, and technology owners must answer or explicitly defer each decision before the affected design is treated as approved.

## Decision register

| ID | Decision required | Recommended default | Why it matters | Owner / required evidence | Status |
|---|---|---|---|---|---|
| D-01 | Which operator and families constitute the pilot? Single FO or multi-family cohort? | One operating Tenant and a small, named family cohort selected during Discovery | Determines access matrix, data migration, onboarding, staffing, and test fixtures | Business sponsor; signed cohort and representative user availability | Open |
| D-02 | Is the family experience an interactive portal, secure PDF-first service, or both? | Responsive read-only portal for permitted records; use secure report links if portal scope threatens pilot | Changes API surface, identity lifecycle, reports, support, and accessibility testing | Product/business owner; accepted end-to-end journey and support model | Open |
| D-03 | What jurisdictions and data-residency obligations apply to operator, families, and vendors? | Treat Israel as a candidate context, not a legal conclusion; select region only after counsel/vendor review | Affects privacy law, cross-border transfers, cloud selection, contracts, and incident duties | Legal/privacy owner; written data-flow/jurisdiction assessment | Open |
| D-04 | Which financial activities are performed by the operator and represented in the product? | Software recordkeeping and operations only; no custody, trade execution, money movement, autonomous advice, or eligibility decisions | May change licensing, product boundaries, approval flows, and contractual controls | Qualified local counsel/compliance; approved service-perimeter memo | Open |
| D-05 | What are the authoritative data sources and available sample files? | Manual entry and controlled CSV/XLSX/PDF import; defer direct connections | Determines canonical fields, parser work, reconciliation, and delivery feasibility | Operations/analyst; representative redacted samples and field ownership | Open |
| D-06 | Is external AI processing of any customer document permitted? | Enable only with written evidence of zero retention, no training, approved processing region/subprocessors, and contract; otherwise keep AI disabled | Restricted financial and personal information may cross a trust boundary | Privacy/security/legal; provider assessment, DPA, test results | Open |
| D-07 | Which claims/screens in the one-pager and mockup belong to MVP? | Defer risk scoring, stress tests, simulations, forecasts, Marketplace, and SaaS self-service until methods and governance are approved | One-pager vision exceeds the narrower MVP initiation scope | Product sponsor and compliance; explicit feature list and disclosures | Open |
| D-08 | Is the user-facing product Hebrew-only or bilingual? What locale conventions apply? | Hebrew (Israel) and English with full RTL/LTR, locale-aware dates/numbers, and explicit currency | Changes content architecture, layout testing, AI evaluation, and support | Product owner; locale and terminology glossary | Open |
| D-09 | What accessibility obligation and target are binding? | Design to WCAG 2.2 AA pending legal and customer confirmation | Affects interaction design, test acceptance, and procurement assurances | Product/accessibility/legal; approved target and audit plan | Open |
| D-10 | Which numerical pilot thresholds define Go/No-Go? | Baseline during Discovery; set targets for adoption, completeness, reporting effort, AI corrections, and satisfaction before pilot | Avoids post-hoc interpretation of pilot success | Business sponsor and FO operations; signed KPI sheet | Open |
| D-11 | Is the investor one-pager approved for public display? | Treat as confidential unless an authorized owner explicitly approves public use | The supplied PDF is marked “Confidential”; public hosting discloses all page content | Business/document owner; explicit publication approval | **Approved in this task for public thumbnail use** |

## Approval record format

Record each final decision with `decision_id`, chosen option, rationale, decision owner, approver, date, applicable product versions, consequences, and revisit trigger. “Deferred” must include a named owner and a blocking date. Do not silently substitute the recommended default.

## Blocking decisions and downstream dependencies

- D-01, D-04, D-05 block final feature scope and detailed data mappings.
- D-02 affects journeys, routes, report approval, session controls, and support.
- D-03, D-04, and D-06 block vendor, cloud-region, data-flow, and compliance decisions.
- D-07 blocks risk/simulation/forecast implementation and presentation of one-pager capabilities as current product.
- D-08 and D-09 block localization/accessibility acceptance.
- D-10 blocks the pilot exit gate.
- D-11 is required only for public use of the investor one-pager image/PDF; it does not validate any investment or compliance claim in the one-pager.

## Stage 1 decision gate

Stage 1 is ready for formal review only when the pilot cohort, user model, business perimeter, data sources, language/accessibility target, claims in scope, and measurable success thresholds have an explicit decision owner and disposition.
