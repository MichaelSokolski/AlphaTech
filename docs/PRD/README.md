# Product Requirements Document (PRD)

**Stage 1 scope:** establish what AlphaTech Family Office is intended to do, who it serves, how the MVP is bounded, and how its user workflows should behave. The approved visual interaction reference is the repository-root [`mockup.html`](../../mockup.html); this PRD does not replace or re-specify that artifact.

## Phase deliverables

| Phase | Artifact | Decision status |
|---|---|---|
| 1 – Product Understanding | [Product context, users, use cases, and domain vocabulary](phase-01-product-understanding.md) | Draft based on supplied concept and MVP documents |
| 2 – Clarifying Questions | [Decision register and approval gates](phase-02-clarifications.md) | Open; owner answers required |
| 3 – Product Strategy | [Positioning, MVP boundaries, goals, and KPI definitions](phase-03-product-strategy.md) | Proposed; numerical pilot gates require approval |
| 4 – Feature Specification | [Detailed capability and acceptance specifications](phase-04-feature-specification.md) | Proposed backlog baseline |
| 5 – User Journeys | [End-to-end operational journeys and failure branches](phase-05-user-journeys.md) | Proposed |
| 6 – UI/UX Design | [Interactive UI/UX prototype](../../mockup.html) | Existing visual reference; mock data is illustrative |

## Product decision baseline

The source documents recommend a modular, multi-tenant-ready MVP operated by one Family Office, with a small pilot cohort. It should document a broad asset universe from day one while using manual entry and controlled file imports rather than delaying delivery on bank integrations. AI may prepare candidate extractions, but analysts verify and approve them. Financial calculations are deterministic and versioned. Ownership, economic entitlement, and data access are distinct concepts.

Risk analytics, scenario simulation, private-market forecasting, a full client portal, and external AI processing require explicit pilot-scope and validation decisions. The supplied one-pager describes a broader product vision; it does not by itself approve those capabilities for the MVP.

## Stage gate

Phase 2 decisions must be answered, the Phase 3 success criteria approved, and the feature scope accepted before Stage 1 is considered approved. These documents are design inputs, not evidence that any described functionality is implemented or legally approved.

## Reading the documents

Open the generated `.html` version of any document for the styled browser view, or read the Markdown source directly. From the repository root, run `python3 docs/build_html.py` to regenerate the HTML pages after editing Markdown. The generator uses only the Python standard library.
