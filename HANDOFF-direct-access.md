# המשך עבודה בחיבור ישיר לאתר (סשן חדש בסביבה matzberimil-site)

ענף: `matzber-hadereh-seo`. היסטוריה מלאה: `progress-log.md`. כללים: `plan-3-tabs/safety-protocol.md`.

## חוקי ברזל של הבעלים
- לא כותבים מספר ביקורות (בתוכן, Title, Meta, JSON-LD). מותר "דירוג 4.9 בגוגל".
- לא מזכירים קידוד/רישום מצבר במחשב הרכב, וגם לא שלא עושים.
- לא מתקינים תוספים. לא משנים slugs.
- דף הבית: רק עריכה זהירה, אחרי שמירה לוודא H1 יחיד + hide_title + תבנית elementor_header_footer.
- כל שינוי באתר: גיבוי לפני, אימות אחרי, Purge All פעם אחת.

## חיבור
- משתמש WordPress ייעודי `claude-seo` (Administrator) + Application Password → `request_credential` עם host `matzberimil.co.il`, סוג basic.
- REST: `https://matzberimil.co.il/wp-json/wp/v2/...`. service-areas ומונחי JetEngine לא חשופים ב-REST (לבדוק `register_meta`/`show_in_rest`).
- **שמירת term_content משבשת קישורים** (`https://x/` → `//x/&quot;`), כנראה בלי `unfiltered_html`. לבדוק `GET /wp-json/wp/v2/users/me?context=edit` → `capabilities.unfiltered_html`.
- **Title/Meta של מונחים: רק דרך "עריכה מהירה" ברשימת המונחים (לא שולחת term_content). תוכן מונח: רק עם href בלי מירכאות ובלי style/מאפיינים אחרים, או אחרי unfiltered_html.**

## פקודות שנכתבו ל-11/12 (לבצע בסדר הזה, ישירות או דרך הכרום)
1. `plan-3-tabs/remove-review-counts-2026-12-11.md`
2. `plan-3-tabs/whatsapp-and-banner-fix-2026-12-11.md`
3. `plan-3-tabs/term-save-fix-2026-12-11.md`
4. `plan-3-tabs/site-cleanup-2026-12-11.md`
אחר כך: 128 עמודי דגם בלי מספר ביקורות (`models/*.html` כבר מתוקנים במאגר).

## ממתין לבעלים
כתובת עמוד הפייסבוק (facebook.com/Matzberimvip מוביל לעסק אחר), קרדיט Attention בפוטר, נוסח אחיד למחיר התחלה ולזמן הגעה.
