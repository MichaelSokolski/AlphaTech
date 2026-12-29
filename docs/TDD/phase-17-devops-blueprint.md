# Phase 17 — DevOps Blueprint

## Topology מוצע (ספק/אזור טרם נבחרו)

```mermaid
flowchart TB
  INTERNET[משתמשים] --> CDN[CDN/Edge: סטטי בלבד + WAF]
  CDN --> APP[Web/API: stateless, private app network]
  APP --> DB[(Managed PostgreSQL, private)]
  APP --> OBJ[(Private object storage + KMS)]
  APP --> QUEUE[Managed queue]
  QUEUE --> WORKER[Worker pool מבודד]
  WORKER --> AI[AI provider מאושר בלבד]
  WORKER --> MAIL[Notification provider]
  APP --> OBS[Metrics / logs / traces]
  DB --> BACKUP[Encrypted PITR/backup]
  OBJ --> OBJBACKUP[Versioning/retention לפי policy]
```

הקצה הציבורי הוא HTTPS בלבד. DB ו-storage אינם נגישים ציבורית; egress מוגבל לספקים מאושרים. אין CDN cache לנתוני לקוח או קבצים רגישים.

## Container/Hosting

API ו-Worker כתמונות נפרדות: multi-stage, non-root, base image מינימלי, immutable digest, SBOM וסריקת חולשות. להתחיל בפלטפורמת container מנוהלת או serverless container. Kubernetes, service mesh ו-sidecars אינם נדרשים ב-MVP. הגבלות CPU/memory, request/file size, timeout ו-worker concurrency.

Frontend יכול להתארח ב-CDN/hosting מנוהל רק אחרי בדיקת חוזה, data region, logs ו-cache behavior. Backend/DB/storage/queue באזור מאושר. בחירת AWS/Azure/GCP ואזור היא החלטה פתוחה ולא הנחת deployment.

## Environments ו-CI/CD

חשבונות/פרויקטים נפרדים ל-Dev, Test/Staging, Production; secrets ו-keys נפרדים. נתונים סינתטיים מחוץ ל-Production.

CI ב-Pull Request: lint/typecheck/unit/integration, SAST, dependency/license/secret scans, IaC policy, container build+scan, SBOM. Main branch מוגן, review חובה, CODEOWNERS לתחומי data/security/infra. אותו artifact immutable מקודם Dev→Staging→Prod עם אישור.

Deploy rolling עם readiness checks. DB migration לפי expand/contract ותאימות גרסאות; rollback application image, migration forward-fix או restore לפי תוכנית. אין deploy לא מבוקר או אוטומטי של שינוי schema בלתי הפיך.

## IaC, Secrets ו-Access

Terraform הוא baseline מוצע (לא החלטה מאושרת), עם remote encrypted state, locking והרשאת שינוי מוגבלת. IaC מגדיר network, identity bindings, managed DB/queue/storage, KMS, compute, observability, backup ו-budgets. Cloud-specific modules נבחרים אחרי הענן.

Secrets ב-Secret Manager; workload identity, least privilege, rotation, audit גישה; אין secret ב-source, browser bundle, image, plan artifact או CI log. Production access JIT ומנוטר.

## Observability ופעילות

OpenTelemetry traces עם correlation/job IDs; אין PII או סכום פיננסי ב-trace. Structured logs redacted. מדדים: availability, p95/p99, 5xx, queue age/dead-letter, imports/report latency, DB capacity, auth denials, AI latency/cost/correction aggregates, backup age. לכל alert מוגדרים severity, owner, runbook והסלמה. Audit נפרד מלוגים תפעוליים.

## Resilience, DR ו-FinOps

Managed multi-zone DB אם זמין; encrypted backup/PITR; object versioning ועותק/הגנה לפי retention; restore test של DB + objects + ACLs. RPO ≤24h ו-RTO ≤8h הם הצעות לא מאושרות. אין multi-region active-active ב-MVP; נדרש תרחיש התאוששות אזורי מאושר.

FinOps: תגיות לפי env/module, אומדן compute/DB/storage/egress/AI/email/security, budget alerts ו-anomaly detection, quotas לקובץ/tenant/token, בדיקת עלות חודשית בבעלות Product + Engineering. תקרת תקציב לא הוגדרה.

## Gate פריסה

אין production data לפני אישור ענן/אזור, חוזים ו-retention; הצלחת restore; בדיקת סודות ו-IAM; ניטור והתראות; runbook אירוע; אימות הפרדה; SLO/RPO/RTO מאושרים; UAT וסקירת אבטחה.
