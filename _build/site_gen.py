# -*- coding: utf-8 -*-
"""Shared chrome for the generated pages of getladder.ai, Hebrew and English:
head (with hreflang pairs), header, footer, intake form and schema helpers.
Links are written relative so the site works from any folder."""
import json, os, pathlib, re

REPO = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://getladder.ai"
TODAY = "2026-12-13"
HERE = pathlib.Path(__file__).parent
FORMS = {"he": (HERE / "intake_form.html").read_text(), "en": (HERE / "intake_form_en.html").read_text()}

# Hebrew page <-> English page. Pairs get hreflang alternates and the language switch goes to the pair.
PAIRS = {
    "he/": "", "he/boq/": "quantity-takeoff/", "he/cost-estimates/": "cost-estimates/",
    "he/tender-management/": "bid-management/", "he/sample/": "sample/", "he/guides/": "guides/",
    "he/guides/tender-bid-comparison/": "guides/bid-leveling/", "he/guides/boq-cost-and-timing/": "guides/estimate-cost-and-timing/",
    "he/guides/plan-spec-boq-conflicts/": "guides/drawing-spec-conflicts/", "he/approach/": "approach/", "he/company/": "company/", "he/rebar-takeoff/": "rebar-takeoff/",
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
    "he": dict(dir="rtl", home="he/", nav=[("he/#services", "שירותים"), ("he/sample/", "דוגמה"), ("he/approach/", "איך אנחנו עובדים"), ("he/guides/", "מדריכים"), ("he/#about", "אודות")],
               cta="לקבלת הצעת מחיר", menu="תפריט", main="ראשי", lang_label="שפה", home_label="Ladder דף הבית",
               loc="ישראל · ארה״ב", foot_brand="חברה להנדסה כלכלית מודרנית: שירותי כמאות וניהול מכרזים, עם טובי הכמאים בארץ וסוכני AI.", phone=("+972524732842", "+972-52-473-2842"),
               foot=[("שירותים", [("he/boq/", "הכנת כתב כמויות"), ("he/cost-estimates/", "אומדני עלות"), ("he/tender-management/", "ניהול מכרזים והשוואת הצעות"), ("he/rebar-takeoff/", "חישובי ברזל")]),
                     ("Ladder", [("he/approach/", "איך אנחנו עובדים עם AI"), ("he/boq-software/", "תוכנה לכתב כמויות או שירות"), ("he/guides/", "מדריכים"), ("he/sample/", "כתב כמויות לדוגמה"), ("he/#about", "אודות"), ("he/#faq", "שאלות נפוצות"), ("he/company/#careers", "קריירה"), ("https://www.linkedin.com/company/ladder-ai/", "LinkedIn")])],
               legal=("מדיניות פרטיות", "תנאי שימוש"), crumbs="פירורי לחם", locale="he_IL", talk="מעדיפים לדבר?", book="לתיאום שיחה", arrow="←",
               write="אפשר גם לכתוב ל-", call="או להתקשר ל-", toc="בעמוד הזה", tldr="בקצרה", read="לקריאה", updated="Ladder · משרד כמאות · עודכן בדצמבר 2026",
               intake_title='שלחו תוכניות, <span class="accent">קבלו הצעה.</span>', intake_sub="ספרו לנו על הפרויקט והוסיפו קישור לתיקיית התוכניות. נחזור עם היקף, שכר טרחה ומועד מסירה.",
               faq_title='שאלות <span class="accent">נפוצות</span>'),
    "en": dict(dir="ltr", home="", nav=[("#services", "Services"), ("sample/", "Sample"), ("approach/", "How we work"), ("guides/", "Guides"), ("#about", "About")],
               cta="Get a quote", menu="Menu", main="Main", lang_label="Language", home_label="Ladder home",
               loc="United States · Israel", foot_brand="Preconstruction cost services, from design to bid.", phone=("+18455700597", "+1 (845) 570-0597"),
               foot=[("Services", [("quantity-takeoff/", "Quantity takeoff & BOQ"), ("cost-estimates/", "Cost estimates"), ("bid-management/", "Bid management & leveling"), ("rebar-takeoff/", "Rebar takeoff")]),
                     ("Ladder", [("approach/", "How we work with AI"), ("ai-construction-estimating/", "AI construction estimating"), ("guides/", "Guides"), ("sample/", "Sample estimate"), ("#about", "About"), ("faq/", "FAQ"), ("company/#careers", "Careers"), ("https://www.linkedin.com/company/ladder-ai/", "LinkedIn")])],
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


def services_dd(p, href, label):
    """Services nav item: hover/focus opens the list of service pages, click goes to the services section."""
    c = L[lang_of(p)]
    links = "".join(f'<a href="{link(p, t)}"' + (' aria-current="page"' if t == p else "") + f'>{l}</a>' for t, l in c["foot"][0][1])
    return f'<span class="nav-dd"><a href="{href}" class="nav-dd-top">{label}</a><span class="nav-dd-menu">{links}</span></span>'


def header(p, cta="#start"):
    c = L[lang_of(p)]
    items = []
    for to, label in c["nav"]:
        cur = ' aria-current="page"' if to == p else ""
        if to.endswith("#services"):
            items.append(services_dd(p, navlink(p, to), label))
            continue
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
    ld = list(ld)
    if any(n.get("@type") == "Service" for n in ld):  # a dated WebPage node, so engines see when service pages last changed
        import datetime
        ld.append({"@type": "WebPage", "@id": f"{SITE}/{p}", "url": f"{SITE}/{p}", "name": og_title or title, "inLanguage": lang,
                   "dateModified": datetime.date.today().isoformat(), "about": {"@id": f"{SITE}/{p}#service"},
                   "isPartOf": {"@id": f"{SITE}/#site"}, "publisher": {"@id": f"{SITE}/#org"}})
    graph = {"@context": "https://schema.org", "@graph": ld}
    if 'class="svc-logos' in main:
        main = alt_tint(main)
    if 'class="flow-art' in main:  # the animated drawing (rebar page and every service page)
        scripts = tuple(x for x in scripts if not x.startswith("flow.js")) + ("flow.js?v=2",)
        if "rebar.css" not in extra_head:
            extra_head += f'\n  <link rel="stylesheet" href="{a("rebar.css?v=6")}" />'
    if 'class="dz-show' in main:  # design-stage drawing (cost estimates)
        scripts = tuple(scripts) + ("stage-art.js?v=2",)
        if "rebar.css" not in extra_head:
            extra_head += f'\n  <link rel="stylesheet" href="{a("rebar.css?v=6")}" />'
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
  <meta property="og:image" content="{SITE}/assets/{"og-he.jpg" if lang == "he" else "og.jpg"}" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" type="image/png" sizes="32x32" href="{a('favicon-32.png')}" />
  <link rel="apple-touch-icon" sizes="180x180" href="{a('apple-touch-icon.png')}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{a('site.css?v=27')}" />
  <link rel="stylesheet" href="{a('world.css?v=23')}" />{rtl}
  <link rel="stylesheet" href="{a('he-pages.css?v=15')}" />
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

{scr}<script src="{a('site.js?v=6')}"></script>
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
    "en": ("Why Ladder", 'An estimating firm <span class="accent">with its own AI.</span>', "Our AI reads and measures the whole set, which no one has time for in bid week. Our cost professionals make the judgment calls software can’t.", [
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


def stage_show(lang, stages, caption, gets):
    """The animated drawing from the rebar page, for any service: drawings -> takeoff -> estimate -> bids,
    showing only the stages listed (e.g. "0,1"), beside a list of what you receive. Plays on its own."""
    import re as _re
    fig = (pathlib.Path(__file__).parent / "home" / f"costart_{lang}.html").read_text()
    fig = fig.replace('<figure class="flow-art cost-art" data-step="0">',
                      f'<figure class="flow-art cost-art" data-step="{stages.split(",")[0]}" data-stages="{stages}">')
    fig = _re.sub(r"<figcaption><strong>.*?</strong>", f"<figcaption><strong>{caption}</strong>", fig, count=1, flags=_re.S)
    li = "".join(f"<li><h3>{h}</h3><p>{d}</p></li>" for h, d in gets)
    return f'''      <div class="rb"><div class="lp-rebar rb-show">
        {fig}
        <ul class="rb-get">{li}</ul>
      </div></div>'''


def design_show(lang, caption, label, stages):
    """Cost-estimate design stages, laid out like the rebar section: the drawing with the stage buttons under it,
    and titled cards beside it. stages: (tab, title, when, [(card title, text), ...]). Driven by stage-art.js."""
    he = lang == "he"
    T = (lambda h, e: h if he else e)
    uses = [T("מגורים", "Residential"), T("מסחר", "Retail"), T("חניה", "Parking")]
    n = len(stages)
    tabs = "".join(f'<button type="button" role="tab" id="tab-{i}" aria-controls="stg-{i}" aria-selected="{"true" if i==0 else "false"}">{st[0]}</button>' for i, st in enumerate(stages))
    pans = "\n".join(f'''        <div class="dz-pan" id="stg-{i}" role="tabpanel" aria-labelledby="tab-{i}"{"" if i==0 else " hidden"}>
          <p class="dz-step">{T(f"שלב {i+1} מתוך {n}", f"Stage {i+1} of {n}")}</p>
          <h3 class="dz-title">{title}</h3>
          <p class="dz-when">{when}</p>
          <ul class="rb-get">{"".join(f"<li><h3>{h}</h3><p>{d}</p></li>" for h, d in cards)}</ul>
        </div>''' for i, (tab, title, when, cards) in enumerate(stages))
    return f'''      <div class="dz-show">
        <figure class="dz-art" data-step="0">
          <figcaption><strong class="dz-cap">{stages[0][0]}</strong><span>{caption}</span></figcaption>
          <div class="dz-draw" aria-hidden="true">
          <svg viewBox="0 0 480 300" role="presentation">
            <rect class="dz-sheet" x="1" y="1" width="478" height="298" rx="6"/>
            <g class="dz-l0">
              <rect x="150" y="70" width="180" height="46" rx="4" class="dz-blk"/><text x="240" y="98">{uses[0]}</text>
              <rect x="150" y="122" width="180" height="40" rx="4" class="dz-blk b2"/><text x="240" y="147">{uses[1]}</text>
              <rect x="130" y="168" width="220" height="44" rx="4" class="dz-blk b3"/><text x="240" y="195">{uses[2]}</text>
            </g>
            <g class="dz-l1">
              <path class="dz-wall" d="M90 60H390V240H90Z"/>
              <path class="dz-iwall" d="M230 60V240M90 150H230M300 150H390M300 150V240"/>
            </g>
            <g class="dz-l2">
              <path class="dz-door" d="M230 104h-26a26 26 0 0 0 26 26M300 196h26a26 26 0 0 1-26 26"/>
              <path class="dz-win" d="M130 60h50M330 60h40M390 90v40M130 240h60"/>
              <path class="dz-dim" d="M90 268H390M90 262v12M230 262v12M390 262v12M62 60V240M56 60h12M56 240h12"/>
              <path class="dz-hatch" d="M300 160l20-10M300 180l40-30M300 200l60-50M300 220l80-70M310 240l80-70M340 240l50-44M370 240l20-18"/>
              <g class="dz-grid"><circle cx="90" cy="30" r="9"/><circle cx="230" cy="30" r="9"/><circle cx="390" cy="30" r="9"/><text x="90" y="34">A</text><text x="230" y="34">B</text><text x="390" y="34">C</text></g>
            </g>
            <g class="dz-l3">
              <path class="dz-cloud" d="M296 146q8-12 18 0q8-12 18 0q8-12 18 0q8-12 18 0q8-12 18 0q14 8 0 18q14 10 0 20q14 10 0 20q14 10 0 20q-8 14-18 2q-8 12-18 0q-8 12-18 0q-8 12-18 0q-8 12-18 0q-14-8 0-20q-14-10 0-20q-14-10 0-20q-14-10 0-18z"/>
              <path class="dz-delta" d="M418 132l14 24h-28z"/><text class="dz-dt" x="418" y="152">1</text>
            </g>
          </svg>
          <div class="dz-range"><span class="dz-lab">{T("טווח האומדן", "Estimate range")}</span><div class="dz-track"><i></i></div><span class="dz-ends"><b>{T("נמוך", "Low")}</b><b>{T("גבוה", "High")}</b></span></div></div>
          <div class="dz-tabs" role="tablist" aria-label="{label}">{tabs}</div>
        </figure>
        <div class="dz-side">
{pans}
        </div>
      </div>'''



def for_line(main, text):
    """One 'who it's for' line under the hero lede, in place of a section of persona cards."""
    i = main.index('<p class="lede">'); j = main.index("</p>", i) + 4
    return main[:j] + f'\n      <p class="for-line">{text}</p>' + main[j:]


def alt_tint(main):
    """Service pages: alternate tinted and plain sections, counting back from the form (the section before it is tinted)."""
    import re as _r
    secs = list(_r.finditer(r'<section class="sec(?: tint)?" id="([a-z]+)"', main))
    secs = [m for m in secs if m.group(1) != "start"]
    out, last = [], 0
    for k, m in enumerate(secs):
        tint = (len(secs) - 1 - k) % 2 == 0
        out.append(main[last:m.start()]); out.append(f'<section class="sec{" tint" if tint else ""}" id="{m.group(1)}"'); last = m.end()
    return "".join(out) + main[last:]
