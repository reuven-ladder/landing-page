# -*- coding: utf-8 -*-
"""SEO/AEO pass on pages the generators don't own (hand-written, or hand-edited after generation).
Idempotent: safe to run again. Run from _build/:  python3 seo_pass.py
- Brand entity: "Ladder AI" in home titles, alternateName list on the Organization.
- Company titles, sample title/description.
- JSON-LD for company, approach and EN sample pages (they had none).
- Hebrew OG image on Hebrew pages.
- FAQ block + FAQPage schema on the Hebrew bid comparison guide (its HTML is newer than pages_guides.py).
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import REPO, SITE, faq_html, faq_ld, crumbs_ld

changed = []


def edit(rel, fn):
    f = REPO / rel
    s = f.read_text()
    n = fn(s)
    if n != s:
        f.write_text(n)
        changed.append(rel)


def rep(*pairs):
    def fn(s):
        for a, b in pairs:
            if b not in s:
                s = s.replace(a, b)
        return s
    return fn


def add_ld(graph):
    """Add a JSON-LD block (marked data-seo) before </head>, once."""
    block = ('  <script type="application/ld+json" data-seo>\n'
             + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
             + "\n  </script>\n")
    def fn(s):
        s = re.sub(r'  <script type="application/ld\+json" data-seo>.*?</script>\n', "", s, flags=re.S)
        return s.replace("</head>", block + "</head>", 1)
    return fn


ORG = {"@id": f"{SITE}/#org"}

# ---- brand entity: home pages
ALT = '"alternateName": ["Ladder AI", "LadderAI", "getladder", "getladder.ai"],'
edit("index.html", rep(
    ("Ladder — Construction cost estimating &amp; quantity takeoff services · US &amp; Israel",
     "Ladder AI — Construction cost estimating &amp; quantity takeoff services · US &amp; Israel"),
    ('"alternateName": "Ladder AI",', ALT)))
edit("he/index.html", rep(
    ("Ladder — משרד כמאות: כתבי כמויות, אומדנים וניהול מכרזים", "Ladder AI — משרד כמאות: כתבי כמויות, אומדנים וניהול מכרזים"),
    ('"alternateName": "Ladder AI",', ALT)))

# ---- "Ladder AI" in visible text (people search the brand as "ladder ai")
edit("index.html", rep(('<p class="sec-sub">Ladder is a quantity and cost estimating firm', '<p class="sec-sub">Ladder AI is a quantity and cost estimating firm')))
edit("he/index.html", rep(('<p class="sec-sub">Ladder היא חברה מודרנית להנדסה כלכלית', '<p class="sec-sub">Ladder AI היא חברה מודרנית להנדסה כלכלית')))
edit("company/index.html", rep(("We built a firm where AI handles", "We built Ladder AI as a firm where AI handles")))
edit("he/company/index.html", rep(("בנינו משרד שבו ה-AI תומך", "בנינו את Ladder AI כמשרד שבו ה-AI תומך")))

FOUNDERS = {lang: [
    {"@type": "Person", "@id": f"{SITE}/company/#{slug}", "name": name, "jobTitle": title, "worksFor": ORG, "sameAs": url}
    for slug, name, title, url in rows] for lang, rows in {
    "en": [("omri-admon", "Omri Admon", "CEO and co-founder", "https://www.linkedin.com/in/omri-admon-74405877/"),
           ("reuven-amar", "Reuven Amar", "CTO and co-founder", "https://www.linkedin.com/in/reuven-amar-780b03190/")],
    "he": [("omri-admon", "עומרי אדמון", "מנכ״ל ומייסד שותף", "https://www.linkedin.com/in/omri-admon-74405877/"),
           ("reuven-amar", "ראובן עמר", "CTO ומייסד שותף", "https://www.linkedin.com/in/reuven-amar-780b03190/")]}.items()}

# ---- profiles that confirm the entity
CB = "https://www.crunchbase.com/organization/ladder-7754"
for f in ("index.html", "he/index.html"):
    edit(f, rep(('    "https://www.linkedin.com/company/ladder-ai/"\n   ],', f'    "https://www.linkedin.com/company/ladder-ai/",\n    "{CB}"\n   ],')))

# ---- company pages
CT_EN = "About Ladder AI — construction cost estimating firm, US &amp; Israel"
CT_HE = "אודות Ladder AI — משרד כמאות ואומדני עלות בישראל ובארה״ב"
edit("company/index.html", rep(("<title>Company — Ladder</title>", f"<title>{CT_EN}</title>"),
                               ('content="Company — Ladder"', f'content="{CT_EN}"')))
edit("he/company/index.html", rep(("<title>חברה — Ladder</title>", f"<title>{CT_HE}</title>"),
                                  ('content="חברה — Ladder"', f'content="{CT_HE}"')))
for p, lang, name, crumb in (("company/", "en", "About Ladder AI", "Company"), ("he/company/", "he", "אודות Ladder AI", "חברה")):
    home = "he/" if lang == "he" else ""
    edit(p + "index.html", add_ld([
        {"@type": "AboutPage", "@id": f"{SITE}/{p}", "url": f"{SITE}/{p}", "name": name, "inLanguage": lang,
         "about": ORG, "mainEntity": ORG, "isPartOf": {"@id": f"{SITE}/#site"}},
        *FOUNDERS[lang],
        crumbs_ld([(home, "Ladder"), (p, crumb)])]))

# ---- approach pages
for p, lang, name, crumb in (("approach/", "en", "How Ladder works with AI", "How we work with AI"),
                             ("he/approach/", "he", "איך Ladder עובדת עם AI", "איך אנחנו עובדים עם AI")):
    home = "he/" if lang == "he" else ""
    edit(p + "index.html", add_ld([
        {"@type": "WebPage", "@id": f"{SITE}/{p}", "url": f"{SITE}/{p}", "name": name, "inLanguage": lang,
         "about": ORG, "publisher": ORG, "isPartOf": {"@id": f"{SITE}/#site"}},
        crumbs_ld([(home, "Ladder"), (p, crumb)])]))

# ---- EN sample: real deliverable, old title said "fictional"
ST = "Sample quantity takeoff and bill of quantities (Excel and PDF) | Ladder"
SD = ("A real restaurant remodel takeoff from Lakeland, Florida: Excel bill of quantities, marked takeoff PDF "
      "and project report, with the drawing and calculation behind every line.")
edit("sample/index.html", rep(
    ("<title>Sample deliverable — Ladder</title>", f"<title>{ST}</title>"),
    ('content="Sample deliverable — Ladder"', f'content="{ST}"'),
    ('content="A sample Ladder cost estimate excerpt and findings report on a fictional project."', f'content="{SD}"')))
edit("sample/index.html", add_ld([
    {"@type": "WebPage", "@id": f"{SITE}/sample/", "url": f"{SITE}/sample/", "name": ST.replace(" | Ladder", ""),
     "description": SD, "inLanguage": "en", "publisher": ORG, "isPartOf": {"@id": f"{SITE}/#site"}},
    crumbs_ld([("", "Ladder"), ("sample/", "Sample")])]))

# ---- Hebrew OG image on every Hebrew page
for f in sorted((REPO / "he").rglob("index.html")):
    edit(str(f.relative_to(REPO)), rep(('content="https://getladder.ai/assets/og.jpg"', 'content="https://getladder.ai/assets/og-he.jpg"')))

# ---- Hebrew bid comparison guide: FAQ answering the search questions
HE_G = "he/guides/tender-bid-comparison/"
HE_FAQ = [
    ("מה זה השוואת הצעות במכרז?", "בדיקה של הצעות הקבלנים על בסיס אחיד לפני שמשווים סכומים. בודקים טעויות חשבון, מתמחרים הסתייגויות וסעיפים חסרים, ומזהים מחירים חריגים בסעיפים שהכמות שלהם צפויה להשתנות. בסוף מתקבל סכום מתוקן לכל הצעה, עבור אותה עבודה."),
    ("מה ההבדל בין טבלת השוואה להשוואה מתוקנת?", "טבלת השוואה מציגה את ההצעות זו לצד זו כפי שהוגשו. השוואה מתוקנת מתקנת כל הצעה לאותה תכולה. הטבלה מראה מי הגיש את הסכום הנמוך; ההשוואה המתוקנת מראה מי באמת זול עבור העבודה שצריך."),
    ("מתי בודקים את ההצעות?", "אחרי פתיחת ההצעות ולפני ההמלצה ליזם או לוועדת המכרזים. שאלות הבהרה לקבלנים נשלחות לפני ההחלטה, עם הסעיף והסכום המדויקים."),
    ("איך משווים הצעות קבלנים?", "משווים מול כתב הכמויות והאומדן, לא מול ההצעה הזולה. בודקים חשבון בכל שורה, קוראים את מכתב ההגשה וההסתייגויות, מתמחרים כל פער, ובודקים מחירי יחידה חריגים בסעיפים שהכמות שלהם עלולה לגדול בביצוע."),
]


def he_faq(s):
    if 'id="faq"' in s:
        return s
    s = s.replace('  <section class="sec" id="start">', faq_html(HE_FAQ, title="שאלות נפוצות", lang="he") + "\n" + '  <section class="sec" id="start">', 1)
    return add_ld([faq_ld(HE_G, HE_FAQ)])(s)


edit(HE_G + "index.html", he_faq)

# ---- footer: rebar takeoff in the Services column of every page (site_gen has it for new builds)
for f in sorted(REPO.rglob("index.html")):
    rel_ = str(f.relative_to(REPO))
    if rel_.startswith(("approach-lab", ".")) or "site-footer" not in f.read_text():
        continue
    up = "../" * (rel_.count("/"))
    if rel_.startswith("he/"):
        if "he/rebar-takeoff/" in f.read_text().split('class="site-footer"')[-1]:
            continue
        for last in ("ניהול מכרזים והשוואת הצעות", "ניהול מכרזים"):
            edit(rel_, rep((f">{last}</a></li></ul>", f'>{last}</a></li><li><a href="{up}he/rebar-takeoff/">חישובי ברזל</a></li></ul>')))
    else:
        edit(rel_, rep((">Bid management &amp; leveling</a></li></ul>", f'>Bid management &amp; leveling</a></li><li><a href="{up}rebar-takeoff/">Rebar takeoff</a></li></ul>'),
                       (">Bid management & leveling</a></li></ul>", f'>Bid management & leveling</a></li><li><a href="{up}rebar-takeoff/">Rebar takeoff</a></li></ul>')))

# ---- Services dropdown in the header of every built page (site_gen.header has it for new builds)
from site_gen import services_dd
for f in sorted(REPO.rglob("index.html")):
    rel_ = str(f.relative_to(REPO))
    if rel_.startswith(("approach-lab", ".")):
        continue
    p_ = rel_[:-len("index.html")]
    def dd(s, p_=p_):
        if "nav-dd" in s:
            return s
        return re.sub(r'<a href="([^"]*#services)"(?: aria-current="page")?>(Services|שירותים)</a>',
                      lambda m: services_dd(p_, m.group(1), m.group(2)), s, count=1)
    edit(rel_, dd)

# ---- home services: rebar card (home HTML has hand edits newer than services_index.py)
REBAR_CARD = {
    "en": ("rebar-takeoff/", "For contractors, concrete subs and owner’s reps", "Rebar takeoff",
           "Reinforcing steel by element and bar size, ready to price.",
           ["Takeoff from the structural plans and reinforcement details", "Quantities by element and bar size, in the agreed units",
            "Drawing, detail and revision behind every calculation"], "Excel rebar takeoff by element and bar size",
           "Service details", "→", "You get", ("rebar-takeoff/#calculator", "Free rebar weight calculator")),
    "he": ("rebar-takeoff/", "לקבלנים, לקבלני שלד ולמפקחים", "חישובי ברזל",
           "כמויות ברזל זיון לפי אלמנט וקוטר, מוכנות לתמחור.",
           ["חישוב מתוכניות הקונסטרוקציה ופרטי הזיון.", "כמויות לפי אלמנט וקוטר, ביחידות שסוכמו.",
            "לכל חישוב: התוכנית, הפרט והמהדורה."], "חישובי ברזל באקסל לפי אלמנט וקוטר",
           "לעמוד השירות", "←", "מקבלים", ("rebar-takeoff/#calculator", "מחשבון משקל ברזל")),
}
def _xlsx():
    return ('<svg class="svo-ic svo-xlsx" viewBox="0 0 28 34" aria-hidden="true"><path d="M3 1h15l7 7v23a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2z" fill="#fff" stroke="currentColor" stroke-width="1.5"/>'
            '<path d="M18 1v7h7" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="-1" y="17" width="24" height="10" rx="2" fill="currentColor"/><text x="11" y="24.6" text-anchor="middle">XLSX</text></svg>')
def rebar_card(lang):
    h, who, name, line, inc, out, more, arr, get, x = REBAR_CARD[lang]
    return (f'        <article class="svk">\n          <p class="svk-who">{who}</p>\n'
            f'          <h3 class="svk-name"><a class="svk-a" href="{h}">{name}</a></h3>\n          <p class="svk-ln">{line}</p>\n'
            f'          <ul class="srv-inc">{"".join(f"<li>{t}</li>" for t in inc)}</ul>\n'
            f'          <ul class="svo" aria-label="{get}"><li>{_xlsx()}<span>{out}</span></li></ul>\n'
            f'          <div class="svk-foot"><span class="svk-more" aria-hidden="true">{more} <i>{arr}</i></span><a class="svk-x" href="{x[0]}">{x[1]}</a></div>\n'
            f'        </article>\n')
for lang_, rel_ in (("en", "index.html"), ("he", "he/index.html")):
    def addcard(s, lang_=lang_):
        sec_ = re.search(r'<section class="sec" id="services">.*?<div class="svb-foot">', s, re.S)
        if not sec_ or 'href="rebar-takeoff/"' in sec_.group(0):
            return s
        i = s.index('      </div>\n      <div class="svb-foot">', sec_.start())
        return s[:i] + rebar_card(lang_) + s[i:]
    edit(rel_, addcard)

# ---- copy: unverifiable counts out, clearer company headline
edit("approach/index.html", rep(('<h2>Dozens of agents read every sheet.<br><span class="accent">People make the calls.</span></h2>',
                                 '<h2>AI reads the plans.<br><span class="accent">Estimators make the decisions.</span></h2>')))
edit("company/index.html", rep(('<h1>A cost estimating firm, <span class="accent">built on our own AI tools.</span></h1>',
                                '<h1>Construction cost consulting <span class="accent">in the US and Israel.</span></h1>')))
edit("he/company/index.html", rep(('<h1>משרד כמאות ואומדנים, <span class="accent">על בסיס כלי AI שפיתחנו.</span></h1>',
                                   '<h1>משרד כמאות והנדסת עלויות <span class="accent">בישראל ובארה״ב.</span></h1>')))

# ---- review service dropped (estimate-review/, he/boq-review/ now redirect): take every link to it out
_DROP = r'(?:estimate-review|boq-review)/'
for f in sorted(REPO.rglob("*.html")):
    rel_ = str(f.relative_to(REPO))
    if rel_.startswith(("approach-lab", "_build", ".", "estimate-review/", "he/boq-review/")):
        continue
    def drop(s):
        s = re.sub(r'<li><a href="[^"]*' + _DROP + r'"[^>]*>[^<]*</a></li>', '', s)                  # footer / lists
        s = re.sub(r'(<span class="nav-dd-menu">(?:(?!</span>).)*?)<a href="[^"]*' + _DROP + r'"[^>]*>[^<]*</a>', r'\1', s, flags=re.S)  # dropdown
        s = re.sub(r'<a class="svk-x" href="[^"]*' + _DROP + r'"[^>]*>[^<]*</a>', '', s)               # home service cards
        return s
    edit(rel_, drop)

edit("he/guides/plan-spec-boq-conflicts/index.html", rep(('<a href="../../boq-review/"><small>השירות</small><b>בדיקת כתב כמויות לפני מכרז</b></a>',
                                                         '<a href="../../boq/"><small>השירות</small><b>הכנת כתב כמויות למכרז</b></a>')))

# ---- robots.txt: allow AI search and answer crawlers explicitly
BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
        "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot"]
robots = ("User-agent: *\nDisallow: /approach-lab/\n\n# AI search and answer engines: welcome\n"
          + "".join(f"User-agent: {b}\n" for b in BOTS) + "Allow: /\nDisallow: /approach-lab/\n\n"
          + "Sitemap: https://getladder.ai/sitemap.xml\n")
if (REPO / "robots.txt").read_text() != robots:
    (REPO / "robots.txt").write_text(robots)
    changed.append("robots.txt")

# ---- footer: one shared footer (services + Ladder links) on every page that uses the standard footer
from site_gen import footer as _footer
for f in sorted(REPO.rglob("index.html")):
    rel_ = f.relative_to(REPO).as_posix()
    if rel_.startswith(("_build/", "approach-lab/")):
        continue
    s_ = f.read_text()
    m_ = re.search(r'<footer class="site-footer">.*?</footer>', s_, re.S)
    if not m_ or 'class="foot-grid' not in m_.group(0):
        continue
    p_ = rel_[: -len("index.html")]
    new_ = _footer(p_)
    if m_.group(0) != new_:
        f.write_text(s_[:m_.start()] + new_ + s_[m_.end():]); changed.append(rel_ + " (footer)")

print("changed:", *changed, sep="\n  ") if changed else print("nothing to change")
