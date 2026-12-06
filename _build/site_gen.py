# -*- coding: utf-8 -*-
"""Shared chrome for the Hebrew pages of getladder.ai: head, header, footer, intake form.
Pages call page(...) with their own <main> content; links are written relative so the site works from any folder."""
import json, os, pathlib

REPO = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://getladder.ai"
FORM = (pathlib.Path(__file__).parent / "intake_form.html").read_text()
TODAY = "2026-12-05"


def rel(frm, to):
    """frm, to: site paths like 'he/boq/' or 'assets/x.css'."""
    d = os.path.relpath(to if not to.endswith("/") else to + "index.html", frm.rstrip("/") or ".")
    if d.endswith("index.html"):
        d = d[: -len("index.html")] or "./"
    return d


NAV = [("he/boq/", "כתב כמויות"), ("he/#services", "שירותים"), ("he/sample/", "דוגמה"), ("he/guides/", "מדריכים"), ("he/#about", "אודות")]

FOOT = [
    ("שירותים", [("he/boq/", "הכנת כתב כמויות"), ("he/boq-review/", "בדיקת כתב כמויות"), ("he/cost-estimates/", "אומדני עלות"), ("he/tender-management/", "ניהול מכרזים והשוואת הצעות")]),
    ("מדריכים", [("he/guides/tender-boq-checklist/", "מה צריך להעביר להכנת כתב כמויות"), ("he/guides/boq-cost-and-timing/", "כמה עולה כתב כמויות"), ("he/guides/plan-spec-boq-conflicts/", "תוכנית, מפרט וכתב כמויות לא תואמים"), ("he/sample/", "כתב כמויות לדוגמה באקסל")]),
    ("Ladder", [("he/#about", "אודות"), ("he/#faq", "שאלות נפוצות"), ("he/company/#careers", "קריירה"), ("https://www.linkedin.com/company/ladder-ai/", "LinkedIn")]),
]


def link(frm, to):
    if to.startswith("http"):
        return to
    path, _, frag = to.partition("#")
    r = rel(frm, path) if path else ""
    return r + ("#" + frag if frag else "")


def header(p, cta="#start"):
    items = []
    for to, label in NAV:
        cur = ' aria-current="page"' if to == p else ""
        items.append(f'<a href="{link(p, to)}"{cur}>{label}</a>')
    return f'''<header class="site-header">
  <div class="topbar">
    <a class="brand" href="{link(p, 'he/')}" aria-label="Ladder דף הבית" dir="ltr">Ladder<span class="accent">.</span></a>
    <button class="burger" id="burger" aria-label="תפריט" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="ראשי">
      {chr(10).join('      ' + i for i in items).strip()}
      <span class="lang" aria-label="שפה" dir="ltr"><a href="{'../' * p.count('/')}" hreflang="en" lang="en">EN</a><b aria-current="true">עברית</b></span>
      <span class="btns">
        <a class="btn btn-dark btn-sm" href="{cta}">לקבלת הצעת מחיר</a>
      </span>
    </nav>
  </div>
</header>'''


def footer(p):
    cols = ""
    for h, items in FOOT:
        lis = "".join(f'<li><a href="{link(p, t)}"' + (' target="_blank" rel="noopener"' if t.startswith("http") else "") + f'>{l}</a></li>' for t, l in items)
        cols += f'<div><h4>{h}</h4><ul>{lis}</ul></div>'
    return f'''<footer class="site-footer">
  <div class="panel">
    <div class="foot-grid foot-he">
      <div class="foot-brand">
        <a class="brand" href="{link(p, 'he/')}" dir="ltr">Ladder<span class="accent">.</span></a>
        <p>משרד כמאות: כתבי כמויות, אומדני עלות וניהול מכרזים לבנייה.</p>
        <p><a href="mailto:office@getladder.ai">office@getladder.ai</a><br/><a href="tel:+972524732842" dir="ltr">+972-52-473-2842</a></p>
      </div>
      {cols}
    </div>
    <div class="foot-base">
      <span>© <span id="year">2026</span> Ladder</span>
      <span><a href="{link(p, 'privacy-policy/')}" hreflang="en">מדיניות פרטיות</a> · <a href="{link(p, 'terms-of-use/')}" hreflang="en">תנאי שימוש</a></span>
    </div>
  </div>
</footer>'''


def intake(title="שלחו תוכניות, <span class=\"accent\">קבלו הצעה.</span>", sub="ספרו לנו על הפרויקט והוסיפו קישור לתיקיית התוכניות. נחזור עם היקף, שכר טרחה ומועד מסירה."):
    return f'''  <section class="sec" id="start">
    <div class="wrap">
      <div class="lead">
        <div>
          <h2 class="sec-title">{title}</h2>
          <p class="sec-sub">{sub}</p>
          <p class="alt-cta">מעדיפים לדבר? <a class="btn btn-outline btn-sm" href="https://calendar.app.google/ddxDKCrxcTo2gX5bA" target="_blank" rel="noopener">לתיאום שיחה <span class="arr">←</span></a></p>
          <p class="contact-alt">אפשר גם לכתוב ל-<a href="mailto:office@getladder.ai">office@getladder.ai</a> או להתקשר ל-<a href="tel:+972524732842" dir="ltr">+972-52-473-2842</a>.</p>
        </div>
        <div class="form">
{FORM}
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


def crumbs_html(p, crumbs):
    out = []
    for i, (to, label) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            out.append(f'<li aria-current="page">{label}</li>')
        else:
            out.append(f'<li><a href="{link(p, to)}">{label}</a></li>')
    return '<ol class="crumbs" aria-label="פירורי לחם">' + "".join(out) + "</ol>"


def crumbs_ld(crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": l, "item": f"{SITE}/{t}"} for i, (t, l) in enumerate(crumbs)]}


def faq_ld(p, faqs):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@type": "FAQPage", "@id": f"{SITE}/{p}#faq", "inLanguage": "he", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}


def faq_html(faqs, title="שאלות <span class=\"accent\">נפוצות</span>", sub=""):
    items = "".join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in faqs)
    return f'''  <section class="sec tint" id="faq">
    <div class="wrap split top">
      <div><h2 class="sec-title">{title}</h2>{f'<p class="sec-sub">{sub}</p>' if sub else ''}</div>
      <div class="faq faq-card">{items}</div>
    </div>
  </section>'''


def page(p, title, desc, main, ld=(), og_title=None, scripts=("intake.js?v=2",), extra_head="", js_class=False, cta="#start"):
    a = lambda x: link(p, "assets/" + x)
    graph = {"@context": "https://schema.org", "@graph": list(ld)}
    scr = "".join(f'<script src="{a(s)}"></script>\n' for s in scripts)
    html = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
{GA}
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#fafaf7" />
  <link rel="canonical" href="{SITE}/{p}" />
  <link rel="alternate" hreflang="he" href="{SITE}/{p}" />
  <meta property="og:title" content="{og_title or title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="he_IL" />
  <meta property="og:url" content="{SITE}/{p}" />
  <meta property="og:image" content="{SITE}/assets/og.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" type="image/png" sizes="32x32" href="{a('favicon-32.png')}" />
  <link rel="apple-touch-icon" sizes="180x180" href="{a('apple-touch-icon.png')}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@500;600;700&family=Wix+Madefor+Text:wght@400;500;600;700&family=Heebo:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{a('site.css?v=7')}" />
  <link rel="stylesheet" href="{a('world.css?v=21')}" />
  <link rel="stylesheet" href="{a('rtl.css?v=8')}" />
  <link rel="stylesheet" href="{a('he-pages.css?v=2')}" />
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
    return {"@type": "Service", "@id": f"{SITE}/{p}#service", "name": name, "serviceType": stype, "description": desc,
            "provider": {"@id": f"{SITE}/#org"}, "areaServed": {"@type": "Country", "name": "Israel"},
            "availableLanguage": ["he"], "url": f"{SITE}/{p}"}


def article_ld(p, headline, desc):
    return {"@type": "Article", "@id": f"{SITE}/{p}#article", "headline": headline, "description": desc,
            "inLanguage": "he", "datePublished": TODAY, "dateModified": TODAY, "url": f"{SITE}/{p}",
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
