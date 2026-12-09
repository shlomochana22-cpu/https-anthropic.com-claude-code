# בקשה למתכנת (גבי, מנטה ווב), 9/12/2026

## 1. דחוף: מונח capacity 280 ("70 סטארט סטופ")
- לכתוב ישירות ל-DB את הקובץ המצורף `term-280-h2_bk_280.txt` ל-`termmeta` של term_id 280, מפתח `term_content` (3,223 תווים, SHA-256 `94de3459a189dad4b5a1d41438f2e7acb72e5692a3e260bfc1fb4c1c09365cec`).
- **לא דרך wp-admin**: כל שמירה דרך עורך המונח משנה כרגע את הקישורים (ראו סעיף 2).
- אחרי הכתיבה: Purge All (Breeze + Varnish) ולעדכן אותנו.

## 2. מסנן בצד השרת משבש קישורים בשמירת מונחים
בשמירת `term_content` (JetEngine, טקסונומיה capacity), כל קישור `href="https://matzberimil.co.il/..."` נשמר כ-`href="//matzberimil.co.il/...&quot;"`. נבדק פעמיים: גם כשהתוכן נשלח נקי, בלי TinyMCE, התוצאה זהה (SHA f68ee027…). בעבר (אוקטובר-נובמבר) שמירה של מונחי יצרן עבדה תקין, כך שמשהו השתנה מאז. נא לבדוק: תוסף / mu-plugin / מסנן `pre_insert_term`/`edit_term`/`update_term_meta`, תוסף אבטחה, או WAF (Cloudflare / Cloudways / ModSecurity) שמשנה גוף POST.

## 3. מהירות
- TTFB בשטח 1.6 שניות. מבקשים cache של HTML לאנונימיים (Cloudflare Cache Rule או Breeze/Varnish) עם החרגה לעמוד המחשבון אם צריך.
- עמודי ערים (תבנית אלמנטור 2982): LCP 6.2 שניות בכפר סבא (דף הבית 3.0). לבדוק מה רכיב ה-LCP בתבנית.

## 4. כתובות `?nocache=`
Search Console מוצא 100+ כתובות `?nocache=N` ומסמן אותן "חסום ע"י robots.txt", אף שב-robots.txt אין כלל כזה. לבדוק מאיפה נוצרים הקישורים, ואיזה robots.txt מקבל Googlebot בפועל.

## 5. מהרשימה הקודמת (פתוח)
battery_type ריק לקורסה/מוקה/קומבו 2016+, "קונוליין", שורות GLC/GLE במחשבון, כתובות עם שגיאות כתיב → 301 (למשל `/service-areas/מצבר-עד-הבמ-בנתניה/`), אימות בעלות GSC לבעלים.
