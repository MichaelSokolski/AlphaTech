# Phase 5 — User Journeys

Journeys describe user actions, system decisions, persisted evidence, exit states, and failure recovery. Each journey assumes a current authenticated identity and server-derived scope. The service must not infer authorization from a family relationship or from a client-supplied resource identifier.

## J-01 — Create a family workspace and grant access

**Actors:** Tenant Administrator; optional second approver; invited staff/family user.
**Preconditions:** Tenant active; admin MFA completed; role and invite policy configured.
**Trigger:** Admin selects “Create family.”

| Step | User action | System behavior / evidence |
|---|---|---|
| 1 | Enter family display name, base currency, service owner, and required status | Validate Tenant authority, required fields, uniqueness policy, and permitted currency; create draft only |
| 2 | Add people and legal entities | Create Party and subtype records; minimize collected PII; identify duplicates for review |
| 3 | Add family, legal, economic, and role relationships | Require relation type and effective period; preserve source and uncertainty; do not create access grants |
| 4 | Add accounts/portfolios if known | Store provider/account references as restricted data; validate owner lies within the same Tenant/Family boundary |
| 5 | Invite user and assign role/scope | Create time-limited invite; state exact permitted family/entity/actions; require MFA enrollment before access |
| 6 | Review access summary and submit | If policy requires dual control, wait for a separate authorized approver; otherwise record the approving actor and rationale |
| 7 | Activate workspace | Commit transaction; emit audit event; show completion and outstanding setup/data-quality tasks |

**Decision points:** possible duplicate person/entity; incomplete identifier; conflicting ownership percentages; admin lacks required approval; invite already exists.
**Success exit:** active Family workspace with explicit grants and a traceable setup history.
**Alternative exits:** saved draft; pending second approval; rejected/expired invite.
**Failure behavior:** invalid relationships remain draft and return field-level errors; transaction failure creates no partially active family; unauthorized user sees no family details.

## J-02 — Import a source statement and approve records

**Actors:** Analyst; optionally a different authorized reviewer.
**Preconditions:** Analyst has family-scoped import rights; format and file-size limits are published; source file is classified.

1. Analyst selects a Family, source type, reporting period, and source institution.
2. Browser requests a scoped upload authorization for a new `import_batch`.
3. File is uploaded to private quarantine; service verifies size, MIME, hash, and malware status. It is not yet visible as an approved document.
4. Parser runs synchronously for small deterministic CSV mappings or asynchronously for expensive PDF/AI extraction. Job status and correlation ID are visible.
5. Candidate fields show source row/page/coordinates, parser/model version, confidence, normalized value, and warnings. Original file remains immutable.
6. Analyst reviews source side-by-side, corrects mapping/value, resolves duplicates, and compares control totals. Each correction is stored with before/after and actor.
7. Validation checks required values, currency, dates, family/entity scope, duplicate source keys, and cross-record invariants.
8. Analyst submits; where separation of duties applies, a second reviewer approves material records.
9. Approved rows are committed in an idempotent transaction, linked to source and reviewer; failed rows retain explicit reasons.

**Decision branches:** supported vs unsupported format; scan pass vs malware; extraction confidence acceptable vs manual review; discrepancy below configured tolerance vs escalation; same file hash already imported vs duplicate job.
**Exit:** `needs_mapping`, `needs_review`, `approved`, `rejected`, or `failed`, with explicit actor and timestamps.
**Failure recovery:** retry only transient parser/provider errors; never re-run an approved import as a new write. If AI provider is down, continue manual mapping. If the DB commit fails, draft remains pending and retry uses idempotency key.

## J-03 — Record an alternative-investment commitment and event

**Actors:** Investment Operations; reviewer for material changes.
**Preconditions:** Family/Party, fund or product, currency, and source document exist or are created in the same governed workflow.

1. Select fund/product and investor Party; verify explicit family scope and manager.
2. Enter commitment amount, currency, signed date, source reference, and status.
3. Record a capital call or distribution as a separate event with amount, due/paid date, status, and source evidence.
4. Record NAV/valuation with valuation date, currency, basis/source, and reliability; avoid treating stale NAV as current price.
5. System validates allowable state transition, duplicate source reference, dates, amounts, and commitment relationship.
6. Authorized reviewer approves the event or requests correction.
7. Calculation service updates called/uncalled commitment and cash-flow views using deterministic rules; reports show as-of and input provenance.

**Edge cases:** call exceeds remaining commitment; amendments increase/decrease commitment; event is cancelled; distribution is in a different currency; NAV is missing; same notice is uploaded twice. These are explicit exceptions, not silently coerced values.
**Exit:** event is approved, rejected with reason, or awaiting review. No funds are transferred or subscribed through this workflow.

## J-04 — Approve and deliver a periodic family report

**Actors:** Relationship Manager; report approver; family viewer.
**Preconditions:** reporting period/cutoff defined; family grants current; source/valuation freshness policy set.

1. Operator selects family and reporting period; system resolves only approved, in-scope records.
2. Calculation engine runs versioned formulas and returns base/local values, FX sources, stale/missing fields, and coverage.
3. Report job snapshots record IDs/versions, formula versions, FX set, and cutoff. PDF or portal representation is selected according to D-02.
4. Draft is presented with a comparison to previous snapshot and a reconciliation summary; narrative can only describe supplied approved facts.
5. Reviewer validates totals, labels, recipients, and scope; rejects or approves with an auditable decision.
6. Approved artifact is immutable/versioned; publication does not automatically grant access to new users.
7. Notification sends a generic message, not financial content; recipient authenticates and completes MFA/step-up as required.
8. Download/view endpoint checks grant and report scope at access time and logs access; link expires or is revoked.

**Failure branches:** calculation inconsistency stops publication; stale valuation creates a warning/hold based on approved policy; email vendor failure queues a retry and retains portal availability; expired link fails closed; revoked access applies before next retrieval.

## J-05 — Share a document with an external professional

Authorized operator selects one document/version, a specific external identity, permitted actions, and expiration. System previews the effective policy, requires additional approval when policy dictates, sends a generic invite, and records open/download/revocation. External user cannot enumerate the Family, access linked neighboring records, or forward an evergreen bearer URL. Expiration and revocation are enforced by the application, not only by hiding the share control.

## J-06 — Create and complete an operational task

Operator creates task with Family/resource reference, assignee, due date, sensitivity, and required approval role. Service validates both creator and assignee scope. Assignee updates status; transitions are logged with timestamp and actor. Overdue notification contains no financial detail. Closing a task does not itself approve underlying financial data unless the task is an explicit approval step.

## Journey-level non-functional checks

- Every transition has an idempotency/retry policy and observable status.
- Authorization is evaluated at request and retrieval time, including asynchronous work.
- Financial writes and approval state changes are transactionally consistent with audit/outbox.
- Errors preserve work and show actionable recovery without leaking inaccessible records.
- Hebrew/English, RTL/LTR, keyboard, screen reader, and narrow-screen behavior is tested against the existing prototype reference.
