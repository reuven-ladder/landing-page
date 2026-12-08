# -*- coding: utf-8 -*-
"""Shared chrome for the generated pages of getladder.ai, Hebrew and English:
head (with hreflang pairs), header, footer, intake form and schema helpers.
Links are written relative so the site works from any folder."""
import json, os, pathlib, re

REPO = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://getladder.ai"
TODAY = "2026-12-05"
HERE = pathlib.Path(__file__).parent
FORMS = {"he": (HERE / "intake_form.html").read_text(), "en": (HERE / "intake_form_en.html").read_text()}

# Hebrew page <-> English page. Pairs get hreflang alternates and the language switch goes to the pair.
PAIRS = {
    "he/": "", "he/boq/": "quantity-takeoff/", "he/boq-review/": "estimate-review/", "he/cost-estimates/": "cost-estimates/",
    "he/tender-management/": "bid-management/", "he/sample/": "sample/", "he/guides/": "guides/",
    "he/guides/tender-boq-checklist/": "guides/bid-set-checklist/", "he/guides/boq-cost-and-timing/": "guides/estimate-cost-and-timing/",
    "he/guides/plan-spec-boq-conflicts/": "guides/drawing-spec-conflicts/", "he/approach/": "approach/", "he/company/": "company/",
}
EN2HE = {v: k for k, v in PAIRS.items()}


def lang_of(p):
    return "he" if p.startswith("he/") else "en"


def alt_of(p):
    return PAIRS.get(p) if lang_of(p) == "he" else EN2HE.get(p)


def rel(frm, to):
    """frm, to: site paths like 'he/boq/' or 'assets/x.css' ('' is the site root)."""
    if to == "":
        return "../" * frm.count("/") or "./"
    d = os.path.relpath(to if not to.endswith("/") else to + "index.html", frm.rstrip("/") or ".")
    if d.endswith("index.html"):
        d = d[: -len("index.html")] or "./"
    return d


def link(frm, to):
    if to.startswith(("http", "mailto", "tel")):
        return to
    path, hashmark, frag = to.partition("#")
    if path == "" and hashmark:
        return "#" + frag
    r = rel(frm, path)
    return r + ("#" + frag if frag else "")


L = {
    "he": dict(dir="rtl", home="he/", nav=[("he/boq/", "כתב כמויות"), ("he/#services", "שירותים"), ("he/sample/", "דוגמה"), ("he/approach/", "איך אנחנו עובדים"), ("he/guides/", "מדריכים"), ("he/#about", "אודות")],
               cta="לקבלת הצעת מחיר", menu="תפריט", main="ראשי", lang_label="שפה", home_label="Ladder דף הבית",
               loc="ישראל · ארה״ב", foot_brand="חברה להנדסה כלכלית מודרנית: שירותי כמאות וניהול מכרזים, עם טובי הכמאים בארץ וסוכני AI.", phone=("+972524732842", "+972-52-473-2842"),
               foot=[("שירותים", [("he/boq/", "הכנת כתב כמויות"), ("he/boq-review/", "בדיקת כתב כמויות"), ("he/cost-estimates/", "אומדני עלות"), ("he/tender-management/", "ניהול מכרזים והשוואת הצעות")]),
                     ("מדריכים", [("he/guides/tender-boq-checklist/", "מה צריך להעביר להכנת כתב כמויות"), ("he/guides/boq-cost-and-timing/", "כמה עולה כתב כמויות"), ("he/guides/plan-spec-boq-conflicts/", "תוכנית, מפרט וכתב כמויות לא תואמים"), ("he/sample/", "כתב כמויות לדוגמה באקסל")]),
                     ("Ladder", [("he/approach/", "איך אנחנו עובדים עם AI"), ("he/#about", "אודות"), ("he/#faq", "שאלות נפוצות"), ("he/company/#careers", "קריירה"), ("https://www.linkedin.com/company/ladder-ai/", "LinkedIn")])],
               legal=("מדיניות פרטיות", "תנאי שימוש"), crumbs="פירורי לחם", locale="he_IL", talk="מעדיפים לדבר?", book="לתיאום שיחה", arrow="←",
               write="אפשר גם לכתוב ל-", call="או להתקשר ל-", toc="בעמוד הזה", tldr="בקצרה", read="לקריאה", updated="Ladder · משרד כמאות · עודכן בדצמבר 2026",
               intake_title='שלחו תוכניות, <span class="accent">קבלו הצעה.</span>', intake_sub="ספרו לנו על הפרויקט והוסיפו קישור לתיקיית התוכניות. נחזור עם היקף, שכר טרחה ומועד מסירה.",
               faq_title='שאלות <span class="accent">נפוצות</span>'),
    "en": dict(dir="ltr", home="", nav=[("quantity-takeoff/", "Takeoff & BOQ"), ("#services", "Services"), ("sample/", "Sample"), ("approach/", "How we work"), ("guides/", "Guides"), ("#about", "About")],
               cta="Get a quote", menu="Menu", main="Main", lang_label="Language", home_label="Ladder home",
               loc="United States · Israel", foot_brand="A cost estimating firm with its own AI: quantity takeoffs, estimates and bid management.", phone=("+18455700597", "+1 (845) 570-0597"),
               foot=[("Services", [("quantity-takeoff/", "Quantity takeoff & BOQ"), ("estimate-review/", "Estimate & takeoff review"), ("cost-estimates/", "Cost estimates"), ("bid-management/", "Bid management & leveling")]),
                     ("Guides", [("guides/bid-set-checklist/", "What to send for a takeoff"), ("guides/estimate-cost-and-timing/", "What an estimate costs"), ("guides/drawing-spec-conflicts/", "When drawings and specs disagree"), ("sample/", "Sample estimate")]),
                     ("Ladder", [("approach/", "How we work with AI"), ("#about", "About"), ("faq/", "FAQ"), ("company/#careers", "Careers"), ("https://www.linkedin.com/company/ladder-ai/", "LinkedIn")])],
               legal=("Privacy Policy", "Terms of Use"), crumbs="Breadcrumb", locale="en_US", talk="Prefer to talk?", book="Book a call", arrow="→",
               write="You can also email ", call="or call ", toc="On this page", tldr="In short", read="Read", updated="Ladder · cost estimating firm · updated December 2026",
               intake_title='Send the set, <span class="accent">get a quote.</span>', intake_sub="Tell us about the project and add a link to the drawings. We’ll come back with scope, fee and delivery date.",
               faq_title='Common <span class="accent">questions</span>'),
}
# English "#about" etc. live on the home page
def _home(lang, to):
    if lang == "en" and to.startswith("#"):
        return to  # resolved against home by caller
    return to


def navlink(p, to):
    lang = lang_of(p)
    if lang == "en" and to.startswith("#"):
        return link(p, "") + to if p != "" else to
    return link(p, to)


def header(p, cta="#start"):
    c = L[lang_of(p)]
    items = []
    for to, label in c["nav"]:
        cur = ' aria-current="page"' if to == p else ""
        items.append(f'<a href="{navlink(p, to)}"{cur}>{label}</a>')
    alt = alt_of(p)
    if lang_of(p) == "he":
        sw = f'<span class="lang" aria-label="{c["lang_label"]}" dir="ltr"><a href="{link(p, alt if alt is not None else "")}" hreflang="en" lang="en">EN</a><b aria-current="true">עברית</b></span>'
    else:
        sw = f'<span class="lang" aria-label="{c["lang_label"]}"><b aria-current="true">EN</b><a href="{link(p, alt if alt is not None else "he/")}" hreflang="he" lang="he">עברית</a></span>'
    brand_dir = ' dir="ltr"' if c["dir"] == "rtl" else ""
    return f'''<header class="site-header">
  <div class="topbar">
    <a class="brand" href="{link(p, c['home'])}" aria-label="{c['home_label']}"{brand_dir}>Ladder<span class="accent">.</span></a>
    <button class="burger" id="burger" aria-label="{c['menu']}" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="{c['main']}">
      {(chr(10) + '      ').join(items)}
      {sw}
      <span class="btns">
        <a class="btn btn-dark btn-sm" href="{cta}">{c['cta']}</a>
      </span>
    </nav>
  </div>
</header>'''


def footer(p):
    c = L[lang_of(p)]
    cols = ""
    for h, items in c["foot"]:
        lis = "".join(f'<li><a href="{navlink(p, t)}"' + (' target="_blank" rel="noopener"' if t.startswith("http") else "") + f'>{l}</a></li>' for t, l in items)
        cols += f'<div><h4>{h}</h4><ul>{lis}</ul></div>'
    tel, tel_txt = c["phone"]
    return f'''<footer class="site-footer">
  <div class="panel">
    <div class="foot-grid foot-he">
      <div class="foot-brand">
        <a class="brand" href="{link(p, c['home'])}" dir="ltr">Ladder<span class="accent">.</span></a>
        <p>{c['foot_brand']}</p>
        <p>{c['loc']}</p>
        <p><a href="mailto:office@getladder.ai">office@getladder.ai</a><br/><a href="tel:{tel}" dir="ltr">{tel_txt}</a></p>
      </div>
      {cols}
    </div>
    <div class="foot-base">
      <span>© <span id="year">2026</span> Ladder</span>
      <span><a href="{link(p, 'privacy-policy/')}">{c['legal'][0]}</a> · <a href="{link(p, 'terms-of-use/')}">{c['legal'][1]}</a></span>
    </div>
  </div>
</footer>'''


def intake(title=None, sub=None, lang="he"):
    c = L[lang]
    tel, tel_txt = c["phone"]
    return f'''  <section class="sec" id="start">
    <div class="wrap">
      <div class="lead">
        <div>
          <h2 class="sec-title">{title or c['intake_title']}</h2>
          <p class="sec-sub">{sub or c['intake_sub']}</p>
          <p class="alt-cta">{c['talk']} <a class="btn btn-outline btn-sm" href="https://calendar.app.google/ddxDKCrxcTo2gX5bA" target="_blank" rel="noopener">{c['book']} <span class="arr">{c['arrow']}</span></a></p>
          <p class="contact-alt">{c['write']}<a href="mailto:office@getladder.ai">office@getladder.ai</a> {c['call']}<a href="tel:{tel}" dir="ltr">{tel_txt}</a>.</p>
        </div>
        <div class="form">
{FORMS[lang]}
        </div>
      </div>
    </div>
  </section>'''


GA = '''  <!-- Google Analytics (GA4) -->
  <script>
    var GA_ID = 'G-2SN38LE7MF';
    (function(){
      var s = document.createElement('script'); s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
      document.head.appendChild(s);
    })();
    window.dataLayer = window.dataLayer || [];
    function gtag(){ dataLayer.push(arguments); }
    gtag('js', new Date());
    gtag('config', GA_ID);
  </script>'''


def hreflang_tags(p):
    alt = alt_of(p)
    if alt is None:
        return f'  <link rel="alternate" hreflang="{lang_of(p)}" href="{SITE}/{p}" />'
    he, en = (p, alt) if lang_of(p) == "he" else (alt, p)
    return (f'  <link rel="alternate" hreflang="en" href="{SITE}/{en}" />\n'
            f'  <link rel="alternate" hreflang="he" href="{SITE}/{he}" />\n'
            f'  <link rel="alternate" hreflang="x-default" href="{SITE}/{en}" />')


def crumbs_html(p, crumbs):
    out = []
    for i, (to, label) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            out.append(f'<li aria-current="page">{label}</li>')
        else:
            out.append(f'<li><a href="{link(p, to)}">{label}</a></li>')
    return f'<ol class="crumbs" aria-label="{L[lang_of(p)]["crumbs"]}">' + "".join(out) + "</ol>"


def crumbs_ld(crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": l, "item": f"{SITE}/{t}"} for i, (t, l) in enumerate(crumbs)]}


def faq_ld(p, faqs):
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@type": "FAQPage", "@id": f"{SITE}/{p}#faq", "inLanguage": lang_of(p), "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}


def faq_html(faqs, title=None, sub="", lang="he"):
    items = "".join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in faqs)
    return f'''  <section class="sec tint" id="faq">
    <div class="wrap split top">
      <div><h2 class="sec-title">{title or L[lang]['faq_title']}</h2>{f'<p class="sec-sub">{sub}</p>' if sub else ''}</div>
      <div class="faq faq-card">{items}</div>
    </div>
  </section>'''


def page(p, title, desc, main, ld=(), og_title=None, scripts=("intake.js?v=2",), extra_head="", js_class=False, cta="#start"):
    lang = lang_of(p)
    c = L[lang]
    a = lambda x: link(p, "assets/" + x)
    graph = {"@context": "https://schema.org", "@graph": list(ld)}
    scr = "".join(f'<script src="{a(s)}"></script>\n' for s in scripts)
    fonts = "family=Wix+Madefor+Display:wght@500;600;700&family=Wix+Madefor+Text:wght@400;500;600;700" + ("&family=Heebo:wght@400;500;600;700" if lang == "he" else "") + "&family=JetBrains+Mono:wght@500;600;700"
    rtl = f'\n  <link rel="stylesheet" href="{a("rtl.css?v=8")}" />' if lang == "he" else ""
    html = f'''<!DOCTYPE html>
<html lang="{lang}" dir="{c['dir']}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
{GA}
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#fafaf7" />
  <link rel="canonical" href="{SITE}/{p}" />
{hreflang_tags(p)}
  <meta property="og:title" content="{og_title or title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="{c['locale']}" />
  <meta property="og:url" content="{SITE}/{p}" />
  <meta property="og:image" content="{SITE}/assets/og.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" type="image/png" sizes="32x32" href="{a('favicon-32.png')}" />
  <link rel="apple-touch-icon" sizes="180x180" href="{a('apple-touch-icon.png')}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{a('site.css?v=7')}" />
  <link rel="stylesheet" href="{a('world.css?v=22')}" />{rtl}
  <link rel="stylesheet" href="{a('he-pages.css?v=8')}" />
{"  <script>document.documentElement.classList.add('js')</script>" if js_class else ""}{extra_head}
  <script type="application/ld+json">
{json.dumps(graph, ensure_ascii=False, indent=1)}
  </script>
</head>
<body>

{header(p, cta)}

<main id="top">
{main}
</main>

{footer(p)}

{scr}<script src="{a('site.js?v=3')}"></script>
</body>
</html>
'''
    out = REPO / p / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    return out


def service_ld(p, name, desc, stype):
    area = {"@type": "Country", "name": "Israel"} if lang_of(p) == "he" else [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "Canada"}]
    return {"@type": "Service", "@id": f"{SITE}/{p}#service", "name": name, "serviceType": stype, "description": desc,
            "provider": {"@id": f"{SITE}/#org"}, "areaServed": area,
            "availableLanguage": [lang_of(p)], "url": f"{SITE}/{p}"}


def article_ld(p, headline, desc):
    return {"@type": "Article", "@id": f"{SITE}/{p}#article", "headline": headline, "description": desc,
            "inLanguage": lang_of(p), "datePublished": TODAY, "dateModified": TODAY, "url": f"{SITE}/{p}",
            "author": {"@id": f"{SITE}/#org"}, "publisher": {"@id": f"{SITE}/#org"},
            "mainEntityOfPage": f"{SITE}/{p}"}


def hero(p, crumbs, h1, lede, ctas="", facts=(), extra=""):
    f = ('<ul class="hp-facts">' + "".join(f"<li>{x}</li>" for x in facts) + "</ul>") if facts else ""
    return f'''  <section class="hp-hero">
    <div class="wrap">
      {crumbs_html(p, crumbs)}
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      {f'<div class="cta-row">{ctas}</div>' if ctas else ''}
      {f}{extra}
    </div>
  </section>'''


def sec(id_, label, title, sub, body, tint=False):
    return f'''  <section class="sec{' tint' if tint else ''}" id="{id_}">
    <div class="wrap">
      <div class="sec-head">
        <div>{f'<p class="sec-label">{label}</p>' if label else ''}<h2 class="sec-title">{title}</h2></div>
        {f'<p class="sec-sub">{sub}</p>' if sub else ''}
      </div>
{body}
    </div>
  </section>'''


WHY = {
    "he": ("למה Ladder", 'חברה להנדסה כלכלית <span class="accent">מודרנית.</span>', "ה-AI שפיתחנו עושה את מה שאדם לא מספיק בשבוע מכרז. הכמאים שלנו עושים את מה שתוכנה לא יכולה.", [
        ("כל גיליון נקרא", "סוכני ה-AI שלנו קוראים את כל התוכניות, המפרטים והמהדורות, ושומרים רשימה של מה נקרא ומה הוצא ולמה."),
        ("כל כמות עם מקור", "לכל שורה בכתב יש גיליון, מהדורה וחישוב. אפשר לבדוק אותנו בלי לבקש."),
        ("כמאי אחראי", "כמאי/ת מוביל/ה כל פרויקט, מכריע/ה, בודק/ת לפני המסירה, ושמו/ה מופיע בהצעה."),
        ("מהר יותר, לא רזה יותר", "המדידה מהירה, אז הזמן הולך לבדיקה, לשאלות ההבהרה ולתמחור."),
    ], "he/approach/", "איך אנחנו עובדים עם AI"),
    "en": ("Why Ladder", 'An estimating firm <span class="accent">with its own AI.</span>', "Our AI does what no one has time for in bid week. Our cost professionals do what software can’t.", [
        ("Every sheet read", "Our AI agents read every drawing, spec section and addendum, and keep a list of what was read, used or set aside, and why."),
        ("Every quantity sourced", "Each line points to its sheet, revision and calculation. Check us without asking."),
        ("A professional owns it", "A cost professional leads each project, makes the calls, reviews before delivery, and is named in your proposal."),
        ("Faster, not thinner", "Measuring is fast, so the time goes into review, RFIs and pricing."),
    ], "approach/", "How we work with AI"),
}


def why_block(p, tint=False):
    label, title, sub, items, to, more = WHY[lang_of(p)]
    cells = "".join(f'<div><span class="k">0{i+1}</span><h3>{h}</h3><p>{d}</p></div>' for i, (h, d) in enumerate(items))
    body = f'''      <div class="cols why">{cells}</div>
      <p style="margin-top:1.2rem"><a class="link-arrow" href="{link(p, to)}">{more} {L[lang_of(p)]['arrow']}</a></p>'''
    return sec("why", label, title, sub, body, tint)
