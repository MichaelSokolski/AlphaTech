# Phase 14 — Capacity, Performance & SLO

## מעטפת תכנון ראשונית

המספרים הבאים הם הנחות לתכנון ולבדיקה, לא התחייבות SLA ולא נתון מאומת. יש להתאים לאחר דגימת קבצים, בחירת משפחות והכרעת retention.

| מדד | הנחת פיילוט |
|---|---:|
| Tenants / משפחות | Tenant מפעיל אחד; עד 10 משפחות |
| משתמשים | עד 100 משתמשים רשומים; עד 20 משתמשים פעילים במקביל |
| נתונים מובנים | עד 100,000 רשומות holding/valuation/event בשנה |
| מסמכים | עד 250 GB לשנה |
| Import | עד 5,000 שורות או 50 MB לקובץ |

## SLO מוצעים לאישור

| שירות | יעד מוצע | מדידה |
|---|---|---|
| זמינות Web/API | 99.5% בחודש, למעט תחזוקה מתואמת וכשל ספק חיצוני מוגדר | probe חיצוני ו-health endpoint |
| API קריאה נפוצה | p95 ≤ 500ms | לפי route, ללא זמן משתמש/רשת |
| API כתיבה רגילה | p95 ≤ 1s, ללא עבודת רקע | לפי route |
| הפקת report סטנדרטי | ≤ 2 דקות | זמן מ-job accepted עד artifact ready |
| עדכון סטטוס import | ≤ 10 שניות מהמעבר לסטטוס חדש | queue/job telemetry |
| שיעור 5xx | <1% חודשי, לא כולל שגיאות client | API metrics |

יש לאשר חלון מדידה, החרגות, נקודות שירות ו-budget/error budget. אין להציג SLO כהתחייבות חיצונית לפני אישור.

## אסטרטגיית גדילה

Web/API stateless מאחורי load balancer; Workers נפרדים עם concurrency מוגבל; PostgreSQL מנוהל עם connection pooling, גיבוי ו-HA לפי ספק; object storage פרטי עם quotas/lifecycle. אזור יחיד, ללא active-active multi-region.

## ביצועים, bottlenecks ו-scale triggers

- אינדקסים על tenant/family/status/as_of/FK; pagination חובה, מגבלת טווח report ושאילתות.
- בידוד עומסי PDF/OCR/AI; statement timeout ומכסת DB connections.
- CDN לתוכן ציבורי/סטטי בלבד. אין cache משותף לנתוני משפחה. אין Redis עד שהמדידה מוכיחה צורך.
- אין sharding/partitioning ב-MVP; לשקול partition ל-Audit רק לפי נפח/retention.
- לבדוק report joins, PDF rendering, קובצי OCR גדולים, FX recalculation, audit search ו-egress.
- לפתוח capacity review אם p95 חורג באופן מתמשך, CPU/אחסון DB עובר 70%, queue age עובר 5 דקות או הגידול החודשי עולה פי 2 מההנחה. אלה טריגרים ראשוניים לא מכוילים.

## Failover

Scale אופקי ל-Web/worker לפי latency, CPU, backlog ומספר jobs. אין autoscale DB ללא guardrails. כשל אזורי מטופל באמצעות backup/restore ותהליך DR עד אישור יכולת multi-region; RPO/RTO מוצעים ב-Phase 7 ונותרים לא מאושרים.
