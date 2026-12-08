# -*- coding: utf-8 -*-
"""Homepage services section, both languages: three light cards, everything visible,
the whole card links to its service page (NN/g card guidance), hover only adds emphasis,
nothing changes size. Output icons show the files you get. Safe to re-run."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import REPO


def fileicon(fmt):
    return (f'<svg class="svo-ic svo-{fmt.lower()}" viewBox="0 0 28 34" aria-hidden="true">'
            f'<path d="M3 1h15l7 7v23a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2z" fill="#fff" stroke="currentColor" stroke-width="1.5"/>'
            f'<path d="M18 1v7h7" fill="none" stroke="currentColor" stroke-width="1.5"/>'
            f'<rect x="-1" y="17" width="24" height="10" rx="2" fill="currentColor"/>'
            f'<text x="11" y="24.6" text-anchor="middle">{fmt}</text></svg>')


C = {
    "he": dict(
        title='השירותים <span class="accent">שלנו</span>',
        sub="אפשר להזמין שירות נקודתי או לשלב כמה שירותים, בהתאם לצורכי הפרויקט.",
        more="לעמוד השירות", arrow="←", get="מקבלים",
        foot="לא בטוחים מה אתם צריכים? שלחו את מה שיש, ונגיד לכם.", cta="לשליחת תוכניות",
        rows=[
            dict(href="boq/", who="ליזמים, למנהלי פרויקטים ולקבלנים",
                 name="חישוב כמויות והכנת כתב כמויות למכרז",
                 line="כתב כמויות מוכן ליציאה למכרז ולקבלת הצעות.",
                 inc=["חישוב כמויות מהתוכניות והמפרטים, או בדיקת כתב קיים.",
                      "סעיפים לפי פרקי המפרט הכללי: תיאור, יחידה וכמות.",
                      "לכל כמות: החישוב וההפניה לתוכנית."],
                 out=[("XLSX", "כתב כמויות באקסל, מוכן לתמחור")],
                 extra=("boq-review/", "יש לכם כתב? בדיקת כתב כמויות")),
            dict(href="tender-management/", who="ליזמים, למזמיני עבודה ולמנהלי פרויקטים",
                 name="ניהול מכרזים והשוואת הצעות",
                 line="מריכוז מסמכי המכרז ועד המלצה על קבלן.",
                 inc=["ריכוז מסמכי המכרז ומענה לשאלות הבהרה.",
                      "השוואת ההצעות סעיף מול סעיף ומול האומדן.",
                      "סימון חוסרים, הסתייגויות ומחירים חריגים."],
                 out=[("XLSX", "השוואת הצעות"), ("PDF", "דוח עם המלצה")], extra=None),
            dict(href="cost-estimates/", who="ליזמים, למזמיני עבודה ולמנהלי פרויקטים",
                 name="אומדני עלויות מתכנון עד מכרז",
                 line="כמה הפרויקט יעלה, בכל שלב תכנון.",
                 inc=["אומדן ראשוני או מפורט, לפי שלב התכנון.",
                      "חלוקה לפי פרקים או מערכות, מול התקציב.",
                      "הנחות האומדן ובסיס התמחור, בכתב."],
                 out=[("XLSX", "אומדן לפי פרקים, מול התקציב")], extra=None),
        ]),
    "en": dict(
        title='Our <span class="accent">services</span>',
        sub="Order a single service or combine several, as the project needs.",
        more="Service details", arrow="→", get="You get",
        foot="Not sure which one you need? Send what you have and we’ll tell you.", cta="Send your drawings",
        rows=[
            dict(href="quantity-takeoff/", who="For owners, project managers and contractors",
                 name="Quantity takeoff & bill of quantities",
                 line="A bill of quantities ready to go out to bid.",
                 inc=["Takeoff from the drawings and specs, or a check of an existing one",
                      "Line items by CSI division: description, unit and quantity",
                      "The calculation and sheet reference behind every quantity"],
                 out=[("XLSX", "Excel BOQ, ready for bidders to price")],
                 extra=("estimate-review/", "Have an estimate? Get it reviewed")),
            dict(href="bid-management/", who="For owners, developers and project managers",
                 name="Bid management and leveling",
                 line="From the bid package to a recommended contractor.",
                 inc=["Bid package assembled and bidder questions answered",
                      "Bids leveled line by line and against the estimate",
                      "Gaps, exclusions and outlier prices flagged"],
                 out=[("XLSX", "Bid leveling"), ("PDF", "Report with a recommendation")], extra=None),
            dict(href="cost-estimates/", who="For owners, design teams and project managers",
                 name="Cost estimates from design to bid",
                 line="What the project will cost, at every design stage.",
                 inc=["Early or detailed estimate, matched to the design stage",
                      "Costs by division or system, against the budget",
                      "Basis of estimate: quantities, rates and assumptions"],
                 out=[("XLSX", "Estimate by division, against budget")], extra=None),
        ]),
}


def section(lang):
    c = C[lang]
    cards = ""
    for r in c["rows"]:
        outs = "".join(f'<li>{fileicon(f)}<span>{t}</span></li>' for f, t in r["out"])
        inc = "".join(f"<li>{t}</li>" for t in r["inc"])
        x = f'<a class="svk-x" href="{r["extra"][0]}">{r["extra"][1]}</a>' if r["extra"] else ""
        cards += f'''        <article class="svk">
          <p class="svk-who">{r["who"]}</p>
          <h3 class="svk-name"><a class="svk-a" href="{r["href"]}">{r["name"]}</a></h3>
          <p class="svk-ln">{r["line"]}</p>
          <ul class="srv-inc">{inc}</ul>
          <ul class="svo" aria-label="{c["get"]}">{outs}</ul>
          <div class="svk-foot"><span class="svk-more" aria-hidden="true">{c["more"]} <i>{c["arrow"]}</i></span>{x}</div>
        </article>
'''
    return f'''  <!-- ============ SERVICES ============ -->
  <section class="sec" id="services">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <h2 class="sec-title">{c['title']}</h2>
        </div>
        <p class="sec-sub">{c['sub']}</p>
      </div>
      <div class="svks">
{cards}      </div>
      <div class="svb-foot"><p>{c['foot']}</p><a class="btn btn-dark" href="#start">{c['cta']}</a></div>
'''

for lang, path in (("he", "he/index.html"), ("en", "index.html")):
    p = REPO / path
    s = p.read_text()
    s, n = re.subn(r'  <!-- ============ SERVICES ============ -->\n  <section class="sec" id="services">.*?(?=\n      <div class="sample-band")',
                   lambda m: section(lang).rstrip("\n"), s, count=1, flags=re.S)
    assert n == 1, path
    s = re.sub(r'<script src="[^"]*services\.js\?v=\d+"></script>\n?', "", s)
    p.write_text(s)
print("services ok")
