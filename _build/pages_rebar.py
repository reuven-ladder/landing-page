# -*- coding: utf-8 -*-
"""/rebar-takeoff/ and /he/rebar-takeoff/: rebar takeoff service + free rebar weight calculator.
Same section structure as the other service pages (pages_en.py / pages_services.py):
hero, logos, what it looks like, who, options, process, calculator, example, FAQ, intake.
The animated slab drawing and the calculator come from the co-founder draft (rebar/en.html, rebar/he.html);
their styles live in assets/rebar.css (scoped to .rb), scripts in assets/flow.js and assets/weight.js.
Titles and descriptions: rebar/{en,he}.json.
Run from _build/:  python3 pages_rebar.py   (then python3 seo_pass.py)"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import *

SRC = pathlib.Path(__file__).parent / "rebar"
SCRIPTS = ("intake.js?v=2", "he-interact.js?v=2", "weight.js?v=1", "flow.js?v=1")
clean = lambda x: re.sub(r"\s+", " ", re.sub(r"</?p[^>]*>", "", x)).strip()


def draft(lang):
    h = (SRC / f"{lang}.html").read_text()
    fig = re.search(r'<figure class="flow-art".*?</figure>', h, re.S).group(0)
    calc = re.search(r'<section[^>]*id="calculator".*?<p class="lead">.*?</p>(.*)</div>\s*</section>', h.split('id="scope"')[0], re.S).group(1)
    faq_sec = re.search(r'<section[^>]*id="faq".*?</section>', h, re.S).group(0)
    faqs = [(clean(q), clean(a)) for q, a in re.findall(r"<summary[^>]*>(.*?)</summary>(.*?)</details>", faq_sec, re.S)]
    meta = json.loads((SRC / f"{lang}.json").read_text())
    calc = re.sub(r'\s*<a class="lp-text-link" href="#start">.*?</a>', '', calc)
    return fig, calc, faqs, meta


def who(items):
    return '      <div class="uc uc-4">' + "".join(f'<article><span class="who">{w}</span><h3>{h}</h3><p>{d}</p></article>' for w, h, d in items) + "</div>"


def options(items):
    cells = "".join(f'<div class="opt{" opt-main" if m else ""}"><span class="k">{k}</span><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for k, h, li, m in items)
    return f'      <div class="opts opts-3">{cells}</div>'


def how(stp, send, send_title):
    ol = "".join(f"<li><h3>{h}</h3><p>{d}</p></li>" for h, d in stp)
    return f'''      <div class="how">
        <ol class="hproc">{ol}</ol>
        <aside class="send"><h3>{send_title}</h3><ul>{"".join(f"<li>{x}</li>" for x in send)}</ul></aside>
      </div>'''


def show(fig, gets):
    li = "".join(f"<li><h3>{h}</h3><p>{d}</p></li>" for h, d in gets)
    return f'''      <div class="rb"><div class="lp-rebar rb-show">
        {fig}
        <ul class="rb-get">{li}</ul>
      </div></div>'''


LOGOS = [("yorke-construction-corporation", "Yorke Construction Corporation"), ("glynn-group", "Glynn Group"), ("lema-construction", "LEMA Construction"),
         ("romsdahl-companies", "Romsdahl Companies"), ("ador-builders", "ADOR Builders"), ("ice-group-of-companies", "ICE Group of Companies"),
         ("matotah", "Matotah"), ("central-valley-hardware", "Central Valley Hardware"), ("artisan-design", "Artisan Design"), ("elysium", "Elysium")]


def logos(p, label, aria):
    imgs = "".join(f'<img src="{link(p, "assets/logos/" + f + ".png")}" alt="{a}" loading="lazy" />' for f, a in LOGOS)
    return f'''  <section class="svc-logos" aria-label="{aria}">
    <div class="wrap"><p class="sec-label">{label}</p><div class="logo-row">{imgs}</div></div>
  </section>'''


HEAD = lambda p: f'\n  <link rel="stylesheet" href="{link(p, "assets/rebar.css?v=6")}" />'

# ---------------------------------------------------------------- English
P = "rebar-takeoff/"
CR = [("", "Ladder"), (P, "Rebar takeoff")]
fig, calc, FAQ, meta = draft("en")
main = hero(P, CR, 'Rebar takeoffs by element and bar size, <span class="accent">traced to the structural drawings</span>',
            "Price reinforcing steel from a reviewed Excel takeoff. Every bar count, size and length lists its drawing, detail and revision, so supplier quotes compare on the same basis.",
            '<a class="btn btn-dark btn-lg" href="#start" data-need="Rebar takeoff">Send the set for a quote <span class="arr">→</span></a>'
            '<a class="btn btn-outline btn-lg" href="#calculator">Rebar weight calculator</a>')
main += logos(P, "Estimating for", "Clients")
main += sec("deliverable", "What it looks like", "Each bar traced from the drawing to the quantity",
            "An illustrative slab detail: the drawing, the measured bars, and the line they become in the bill of quantities.",
            show(fig, [("Excel takeoff", "Quantities by element and bar size, in the agreed units."),
                       ("Sources", "Drawing, detail and revision for each calculation."),
                       ("Assumptions", "Missing details and allowances for laps, anchorage and waste."),
                       ("Review", "An estimator checks quantities and assumptions before delivery.")]) + f'\n      <p class="fig-cap">A full deliverable, with the report, Excel and marked takeoff: <a href="{link(P, "sample/")}">see the sample</a>.</p>', tint=True)
main = for_line(main, 'For general contractors, concrete and rebar subs, and owner’s reps checking reinforcing bids.')
main += sec("calculator", "Free tool", "Rebar weight calculator", "Enter the length and count for each bar size. Totals update as you type.",
            f'      <div class="rb"><div class="weight">{calc}</div></div>', tint=True)
main += faq_html([FAQ[i] for i in (0, 1, 4, 5, 7) if i < len(FAQ)], "Questions about rebar takeoffs", lang="en")
main += intake('Request a <span class="accent">rebar takeoff.</span>', "Send the structural drawings, the elements to measure and your deadline. We’ll come back with scope, fee and delivery date.", lang="en")
page(P, meta["title"], meta["desc"], main,
     [service_ld(P, "Rebar takeoff", "Rebar takeoffs by element and bar size, checked against the structural drawings, in Excel.", "Rebar takeoff"),
      crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS, extra_head=HEAD(P))
print(P, len(FAQ), "faqs")

# ---------------------------------------------------------------- Hebrew
P = "he/rebar-takeoff/"
CR = [("he/", "Ladder"), (P, "חישובי ברזל")]
fig, calc, FAQ, meta = draft("he")
main = hero(P, CR, 'חישובי ברזל לפי אלמנט וקוטר, <span class="accent">מול תוכניות הקונסטרוקציה</span>',
            "חישוב כמויות ברזל זיון מתוכניות הקונסטרוקציה, בקובץ אקסל בדוק. לכל כמות מצוינים התוכנית, הפרט והמהדורה, כך שאפשר לתמחר את השלד ולהשוות הצעות ספקים על אותו בסיס.",
            '<a class="btn btn-dark btn-lg" href="#start" data-need="חישובי ברזל">שלחו תוכניות להצעת מחיר <span class="arr">←</span></a>'
            '<a class="btn btn-outline btn-lg" href="#calculator">מחשבון משקל ברזל</a>')
main += logos(P, "לקוחות שעבדו איתנו", "לקוחות")
main += sec("deliverable", "איך זה נראה", 'כל מוט, מהתוכנית <span class="accent">ועד הכמות.</span>',
            "פרט תקרה להמחשה: התוכנית, המוטות שנמדדו והשורה שהם הופכים אליה בכתב הכמויות.",
            show(fig, [("כתב כמויות ברזל באקסל", "פירוט לפי אלמנט וקוטר ביחידות המידה שסוכמו."),
                       ("מקורות", "הפניה לתוכנית, לפרט ולמהדורה בכל חישוב."),
                       ("הנחות חישוב", "פרטים חסרים והנחות לגבי חפיפות, עיגונים ופחת."),
                       ("בדיקת כמויות ברזל", "כמאי בודק את הכמויות וההנחות לפני המסירה.")]) + f'\n      <p class="fig-cap">תוצר מלא, עם דוח, אקסל ותוכניות מסומנות: <a href="{link(P, "he/sample/")}">לכתב הכמויות לדוגמה</a>.</p>', tint=True)
main = for_line(main, 'לקבלנים ראשיים, לקבלני שלד וברזלנים, ולמפקחים שבודקים הצעות לעבודות זיון.')
main += sec("calculator", "כלי חינמי", 'מחשבון <span class="accent">משקל ברזל.</span>', "מזינים אורך ומספר מוטות לכל קוטר. הסכום מתעדכן תוך כדי הקלדה.",
            f'      <div class="rb"><div class="weight">{calc}</div></div>', tint=True)
main += faq_html([FAQ[i] for i in (0, 1, 4, 5, 7) if i < len(FAQ)], 'שאלות <span class="accent">על חישובי ברזל</span>')
main += intake('לקבלת הצעה <span class="accent">לחישובי ברזל.</span>', "שלחו את תוכניות הקונסטרוקציה, האלמנטים לחישוב ומועד היעד. נחזור עם היקף, שכר טרחה ומועד מסירה.")
page(P, meta["title"], meta["desc"], main,
     [service_ld(P, "חישובי ברזל", "חישובי ברזל לפי אלמנט וקוטר, מול תוכניות הקונסטרוקציה, באקסל.", "חישובי ברזל"),
      crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS, extra_head=HEAD(P))
print(P, len(FAQ), "faqs")
