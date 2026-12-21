# -*- coding: utf-8 -*-
"""Home page, both languages: services as the scroll-driven drawing → takeoff → estimate → bids
animation from the co-founder draft, a real-project proof block, a short "how we check" block,
and a short FAQ. Patches index.html and he/index.html in place (the home HTML is hand-edited,
there is no full generator). Safe to re-run: each step skips if already applied.
Run from _build/:  python3 home_flow.py   (then python3 seo_pass.py)"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import REPO

DRAFT = pathlib.Path("/Users/reuvenamar/Downloads/Ladder 2")
SRC = pathlib.Path(__file__).parent / "home"

C = {
    "en": dict(
        path="index.html", pre="",
        lede_old='<span class="t-long">From your drawings and specifications. AI tools we built read every sheet; our cost professionals check every number.</span>',
        lede_new='<span class="t-long">Quantity takeoffs, bills of quantities and cost estimates for contractors, owners and developers in the US and Israel. AI tools we built read every sheet; our cost professionals review every number before delivery.</span>',
        svc_head='<h2 class="sec-title">Our <span class="accent">services</span></h2><p class="sec-sub">Order a single service or combine several, as the project needs.</p>',
        fixes=[("Understand cost drivers and trades are over budget in every phase of design.", "See what drives cost and which trades run over budget, at every design stage.")],
        proof=dict(kicker="Real project · Commercial renovation", title='Restaurant remodel in Florida',
                   sub="A contractor-ready quantity takeoff from an 18-sheet permit set and a scope letter. Conflicting requirements and incomplete details were documented before pricing.",
                   nums=[("2,650 SF", "Restaurant remodel"), ("348", "BOQ line items"), ("81", "Clarification questions")],
                   href="sample/", btn="View the case study and files", img="marked-en.jpg", alt="Marked drawing from the Florida restaurant remodel takeoff",
                   cap="Marked drawing from the actual quantity takeoff"),
        how=None,
        faq=[
            ("What does Ladder do?", "Ladder is a construction cost estimating firm. We prepare quantity takeoffs and bills of quantities, cost estimates, rebar takeoffs and bid leveling for contractors, owners, developers and design teams in the US and Israel."),
            ("Is Ladder software or a service?", "A service. You don’t install or learn anything: you send the drawings and get finished deliverables in Excel and PDF. Our own AI tools read the documents and measure; our cost professionals price the work and review it before delivery."),
            ("Do you work in the US and in Israel?", "Yes. Each market in its own units, currency and standards: square feet, dollars and CSI MasterFormat or UniFormat in the US; square meters, shekels, the Israeli general specification chapters and price books such as Dekel or Binarit in Israel. We work in English and Hebrew."),
            ("What’s the difference between a bill of quantities and an estimate?", "A bill of quantities lists the work items, units and quantities. An estimate adds prices and cost. You can order a bill of quantities without prices to collect bids, or combine it with an estimate."),
            ("What documents do you need?", "PDF drawings, specifications and any existing bill of quantities, with a short description of the work and the deadline. Not sure what you have is enough? Send it and we’ll tell you."),
            ("How much does it cost and how long does it take?", "We set a fixed fee and a delivery date after reviewing the documents and scope, and agree both with you before work starts."),
        ]),
    "he": dict(
        path="he/index.html", pre="../",
        lede_old='<p class="lede">חברה מודרנית להנדסה כלכלית. אנו מספקים שירותי כמאות וניהול מכרזים, יחד עם <span class="nw">כמאים</span> וסוכני AI.</p>',
        lede_new='<p class="lede">כתבי כמויות, אומדני עלות וניהול מכרזים לקבלנים, ליזמים ולמזמיני עבודה בישראל ובארה״ב. כלי AI שפיתחנו קוראים כל תוכנית, והכמאים שלנו בודקים כל סעיף לפני המסירה.</p>',
        svc_head='<h2 class="sec-title">השירותים <span class="accent">שלנו</span></h2><p class="sec-sub">אפשר להזמין שירות נקודתי או לשלב כמה שירותים, בהתאם לצורכי הפרויקט.</p>',
        fixes=[],
        proof=dict(kicker="פרויקט אמיתי · שיפוץ מבנה ציבורי", title='בדיקת כתב כמויות למבנה ציבורי',
                   sub="השוואת כתב הכמויות של המזמין למדידה עצמאית של Ladder, עם תיעוד פערים, הנחות ומסמכים חסרים לפני התמחור.",
                   nums=[("109", "שורות בכתב העצמאי"), ("32", "שורות עם פערים בכמויות"), ("51", "שורות מוסכמות")],
                   href="sample/", btn="לקבצים המלאים", img="marked-he.jpg", alt="תוכנית מסומנת מתוך בדיקת כתב הכמויות במבנה ציבורי",
                   cap="תוכנית מסומנת מתוך הפרויקט (פרטים מזהים הושחרו)"),
        how=None,
        faq=[
            ("מה Ladder עושה?", "Ladder הוא משרד כמאות והנדסת עלויות. אנחנו מכינים כתבי כמויות, אומדני עלות, חישובי ברזל וניהול מכרזים והשוואת הצעות לקבלנים, ליזמים, למזמיני עבודה ולמתכננים בישראל ובארה״ב."),
            ("אילו כלי AI מתאימים לתמחור עבודות בנייה בישראל?", "כלי שקורא תוכניות בעברית, עובד לפי פרקי המפרט הכללי ומאפשר תמחור לפי מחירון דקל, בינארית או מחירים שלכם. ב-Ladder כלי ה-AI שפיתחנו קוראים ומודדים, וכמאי בודק ומתמחר. אתם מקבלים כתב כמויות או אומדן מוכנים, בלי להתקין תוכנה."),
            ("אתם עובדים בישראל ובארה״ב?", "כן. כל שוק ביחידות, במטבע ובתקנים שלו: מ״ר, ₪ ופרקי המפרט הכללי, עם מחירון דקל, בינארית או מקורות תמחור אחרים בישראל; sqft, $ ו-CSI MasterFormat בארה״ב. העבודה בעברית ובאנגלית."),
            ("מה ההבדל בין כתב כמויות לאומדן?", "כתב כמויות מפרט את סעיפי העבודה, יחידות המידה והכמויות. אומדן מוסיף הערכת מחירים ועלות. אפשר להזמין כתב כמויות ללא מחירים לצורך קבלת הצעות, או לשלב אותו עם אומדן."),
            ("אילו מסמכים צריך להעביר?", "תוכניות PDF, מפרטים וכתב כמויות, ככל שקיימים, לצד תיאור העבודה ומועד ההגשה. לא בטוחים שזה מספיק? שלחו את מה שיש ונגיד לכם."),
            ("כמה זה עולה וכמה זמן זה לוקח?", "שכר הטרחה ומועד המסירה נקבעים לאחר בחינת החומר והיקף העבודה, ומסוכמים איתכם לפני תחילת העבודה."),
        ]),
}


def flow_section(lang, c, old):
    """Our service cards (from the current home) in a 2x2 grid, then the real-project block."""
    cards = re.findall(r'<article class="svk">.*?</article>', old, re.S)
    m = c["proof"]
    return f'''  <!-- ============ SERVICES ============ -->
  <section class="sec" id="services">
    <div class="wrap">
      <div class="sec-head">
        <div>{c["svc_head"].split("<p")[0]}</div>
        <p class="sec-sub">{re.search(r'<p class="sec-sub">(.*?)</p>', c["svc_head"]).group(1)}</p>
      </div>
      <div class="svks">
{chr(10).join("        " + k for k in cards)}
      </div>
    </div>
  </section>

  <!-- ============ PROOF ============ -->
  <section class="sec tint" id="sample">
    <div class="wrap pcase">
      <div class="pcase-txt">
        <p class="sec-label">{m["kicker"]}</p>
        <h2 class="pcase-title">{m["title"]}</h2>
        <p class="pcase-sub">{m["sub"]}</p>
        <ul class="pcase-nums">{"".join(f"<li><b><bdi>{n}</bdi></b><span>{t}</span></li>" for n, t in m["nums"])}</ul>
        <a class="btn btn-outline" href="{m["href"]}">{m["btn"]}</a>
      </div>
      <figure class="pcase-fig"><img src="{c["pre"]}assets/{m["img"]}" alt="{m["alt"]}" loading="lazy" /><figcaption>{m["cap"]}</figcaption></figure>
    </div>
  </section>
'''


def faq_block(c):
    return "".join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in c["faq"])


for lang, c in C.items():
    p = REPO / c["path"]
    s = p.read_text()
    s = s.replace(c["lede_old"], c["lede_new"])
    if 'class="wrap pcase"' not in s:
        s, n = re.subn(r'  <!-- ============ SERVICES ============ -->.*?<section class="sec tint" id="clients">.*?</section>\n',
                       lambda m: flow_section(lang, c, m.group(0)), s, count=1, flags=re.S)
        assert n == 1, (lang, "services")
    how = (SRC / f"how_{lang}.html").read_text()
    if 'class="crew"' not in s:
        s, n = re.subn(r'  <section class="sec[^"]*" id="how">.*?</section>', lambda m: how, s, count=1, flags=re.S)
        assert n == 1, (lang, "how")
    s, n = re.subn(r'(<section class="sec" id="faq">.*?<div class="faq">).*?(</div>\s*</div>\s*</section>)',
                   lambda m: m.group(1) + "\n        " + faq_block(c) + "\n      " + m.group(2), s, count=1, flags=re.S)
    assert n == 1, (lang, "faq")
    # FAQPage schema in sync with the visible questions
    def fix_ld(m):
        d = json.loads(m.group(1))
        nodes = d.get("@graph", [d])
        for nd in nodes:
            if nd.get("@type") == "FAQPage":
                nd["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in c["faq"]]
        return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n  </script>'
    s = re.sub(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', fix_ld, s, flags=re.S)
    s = re.sub(r'<script src="[^"]*workflow\.js\?v=\d+"></script>\n?', '', s)
    if "crew.js" not in s:
        s = s.replace('</body>', f'<script src="{c["pre"]}assets/crew.js?v=3"></script>\n</body>')
    s = re.sub(r'<script defer src="[^"]*flow\.js\?v=\d+"></script>\n?', '', s)
    s = re.sub(r'  <link rel="stylesheet" href="[^"]*rebar\.css\?v=\d+" />\n', '', s)
    p.write_text(s)
    print(lang, "home ok")
