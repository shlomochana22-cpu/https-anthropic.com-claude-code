# -*- coding: utf-8 -*-
"""Owner rule 20/12/2026: every price on the site starts from 480 (no price below 480, small battery too),
and never state that the price includes installation at the customer's home."""
import re
INSTALL_RULES = [
    (', והמחיר כולל התקנה עד הבית.', '.'),
    ('המחיר כולל התקנה עד הבית, בדיקת', 'המחיר כולל בדיקת'),
    ('המחיר כולל הגעה, התקנה, ', 'המחיר כולל הגעה, '),
    ('כולל התקנה עד הבית ואחריות', 'כולל אחריות'),
    ('כולל התקנה עד הבית ובדיקת', 'כולל בדיקת'),
    ('כולל התקנה במקום ובדיקת', 'כולל בדיקת'),
    ('כולל התקנה ובדיקת', 'כולל בדיקת'),
    ('כולל התקנה ואחריות', 'כולל אחריות'),
    (' כולל התקנה עד הבית', ''),
    (' כולל התקנה במקום', ''),
    (' כולל התקנה', ''),
]
# price context: מ-N / החל מ-N / N ש"ח|₪|שקל / ₪N ; 100<=N<480 -> 480 ; not followed by אמפר
PRICE_RE = re.compile(r'(?P<pre>(?:החל\s?מ[-־]?\s?|מ[-־]|₪\s?))(?P<n>[1-4]\d{2})(?!\d)(?!\s*(?:אמפר|Ah|קמ|מ"ל|ק"מ|דקות|מצברים|לקוחות|ביקורות|שנ|חודש))|(?<![\d.,])(?P<n2>[1-4]\d{2})(?P<post>\s?(?:ש"ח|ש״ח|₪|שקל))')
def fix_prices(s):
    def rep(m):
        if m.group('n'):
            n=int(m.group('n'));
            return m.group('pre')+('480' if 100<=n<480 else m.group('n'))
        n=int(m.group('n2'))
        return ('480' if 100<=n<480 else m.group('n2'))+m.group('post')
    return PRICE_RE.sub(rep,s)
def fix_install(s):
    for a,b in INSTALL_RULES: s=s.replace(a,b)
    return s
def fix(s): return fix_install(fix_prices(s))

# after the floor, "small from 480, regular from 480" is redundant -> one phrase
DUP_RE = re.compile(r'מצבר קטן(?: \(40 אמפר\))? (החל )?מ-480 (שקל|ש"ח|ש״ח|₪), מצבר רגיל(?: 45-50 אמפר)? (?:החל )?מ-480')
def fix_dups(s): return DUP_RE.sub(lambda m: 'מצבר רגיל '+(m.group(1) or '')+'מ-480', s)
def fix(s): return fix_dups(fix_install(fix_prices(s)))
