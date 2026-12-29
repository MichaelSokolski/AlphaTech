# Phase 8 — Data Model

## מקור אמת וארטיפקטים

התרשים והמודל הלוגי שכבר נבנו נמצאים ב-[`datamodel.html`](../../datamodel.html). מסמך זה מפרט את ההחלטות והאילוצים שיש לשמר בעת מימוש, ואינו מחליף את התרשים. המודל המוצע הוא PostgreSQL רלציוני; המסמך והקובץ נשמרים ב-Object Storage, עם metadata וקשרים במסד.

## החלטת DB

PostgreSQL יחיד לנתונים טרנזקציוניים: מודל משפחתי/משפטי, אחזקות, התחייבויות, תנועות והרשאות מקושרים וזקוקים ל-ACID, constraints, JOINs והיסטוריה. אין צורך ב-NoSQL או Warehouse ב-MVP. הוספתם בעתיד מותנית בצורך מדיד, לא בהנחה מראש.

## קבוצות ישויות ושדות לוגיים

כל מזהה `uuid`; סכומים `numeric`; תאריכים `date` או `timestamptz` לפי משמעות; ערכים מוגבלים באמצעות `CHECK`/enum; לשדות זמן מערכת `created_at`, `updated_at`.

| תחום | טבלאות ונתוני ליבה | חובה/אופציונלי ונקודות שלמות |
|---|---|---|
| מפעיל וזהות | `tenant(id,name,status,settings)`; `app_user(person_id,email,mfa_enabled,status,locale)`; `role(code,permissions,scope)`; `access_grant(user_id,role_id,family_id?,entity_id?,document_id?,level,valid_to?)` | `tenant`, מזהה משתמש ותפקיד חובה; scope ספציפי אופציונלי לפי סוג grant. תוקף והרשאה נאכפים בשרת. |
| צדדים ומשפחה | `family(party_id,manager_user_id?,client_since?,status,risk_policy_id?)`; `party(family_id?,kind,display_name)`; `person(party_id,family_role,phone?,email?)`; `legal_entity(party_id,entity_type,country,status)` | `kind` מגביל party ל-person/entity/family; `party_id` ייחודי ב-subtypes. פרטים אישיים מינימליים. |
| קשרים ובעלות | `ownership(owner_party_id,owned_party_id,kind,percent?,valid_from,valid_to?,source)` | סוג קשר legal/economic/role; אחוז בין 0–100; תקופת תחולה תקינה. אין להסיק access grant מבעלות. |
| חשבונות ותיקים | `institution(name,type,country)`; `account(family_id,owner_party_id,institution_id?,type,currency)`; `portfolio(family_id,owner_party_id,name)` | account/portfolio משויכים למשפחה ו-party; מזהי חשבון חיצוניים tokenized/ממוזערים. |
| נכסים ושווי | `asset(family_id,asset_class_id,institution_id?,name,country?,currency,reviewed_at?,reviewed_by?)`; `asset_class(code,name_he,is_alternative)`; `holding(asset_id,owner_party_id,account_id?,portfolio_id?,quantity?,share_pct?)`; `valuation(asset_id,as_of,amount,currency,source,reliability)` | מקור ותאריך חובה לנתונים מאומתים; quantity/ownership מוגבלים לפי סוג נכס. שווי כגרסאות היסטוריות. |
| התחייבויות | `liability(family_id,institution_id?,asset_id?,balance,currency,due_date?,country?,reviewed_at?)`; `liability_party(liability_id,party_id,share_pct?)` | תומך במספר לווים; סכומים במטבע מקור. |
| FX | `fx_rate(currency,rate_to_ils,rate_date,source)` | ייחודיות currency/date/source; שער ותאריך מפורשים. אין שערים "חיים" ללא ספק. |
| אלטרנטיביות | `fund(manager_id,name,strategy,vintage?,currency)`; `commitment(fund_id,asset_id?,investor_party_id,amount,signed_on,status)`; `capital_call(commitment_id,amount,due_date,status,document_id?)`; `distribution(commitment_id,amount,paid_on,type,document_id?)`; `transaction(account_id?,asset_id?,capital_call_id?,distribution_id?,type,amount,currency,value_date)` | idempotency על מזהה מקור; סכומים/תאריך/מטבע חובה. שדות קישור אופציונליים לפי סוג event. |
| מסמכים וקליטה | `document(family_id,title,category,visibility,uploaded_by)`; `document_version(document_id,version,storage_key,sha256)`; `document_link(document_id,object_type,object_id)`; `import_batch(family_id,version_id,method,status,handling_seconds?)`; `extraction(batch_id,target_type,target_id?,draft,corrected?,status,approved_by?)` | hash ו-version חובה; טיוטות לא נחשבות נתון מאושר. Object key פנימי, לא URL ציבורי. |
| דוחות ותפעול | `report(family_id,document_id?,period,data_snapshot,narrative?,approved_by?,language)`; `report_delivery(report_id,user_id,channel,link_hash,expires_at,opened_at?)`; `task(family_id,assignee_id?,title,type,due_date?,status,priority,object_type?,object_id?)` | report snapshot נוצר רק מנתונים מאושרים; link נשמר כ-hash ותפוגה; משימה כפופה ל-scope. |
| סיכון והנחות | `risk_policy`, `policy_target`, `class_assumption`, `stress_test`, `risk_alert`, `scenario`, `scenario_transfer`, `forecast_case`, `cash_flow_forecast` | כולם מסומנים **mockup/non-MVP** עד אישור Discovery, נוסחאות, נתונים וביקורת מקצועית. |
| ביקורת וחיבורים | `audit_log(user_id?,action,object_type,object_id,before?,after?,at,source,result)`; `integration_connection(institution_id,type,status,last_sync_at?,secret_ref?)` | Audit append-only; `secret_ref` מפנה ל-secret manager ואינו מכיל סוד. Integration entity אינה הוכחה לחיבור פעיל. |

## קשרים וקרדינליות

- Tenant 1:N משפחות; משפחה 1:N party/חשבונות/תיקים/נכסים/מסמכים/משימות.
- Party עשוי להיות אדם, ישות משפטית או משפחה; subtype מתייחס ל-party באמצעות מפתח יחיד.
- Ownership הוא קשר N:M מתוארך בין parties.
- Portfolio N:M assets באמצעות holding; asset 1:N valuations.
- Fund 1:N commitments; commitment 1:N capital calls ו-distributions.
- Document 1:N versions; Document N:M רשומות באמצעות document_link.
- Users N:M scopes דרך access_grant; קשרי בעלות אינם מעניקים הרשאה.

## Tenant isolation והיסטוריה

כל טבלה tenant-owned כוללת `tenant_id NOT NULL` ואכיפת RLS; חריגים סטטיים מוגבלים: tenant עצמו, asset_class ו-fx_rate לפי החלטת מודל. Composite foreign keys/constraints מונעים קשר חוצה Tenant. השרת גוזר scope מ-identity; jobs, exports, search, report וקישורי אובייקט מאמתים scope מחדש. בודקים הפרדה בין Tenant ובין משפחות בתוך Tenant.

מקור/תאריך/מטבע נשמרים עם שווי/תנועה. שינוי valuation או בעלות יוצר גרסה/רשומה מתוארכת ולא מוחק היסטוריה. Lifecycle של extraction: draft → review → corrected → approved/rejected. נתון מאושר בלבד נכנס לדוח/סיכום.

## חישובים

כל חישוב כספי (המרת FX, סיכום הון, liabilities, capital calls, distributions, NAV, risk metric אם יאושר) מתבצע במנוע דטרמיניסטי עם נוסחה וגרסת חישוב. הסכום המקורי נשמר בנפרד מהסכום המומר; כל FX כולל מקור, תאריך וגרסה. אין binary floating-point בכסף ואין LLM כחישוב.

## אינדקסים, migrations וגיבוי

אינדקסים התחלתיים: `(tenant_id,family_id,status)`, FK-ים, `(family_id,as_of)` לערכים, unique idempotency/source reference, ו-`(tenant_id,at)` ל-Audit. לעדכן לפי EXPLAIN ומדדי שימוש; אין sharding או partitioning ב-MVP.

Schema migrations בגרסאות SQL, בדיקת upgrade על snapshot סינתטי ותבנית expand/contract. גיבוי מוצפן, PITR אם נתמך, הפרדת הרשאות ושחזור תקופתי כולל hash לקבצים. תדירות, RPO/RTO ו-retention דורשים אישור ספק/בעלים.
