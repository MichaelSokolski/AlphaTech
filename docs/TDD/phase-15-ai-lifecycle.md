# Phase 15 — AI/ML Lifecycle

## גבולות יכולת

AI במוצר, אם יאושר, מוגבל ל-(1) חילוץ שדות כמועמדים ממסמכים, (2) טיוטת הסבר מילולי על נתונים שכבר אושרו וחושבו. אין המלצת השקעה, קביעת כשירות/התאמה, valuation, risk score, חישוב פיננסי או פעולה אוטונומית.

## ספק ומודל

ספק לא נבחר. Managed enterprise inference עשוי להתאים ל-MVP רק לאחר אישור חוזי/אבטחתי של Zero Data Retention, no training, אזור, subprocessors, מחיקה, זמינות, quotas ועלות. אם אי אפשר להוכיח תנאים — AI כבוי וה-workflow הידני נשאר זמין.

## Prompt/schema/versioning

Prompt ותבניות JSON versioned ב-repository, בלי דוגמאות לקוח. כל job מתעד provider/model/API version, prompt hash, parser version, evaluation version וזמן. שינוי prompt/model מחייב code review, offline regression, staged promotion ו-rollback. Operational logs לא שומרים מסמך או prompt מלא.

## Evaluation

Golden set סינתטי/מושחר: עברית/אנגלית, טבלאות, PDF/Excel, מטבעות, נתונים חסרים/סותרים, סריקות באיכות משתנה והוראות זדוניות במסמך.

מדדים: precision/exact match לפי שדה, source-location correctness, abstention על low-confidence, שיעור תיקוני אנליסט, זמן טיפול, critical-field error rate, latency/cost. בעלי המוצר והאנליסטים קובעים סף לפני הפיילוט. כשל בשדה קריטי או היעדר מקור חוסם promotion; אין auto-approval בכל מקרה.

## Runtime controls

- תוצאה היא `extraction`/draft בהסגר; strict schema, range, citation ו-confidence checks.
- אנליסט מתקן ומאשר לפני קליטה לנתון authoritative; פעולה נרשמת ב-Audit.
- No tools, no write access, no money movement; prompt injection נשארת קלט לא מהימן.
- מכסת גודל קובץ/טוקנים, מגבלת concurrency, timeout, circuit breaker, rate/budget alert.
- Provider failure/refusal/quota → status ברור ו-manual review, לא fallback הצלחה שקט.
- מדדי איכות מצטברים ללא תוכן/PII; drift נבדק דרך תיקוני אנליסט ונתוני eval.

## Responsible AI ושקיפות

המשתמש רואה סימון "טיוטה בסיוע AI — יש לאמת מול המקור". אין אימון או fine-tuning על מסמכי לקוח. בודקים פערי שגיאות בין שפות/סוגי מסמך. נשמרת אפשרות להפסיק AI ברמת המערכת או tenant.

## שער הפעלה

מסמך זה אינו מאשר שימוש בספק או בנתוני לקוח. נדרשים אישור פרטיות/משפטי, חוזה ספק, data flow review, benchmark על golden set, thresholds, runbook ועלות. בהיעדרם: רק workflow ידני.
