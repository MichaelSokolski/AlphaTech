# Phase 10 — Security & Threat Model

## נכסים וגבולות אמון

נכסים: זהויות וסשנים; מידע אישי ומשפחתי; נתונים פיננסיים/משפטיים; מסמכי מקור ודוחות; secrets; הרשאות; Audit; backups; prompt ותוצאות AI.

גבולות: דפדפן/מכשיר משתמש → WAF/edge → Web/API → PostgreSQL/Object Storage/Queue/Audit → ספק זהות ו-AI/הודעות → גיבוי. נתוני ספק חיצוני אינם מהימנים; Worker לא יורש הרשאה בלי לאמת אותה מחדש.

## אימות והרשאה

- OIDC Authorization Code + PKCE; MFA חובה לעובדי מערכת ולגישה רגישה/דוח; session קצר, secure HttpOnly SameSite cookie ויכולת revoke.
- RBAC: Platform Admin, Tenant Admin, Relationship Manager, Operations, Analyst/Reviewer, Family Principal/Member, External Professional.
- ABAC: tenant, family, entity, resource, action, sensitivity, תוקף grant.
- deny-by-default; אין להפיק access מה-ownership. תמיכת Sysadmin מוגבלת בזמן, מנומקת ומתועדת.
- בדיקת הרשאה בכל API/שורה/חיפוש/ייצוא/דוח/Queue/קובץ, כולל בדיקה חוזרת בעת הורדה.

## הגנות טכניות

- TLS 1.2+; הצפנה מנוהלת במנוחה ל-DB, backups, queue ואובייקטים; KMS ו-rotation.
- secrets ב-secret manager, workload identity ו-least privilege; לעולם לא ב-repo, image או log.
- WAF, rate limits לפי משתמש/Tenant, מגבלות payload, CORS allowlist, CSRF, secure headers/CSP, ולידציה ו-parameterized queries.
- קבצים פרטיים, versioned, סריקת malware והסגר לפני חשיפה; קישורים זמניים לאחר authorization.
- לוגים לא מכילים תוכן מסמך, סכומים מזהים, tokens או PII מיותר.
- Outbound calls allowlist, timeouts, quota ו-circuit breaker; מניעת SSRF ו-prompt injection.

## Audit

אירועים: login success/failure, שינוי role/grant, support access, צפייה/הורדה במידע רגיש, import/extraction/edit/approval, report approval/delivery/export, שינויי הגדרות. כל רשומה כוללת actor, action, target, זמן UTC, request ID, תוצאה ומידע מינימלי. מאגר נפרד append-only; זהות האפליקציה אינה יכולה לשכתב audit. תקופת שמירה טעונה אישור משפטי.

## STRIDE — Threat Register

| איום | נכס/וקטור | בקרה | סיכון שיורי |
|---|---|---|---|
| Spoofing | גניבת session, phishing, webhook מזויף | MFA, PKCE, secure cookie, rate limit, חתימת webhook ו-step-up | phishing/מכשיר קצה שנפגע |
| Tampering | import, report או queue message שונה | hash, schema validation, idempotency, source lineage, immutable snapshot | מקור שגוי או משתמש מאשר בטעות |
| Repudiation | הכחשת שינוי/אישור/הורדה | Audit append-only, actor/time/request/result, identity logs | תלות בספק זהות ו-clock synchronization |
| Information disclosure | IDOR/cross-family, URL דולף, cache/object misconfig | RLS + app policy, private bucket, expiry, no shared cache, isolation tests | פגם לוגי או insider |
| Denial of service | קובץ ענק, import/OCR, API flood, quota exhaustion | WAF, size/timeout/rate/quota, worker concurrency, queue backpressure | הפסקת ספק/אזור |
| Elevation of privilege | role confusion, mass assignment, support misuse | centralized policy, least privilege, separation of duties, JIT access, negative tests | טעות policy או collusion |

מסמכים נחשבים קלט לא מהימן גם לאחר סריקה. טקסט במסמך אינו הוראה למודל. מודל AI אינו מקבל כלי שמבצע פעולות, שינוי הרשאות או תנועות כספים.

## יעדי אימות אבטחה

לפני נתוני אמת: בדיקות cross-tenant/family; בדיקות IDOR על endpoints, export, search, reports, jobs וקישורי קבצים; בדיקת revoke; סריקת dependencies/secrets/containers; סקירת IAM, backup, logging ו-AI egress; ובדיקת חדירה חיצונית. ממצאי Critical/High חוסמים פיילוט אלא אם סיכון התקבל בכתב על ידי גורם מוסמך.
