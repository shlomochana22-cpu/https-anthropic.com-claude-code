היי גבי, תודה רבה על כיבוי ה-DEBUG.

**לא מתקבלת שגיאה בשמירה.** השמירה מצליחה, אבל התוכן נשמר משובש: מאפיינים במירכאות משתבשים ו-style נמחק.

**איפה:** שדה התוכן של JetEngine (`term_content`, WYSIWYG) במונחי הטקסונומיה "יצרן רכב" (manufacturer) ו"קיבולת" (capacity). למשל:
- https://matzberimil.co.il/manufacturer/טויוטה-toyota/ (term 125)
- https://matzberimil.co.il/capacity/70-start-stop/ (term 280)

**שחזור (נבדק על מונח זמני, נמחק אחר כך).** נשמר דרך מסך עריכת המונח, גם כשה-TinyMCE מוסר והתוכן נשלח נקי ב-textarea:
```
<p style="color:#253470;font-weight:bold">בדיקה</p><p><a href="https://matzberimil.co.il/battery-compatibility/">קישור</a> <a href=https://matzberimil.co.il/>קישור2</a></p><img src="https://matzberimil.co.il/wp-content/uploads/2025/02/WhatsApp-Image-2025-02-09-at-19.06.29.jpeg" alt="בדיקה" width="100" height="100">
```
**מה נשמר בפועל:**
```
<p>בדיקה</p>
<p><a href="//matzberimil.co.il/battery-compatibility/&quot;">קישור</a> <a href="https://matzberimil.co.il/">קישור2</a></p>
<p><img alt="&quot;בדיקה&quot;" height="&quot;100&quot;" src="//matzberimil.co.il/wp-content/uploads/2025/02/WhatsApp-Image-2025-02-09-at-19.06.29.jpeg&quot;" width="&quot;100&quot;"></p>
```
- **style נמחק לגמרי.**
- **כל ערך במירכאות** (כפולות או בודדות) מקבל `&quot;` מסביב, ו-`https:` נמחק מהכתובות.
- **רק ערכים בלי מירכאות בכלל** (`href=https://...`) נשמרים תקין.

**המסקנה שלנו:** זה נראה כמו kses שרץ על ערך שעדיין מכיל `\"`, כלומר slashes כפולים או `wp_unslash` שחסר לפני הסינון. הוא קורא `\"https:` כפרוטוקול לא חוקי, מוחק אותו ומשאיר את המירכאה כ-`&quot;`.
- **זה קורה רק בשדה הזה.** תוכן פוסטים ועמודים, Custom Code של אלמנטור ושדות TSF נשמרים תקין.
- **עד סוף נובמבר אותו שדה נשמר תקין**, כולל עריכות של עמודי יצרן עם טבלאות ו-style. הבעיה התחילה בין סוף נובמבר ל-9/12. ייתכן שבעקבות עדכון של JetEngine, של וורדפרס או של mu-plugin.

**מה כדאי לבדוק:**
1. גרסת JetEngine ומתי עודכנה, והגדרות השדה `term_content` ב-Meta Box של הטקסונומיה. האם יש שם sanitize callback?
2. hooks על `edit_term` / `edited_manufacturer` / `update_term_meta` / `sanitize_term_meta_*`, או כל מקום שמריץ `wp_kses_post` / `wp_filter_post_kses` על הערך בלי `wp_unslash`.
3. האם `current_user_can('unfiltered_html')` מחזיר true בזמן השמירה במסך המונח (למשל `map_meta_cap`).

תודה!
