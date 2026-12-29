# Phase 13 — Risk Register

הערכות סבירות/השפעה ראשוניות בלבד. יש להוסיף בעלים, תאריך סקירה, סף קבלה וסטטוס לאחר Discovery. דירוג קריטי אינו מבוטל באמצעות היותו פיילוט.

| ID | סיכון | הסתברות / השפעה | רכיבים | מענה וראיית סגירה |
|---|---|---|---|---|
| R1 | זליגת מידע בין משפחות או Tenants | בינונית / קריטית | API, SQL/RLS, search, exports, workers, object storage | tenant-scoped FK, RLS + authorization, negative isolation suite, penetration test. חסימה: ממצא Critical פתוח. |
| R2 | מקור שגוי/ישן מייצר report מטעה | גבוהה / גבוהה | import, valuation, FX, reports | provenance, as-of, stale/missing labels, reconciliation, deterministic calc, human approval. ראיה: UAT לפי קבצי אמת מדוגמים. |
| R3 | AI hallucination או prompt injection מתקבלים כנתון | בינונית / גבוהה | parser, AI worker, review UI | quarantine, typed schema, source citation, no auto-write, reviewer, adversarial corpus, manual fallback. |
| R4 | תחולה רגולטורית או privacy לא הובנה | בינונית / גבוהה | מוצר, שירות, הודעות, data residency | Legal/Compliance gate, scope ברור, חוזים, איסור ייעוץ/כספים אוטונומיים ב-MVP. |
| R5 | חשבון צוות נפרץ או הרשאות תמיכה מנוצלות | בינונית / גבוהה | IdP, admin, support | MFA/step-up, least privilege, JIT support, separation of duties, access review, alerting. |
| R6 | כשל ספק IdP/ענן/AI/הודעות משבש עבודה | בינונית / בינונית | ספקים חיצוניים ותורים | timeout/circuit breaker, תהליך ידני, תורים עמידים, runbook, בחינת יציאה מספק. |
| R7 | שחזור DB או מסמכים נכשל באירוע | נמוכה / גבוהה | DB, object storage, backups | גיבוי מבודד/מוצפן, PITR/versioning אם זמין, תרגיל restore מלא כולל hashes ו-ACLs. |
| R8 | עלות/עומס AI או מסמכים גדלים ללא שליטה | בינונית / בינונית | Workers, OCR/AI, storage, egress | מגבלות גודל/טוקנים/tenant, quotas, budget alerts, מדידת יחידה ועלות. |
| R9 | מידע רגיש נחשף דרך logs/analytics/notification/browser | בינונית / גבוהה | telemetry, email/WhatsApp, browser | allowlist נתוני telemetry, redaction tests, הודעה כללית, no local storage, review ספקים. |
| R10 | scope מתרחב לסימולציות/המלצות לא מאומתות | בינונית / גבוהה | mockup, risk/forecast modules | feature flag כבוי, labeling, אישור שיטה/מקור/ציות לפני הפעלה. |

## תרחישי כשל לבדיקה

- IdP לא זמין: אין session חדש; אין עקיפת אימות.
- DB לא זמין: כתיבות נכשלות בבירור; פעולות רגישות לא מאושרות מ-cache.
- AI/הודעות לא זמינים: נתונים לא מאבדים; מעבר לתהליך ידני/תור retry.
- poison message: dead-letter, alert וטיפול ידני עם idempotency.
- object store לא זמין: מסמכים אינם מוגשים ממקור חלופי לא מאובטח.
- report מכיל נתון חסר/FX לא תואם: הפרסום נעצר ומחכה לבדיקה.
- restore נכשל: חסימת שימוש בנתוני לקוח עד תיקון ובדיקה חוזרת.
