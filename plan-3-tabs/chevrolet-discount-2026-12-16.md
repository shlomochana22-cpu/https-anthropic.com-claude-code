# פקודה לכרום: שברולט 15% → 10% (16/12)

```
🔒 כללים: שלי בלבד: מונח היצרן שברולט (קריאה + עריכה מהירה של TSF בלבד), פריט Custom Code חדש אחד. לא לשמור את עמוד העריכה המלא של המונח (שובר את התוכן). גיבוי g20_ + hash. Purge All פעם אחת בסוף. דיווח [כרום HH:MM].
```

**החלטת הבעלים:** ההנחה היא 10% בכל האתר, גם בשברולט.

1. **מיפוי (קריאה):** בעמוד היצרן שברולט כאורח ובתוכן המונח: כל מופע של "15%" / "15 אחוז" - המשפט המלא + איפה (תוכן המונח / Title / Meta / תבנית). לדווח.
2. **Title / Meta:** אם יש שם 15% - לתקן ל-10% **דרך עריכה מהירה ברשימת היצרנים בלבד**, ולוודא אחרי שמירה ש-hash של term_content זהה לגיבוי.
3. **תוכן המונח (תיקון זמני בזמן ריצה, עד שגבי יאפשר שמירה מלאה):** אלמנטור → Custom Code → חדש. שם: `mb-chevrolet-10 (תיקון הנחה זמני)`. Location: `</body> - End`. Conditions: **רק** עמוד הארכיון של מונח שברולט (Include → Archive → manufacturer → שברולט). אם אין תנאי למונח ספציפי - Entire Site (הקוד בודק את הכתובת בעצמו). הקוד:
```
<script>document.addEventListener('DOMContentLoaded',function(){if(location.pathname.indexOf('/manufacturer/')!==0&&decodeURIComponent(location.pathname).indexOf('/manufacturer/')!==0)return;if(!/chevrolet|שברולט/i.test(decodeURIComponent(location.pathname)))return;var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);var n;while(n=w.nextNode()){if(/15\s*%|15\s*אחוז/.test(n.nodeValue)){n.nodeValue=n.nodeValue.replace(/15(\s*)%/g,'10$1%').replace(/15(\s*)אחוז/g,'10$1אחוז');}}});</script>
```
4. **בדיקה כאורח אחרי Purge:** בעמוד שברולט, אחרי טעינה: 0 מופעים של "15%", מופיע "10%" באותו מקום. בעמוד יצרן אחר (טויוטה) ובדף הבית: שום טקסט לא השתנה.
5. לדווח: מה נמצא, מה תוקן ואיך, ID של פריט ה-Custom Code.
