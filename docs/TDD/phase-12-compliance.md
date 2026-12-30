# Phase 12 – Compliance and Standards Applicability

> This is a technical applicability register, not legal advice, a regulatory opinion, or a claim of certification. The product owner must obtain qualified counsel and compliance review based on actual service, customer, operator, jurisdiction, and contractual facts.

## 12.1 Known context and unresolved applicability

The source material is Hebrew-language and discusses an Israeli pilot, but the location of each operator, family, data subject, hosting region, and investment activity has not been confirmed. Software functionality alone does not determine legal status. Confirm whether the operator provides investment advice, marketing, solicitation, portfolio management, suitability, eligibility assessment, fund/feeder/SPV activity, pooled investment, or compensation tied to AUM/fundraising.

## 12.2 Applicability matrix

| Requirement area | Current assessment | Product/engineering treatment | Approval evidence before live data |
|---|---|---|---|
| Israel privacy law, including Privacy Protection Law and Amendment 13 | Potentially applicable; scope and roles unconfirmed | Data map, minimization, access controls, retention, rights and incident workflow, transfer review, vendor contracts | Written local counsel assessment and signed control/role matrix |
| Israeli securities/investment regulation | Applicability depends on services, marketing, decisions, customer type, and compensation | Keep product to recordkeeping/workflow by default; maintain human sign-off and audit; no automated eligibility/advice | Counsel/compliance perimeter memo and approved customer-facing disclosures |
| GDPR / UK GDPR | Conditional on territorial/processing criteria | Lawful basis, rights, DPA, processor terms, transfer safeguards, retention | Jurisdiction-specific applicability decision |
| CCPA/CPRA and other privacy regimes | Conditional on entity/customer scope | Notice, rights, service-provider contract and data-use limits if applicable | Counsel review per market |
| WCAG 2.2 AA | Product design target; statutory/contractual obligation unconfirmed | Keyboard, semantic structure, contrast, screen-reader, zoom/reflow and test evidence | Confirm applicable accessibility laws/contracts; accessibility audit |
| PCI DSS | Not applicable to current scope if no cardholder data/payment flow | Do not accept or store card data; revisit if billing/payments enter scope | Product scope confirmation |
| HIPAA | Not applicable on current known scope; no PHI planned | Exclude health data from collection; revisit if product scope changes | Data inventory confirmation |
| ISO 27001 / SOC 2 | No certification or attestation is claimed | Use selected control objectives as engineering guidance; do not market certification | Contractual demand and formal audit scope if pursued |
| E-signature and record retention | Conditional on future workflow and jurisdiction | Preserve signed artifact, integrity/hash, signer evidence and timestamps if integrated | Legal review of provider and signature validity |
| Data residency/cross-border transfer | Open | Select cloud/provider region only after data map, subprocessor, transfer, support-access review | Written privacy/legal and procurement approval |

## 12.3 Engineering control mapping

- **Privacy and records:** Phase 11 data inventory, purpose, access, retention, export/deletion and vendor handling.
- **Security:** Phase 10 identity, authorization, encryption, audit, secure development, incident handling, and penetration testing.
- **Accessibility:** PRD Phase 6 requirements and Phase 16 automated/manual tests.
- **Financial-services boundary:** feature gating, human decision record, scope language, and no money-movement capabilities.
- **Customer evidence:** retain policy version, operator approval, reviewer identity, report snapshot, data sources and timestamps.

These controls provide technical support and evidence; they do not establish compliance by themselves.

## 12.4 Required legal/compliance outputs

Before pilot data: (1) service and licensing perimeter; (2) controller/processor and customer contract model; (3) privacy notice and DPA; (4) data retention/deletion and legal hold; (5) region/subprocessor/transfer decision; (6) breach notification and rights-response workflow; (7) vendor/AI review; (8) approved claims/disclosures for risk analytics and forecasts; and (9) accessibility applicability and remediation plan.

## 12.5 Change triggers

Re-open compliance review when adding investment distribution, suitability, recommendation, onboarding/KYC, investor pooling, SPVs, fees tied to assets/fundraising, a new jurisdiction, a new data category, external AI, payment, family sharing expansion, or a new identity/document vendor.
