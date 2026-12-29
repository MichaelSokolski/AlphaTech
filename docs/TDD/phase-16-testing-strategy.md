# Phase 16 — Testing Strategy

## שכבות בדיקה ובעלות

| שכבה | בדיקות | בעלים |
|---|---|---|
| Domain/unit | הרשאות, חישובי decimal/FX, ownership, תוקף relationships, lifecycle, idempotency, rounding, validation | Backend |
| DB/integration | migrations, RLS, composite FK, transactions, object/queue adapters, backup metadata | Backend + DevOps |
| API/security | OpenAPI, authn/authz, negative scope, IDOR, rate limit, safe error, replay/idempotency, exports/reports/jobs | Backend + Security |
| Web/E2E | הקמת משפחה, import review, investment event, report approval, family read-only flow; RTL/LTR ומסכים קטנים | Frontend + QA |
| Accessibility | keyboard, focus order, semantic labels, screen reader, contrast, zoom/reflow, charts alternatives | Frontend + QA |
| Data/document | malware quarantine, content/size boundaries, hash/version, expiry/revocation, permissions | QA + Security |
| AI evaluation | golden-set accuracy/source citations, low-confidence abstain, prompt injection, provider failure/quota | AI owner + Analyst |
| Performance/reliability | load עד מעטפת Phase 14, PDF/import stress, queue backlog, DB pool, provider timeout | QA + DevOps |
| Restore/DR | restore DB וקבצים, hashes, ACLs, RPO/RTO measurement | DevOps + Security |

## נתוני בדיקה וסביבות

Dev/Test/Staging משתמשים בנתונים סינתטיים או מושחרים שעברו אישור. אין להשתמש במסמכי לקוח ב-CI או ב-golden set. ספקי ענן/AI אינם נקראים עם credentials Production מתוך בדיקות אוטומטיות. כל טסט מקושר לדרישה/סיכון.

## Gates

- בכל PR: format/lint/type, unit, migration checks, SAST, dependency/secret scans.
- לפני release: integration, API authorization matrix, E2E, a11y, document isolation.
- לפני לקוח אמיתי: penetration test, restore drill, perf envelope, privacy review, UAT ואישור דוחות.
- חסימה: כשל בבידוד, חישוב פיננסי, אובדן נתונים או אבטחה Critical; אין High פתוח ללא exception חתום, בעלים ותאריך פקיעה.
- כשלי provider ו-queue נבדקים ב-chaos מבוקר בסביבה שאינה Production.
