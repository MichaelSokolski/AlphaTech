# Phase 7 — System Architecture

## החלטה ארכיטקטונית מוצעת

**Modular Monolith** עם גבולות מודולים ברורים, API REST אחד ותהליך Worker נפרד לאימות/קליטת מסמכים, דוחות והתראות. אין הצדקה למיקרו-שירותים או Kubernetes ב-MVP: צוות קטן, תחומי מידע בעלי טרנזקציות משותפות וקנה מידה ראשוני מצומצם. גבולות מודוליים מאפשרים חילוץ שירות בעתיד רק אם מדדי עומס, זמינות או עצמאות פריסה מצדיקים אותו.

## רכיבים וגבולות אמון

```mermaid
flowchart LR
  U[משתמשי FO ומשפחה] -->|OIDC + MFA, HTTPS| EDGE[WAF / Edge]
  EDGE --> WEB[Web רספונסיבי]
  WEB -->|REST /api/v1| API[Backend מודולרי]
  API --> AUTH[Policy: tenant / family / entity]
  API --> DB[(PostgreSQL)]
  API --> OBJ[(Object Storage פרטי)]
  API --> OUTBOX[Outbox טרנזקציוני]
  OUTBOX --> Q[Queue מנוהל]
  Q --> WORKER[Workers מבודדים]
  WORKER --> AI[AI חיצוני, רק אם אושר]
  WORKER --> MSG[ספק הודעות]
  API --> AUDIT[Audit append-only]
  DB --> BACKUP[גיבוי ושחזור]
```

1. **Presentation:** Web רספונסיבי בעברית/אנגלית. ה-mockup משמש עוגן ויזואלי; אין שימוש ב-localStorage לאחסון נתוני לקוחות.
2. **API/Application:** אימות זהות, מדיניות הרשאה, ולידציה, use cases, טרנזקציות, OpenAPI.
3. **מודולי תחום:** Identity & Access; Family/Party/Ownership; Accounts & Portfolio; Assets/Holdings/Valuations/Liabilities; Alternative Investments; Documents & Imports; Reporting; Tasks; Audit.
4. **נתונים:** PostgreSQL כמקור אמת, object storage לקבצים, Queue לעבודה אסינכרונית.
5. **ספקים:** OIDC, AI מאושר, דוא"ל/הודעות. Adapter לכל ספק, בלי תלות בספק בתוך מודל התחום.

## אחריות מודולים

| מודול | בעלות |
|---|---|
| Access | משתמשי אפליקציה, תפקידים, grants, MFA state והחלטות גישה |
| Family/Party | משפחות, אנשים, ישויות משפטיות וקשרי בעלות/תפקיד |
| Portfolio | חשבונות, נכסים, החזקות, חבויות, valuations ו-FX |
| Alternatives | קרנות, commitments, capital calls, distributions ו-transactions |
| Documents | מטא-נתונים, גרסאות, הרשאות וקישורי אובייקט |
| Import | import_batch, טיוטות extraction, תיקון, reconciliation ואישור |
| Reporting | snapshot, חישוב דטרמיניסטי, גרסת דוח ואישור |
| Workflow | משימות, הקצאות וסטטוסים |
| Audit | אירועים append-only; אינו משתנה על ידי מודול אחר |

שינוי בין מודולים מתבצע דרך use case/שירות תחום וטרנזקציה מפורשת. לא לבצע כתיבה ישירה לטבלאות של מודול אחר מתוך UI או Worker.

## Stack מומלץ — החלטה מותנית

- **Web:** Next.js + TypeScript; מתאים ל-Web רספונסיבי ולרכיבים משותפים. אין Native mobile ב-MVP.
- **Backend:** Python + FastAPI; טיפוסים ו-OpenAPI, עיבוד מסמכים ואקוסיסטם AI. מנוע החישוב נשאר קוד דטרמיניסטי מבודד.
- **DB:** PostgreSQL; קשרים, אילוצי שלמות וטרנזקציות של בעלות, החזקות ודיווח.
- **קבצים:** Object Storage פרטי ומוצפן; לא BLOB במסד.
- **זהות:** OIDC מנוהל עם MFA, במקום פיתוח ניהול סיסמאות עצמי.
- **עבודות רקע:** Queue מנוהל ו-Worker stateless, לשם retries ובידוד עומסים.
- **ענן ואזור:** לא נבחרו; מחייבים החלטת Discovery וסקירת דין/ספק/עלות.

## API וחוזים

`HTTPS JSON /api/v1`, OIDC, UUID, תאריכי UTC ב-ISO 8601, מטבע ISO 4217, סכומים decimal כמחרוזת, pagination בסמן, allowlist ל-sort/filter, correlation ID, ו-idempotency keys לפעולות retryable.

משאבים עיקריים: `/families`, `/families/{id}/people`, `/families/{id}/entities`, `/holdings`, `/assets`, `/commitments`, `/capital-calls`, `/distributions`, `/valuations`, `/documents`, `/imports`, `/reports`, `/tasks`, `/audit-events`.

השרת גוזר `tenant_id` ו-family scope מה-token ומה-policy; אין לסמוך על tenant שהלקוח שולח. שגיאה מחזירה קוד יציב, הודעה שאינה חושפת מידע פנימי, correlation ID ושגיאות שדות. גרסה שוברת תואמת לנתיב גרסה חדש; שינוי תוספתי נשאר תואם לאחור.

## Data flow ועמידות

- CRUD קצר: authenticate → authorize → validate → transaction → audit/outbox → response.
- Upload: יצירת metadata → העלאה ל-quarantine ב-URL זמני → סריקת malware → פרסום רק לאחר בדיקת גישה.
- Import / extraction / PDF: job אסינכרוני, סטטוסים גלויים, idempotency, retries מוגבלים ו-dead-letter לטיפול מפעיל.
- אישורים, הרשאות ונתונים כספיים: עקביות חזקה ב-PostgreSQL. מדדים נגזרים יכולים להתעדכן באיחור רק עם `as_of` גלוי.
- כשל ספק חיצוני: timeout, backoff עם jitter רק לפעולה אידמפוטנטית; fallback ידני ל-AI/הודעות; DB/authorization fail closed.
- Outbox נכתב באותה טרנזקציה עם שינוי תחום כדי למנוע אירוע שאבד.

## מובייל והפצה

אין אפליקציה Native, push notification או offline write mode ב-MVP. ה-Web מותאם למסכים קטנים ודורש חיבור מאומת. אם תאושר אפליקציה בעתיד, היא תשתמש ב-API ובאותה אכיפת הרשאות שרת.

## התאוששות — הצעה

לצורך תכנון בלבד: RPO ≤ 24 שעות, RTO ≤ 8 שעות. ליעדים אלה אין אישור עסקי או התחייבות של ספק; יש לאשרם מול הנהלה, לקוחות וספק ענן, ולבדוק בשחזור לפני שימוש בנתוני אמת.
