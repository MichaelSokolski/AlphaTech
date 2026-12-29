# Phase 9 — Integrations & Analytics

## מטריצת אינטגרציות MVP

| מערכת | צורך וכיוון | מידע/רגישות | אימות וסנכרון | שגיאות/תנאי הפעלה |
|---|---|---|---|---|
| ספק OIDC | התחברות ו-MFA; דו-כיווני רק ל-claims/session | מזהה משתמש, תפקיד בסיסי; אישי | Authorization Code + PKCE; online | בחירת ספק/אזור/חוזה פתוחה; אם IdP לא זמין אין התחברות חדשה. |
| קבצים (CSV/XLSX/PDF) | קליטה inbound | נתונים פיננסיים ו-Personal — Restricted | upload ל-object quarantine; async scan/parse | ולידציה, סריקת malware, כפילויות, שגיאות שורה; לא נכתב למודל ללא review. |
| AI inference (אופציונלי) | חילוץ מועמדים/ניסוח מתוך נתונים מאושרים | מסמכים פיננסיים רגישים | API ארגוני; async; secret manager | רק לאחר הוכחת ZDR/no training/region/חוזה; אחרת כבוי. |
| דוא"ל/SMS/WhatsApp Business (אופציונלי) | התראה בלבד outbound | כתובת/טלפון וקישור חסר משמעות | API token מנוהל; async | ללא מסמך או סכום בהודעה; retry/idempotency; ספק טרם נבחר. |
| בנקים, ברוקרים, מנהלי קרנות, KYC, e-sign, FX | שלבים עתידיים | רגיש מאוד, משתנה לפי ספק | לא מוגדר | אין API פעיל או הרשאה מובטחת; להתחיל בקבצים ולבחון ספק בודד רק ב-Discovery. |

## חוזה Adapter

כל Adapter מגדיר input/output typed, גרסת API, הרשאות/Scopes, timeouts, quotas, שגיאות transient/permanent, idempotency key, correlation ID ו-health status. Secrets נשמרים ב-Secret Manager. ה-Adapter אינו רשאי לעקוף authorization או לכתוב ישירות מחוץ ל-use case. Webhook עתידי דורש חתימה, timestamp, replay protection ואימות idempotent.

## AI integration

קלט: מסמך/קטע שאושר למטרת extraction. פלט: JSON typed של ערכי מועמד, confidence והפניה לקטע/עמוד מקור. לא שולחים אוטומטית את כל תיק הלקוח. הקריאה רצה ב-Worker מוגבל גודל/זמן/טוקנים; התוכן נחשב untrusted, ואין שימוש בכלי AI עם יכולת כתיבה. תוצאות נשמרות כטיוטה עד אימות אנושי.

נדרש: תנאי zero retention/no training מאומתים; אזור עיבוד, subprocessors, SLA, מחיר, deletion, quotas; מסלול manual fallback; schema validation; גרסת מודל/prompt; מדדי correction ו-latency. לא נבחר ספק בשלב זה.

## אנליטיקה ומדידת KPI

אנליטיקה תפעולית first-party, server-side, בלי מזהים אישיים או כספים. Audit Trail נשאר נפרד.

| Event | מאפיינים מותרים | KPI |
|---|---|---|
| `family_setup_completed` | pseudonymous family/tenant, duration bucket | זמן הקמה, adoption |
| `import_submitted` | format, workflow, row-count bucket | היקף קליטה |
| `import_review_completed` | duration bucket, corrected-field-count bucket, outcome | זמן אנליסט ושיעור תיקונים |
| `required_field_status` | field category, complete/missing aggregate | שלמות נתונים |
| `report_generated` / `report_approved` | period length, duration, outcome | זמן דוח, שימוש |
| `task_completed` | task category, duration bucket | יעילות תפעולית |
| `access_denied` | policy category, resource category | איכות הרשאות, ניטור |

לא לכלול שמות, טקסט חופשי, סכומים, מסמכים, asset identifiers, אימייל או טלפון. אין A/B testing מתוכנן ל-MVP. ספק analytics חיצוני טרם נבחר; ברירת המחדל היא לאסוף מינימום או לאסוף פנימית עד סקירת privacy והסכמה.
