# -*- coding: utf-8 -*-
"""Project (case study) pages, from one JSON file per approved project.

    python3 case_page.py cases/<slug>.json

Writes /he/projects/<slug>/ and/or /projects/<slug>/ (whichever languages the file has) and a projects index
per language. Refuses to build while any field still contains FILL, so nothing unapproved gets published.
Only build a page once the client has approved the text, the attribution and every image.
See cases/TEMPLATE.json for the fields."""
import json, sys, pathlib, html
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import *

e = html.escape
LBL = {
    "he": dict(hub="פרויקטים", client="הלקוח", type="סוג הפרויקט", phase="שלב", size="היקף", ordered="מה הוזמן", excluded="מה לא נכלל",
               changed="מה השתנה בבדיקה", turnaround="זמן אספקה בפועל", rows="שורות מתוך הכתב", quote="מה הלקוח אמר", service="השירות",
               hub_title='פרויקטים <span class="accent">מהעבודה שלנו</span>', hub_lede="פרויקטים שהלקוחות אישרו לפרסם, עם מה שהוזמן, מה נמסר ומה מצאנו בבדיקה.",
               cols=("סעיף", "תיאור", "יח׳", "כמות", "מקור")),
    "en": dict(hub="Projects", client="Client", type="Project type", phase="Phase", size="Size", ordered="What was ordered", excluded="Not included",
               changed="What changed in review", turnaround="Actual turnaround", rows="Lines from the deliverable", quote="What the client said", service="The service",
               hub_title='Projects <span class="accent">from our work</span>', hub_lede="Projects our clients approved for publication, with what was ordered, what was delivered and what review found.",
               cols=("Ref", "Description", "Unit", "Qty", "Source")),
}


def build(case):
    slug = case["slug"]
    for lang in ("he", "en"):
        c = case.get(lang)
        if not c:
            continue
        lb = LBL[lang]
        base = "he/projects/" if lang == "he" else "projects/"
        P = base + slug + "/"
        home = "he/" if lang == "he" else ""
        svc = case["service_page"][lang]
        CR = [(home, "Ladder"), (base, lb["hub"]), (P, c["title"])]
        facts = "".join(f"<dt>{lb[k]}</dt><dd>{e(c[k])}</dd>" for k in ("client", "type", "phase", "size", "ordered", "excluded", "turnaround") if c.get(k))
        rows = "".join(f'<tr><td class="code">{e(r[0])}</td><td class="desc"><b>{e(r[1])}</b></td><td>{e(r[2])}</td><td class="num">{e(r[3])}</td><td class="ref">{e(r[4])}</td></tr>' for r in c.get("rows", []))
        table = (f'<div class="sheet"><div class="sheet-scroll"><table class="hboq"><thead><tr>' + "".join(f"<th>{h}</th>" for h in lb["cols"]) + f'</tr></thead><tbody>{rows}</tbody></table></div></div>') if rows else ""
        quote = f'<blockquote class="callout"><p>{e(c["quote"])}</p><p><b>{e(c["quote_by"])}</b></p></blockquote>' if c.get("quote") else ""
        main = hero(P, CR, e(c["title"]), e(c["summary"]))
        main += f'''  <section class="sec tint"><div class="wrap art"><div class="ph">
<h2>{lb["changed"]}</h2><p>{e(c["changed"])}</p>
{f"<h2>{lb['rows']}</h2>{table}" if table else ""}
{f"<h2>{lb['quote']}</h2>{quote}" if quote else ""}
<p><a href="{link(P, svc)}">{lb["service"]} {L[lang]["arrow"]}</a></p>
</div><aside class="toc"><dl class="kv">{facts}</dl></aside></div></section>
'''
        main += intake(lang=lang)
        ld = [{"@type": "Article", "@id": f"{SITE}/{P}#article", "headline": c["title"], "description": c["summary"], "inLanguage": lang,
               "datePublished": case["date"], "dateModified": case["date"], "author": {"@id": f"{SITE}/#org"}, "about": {"@id": f"{SITE}/{svc}#service"}},
              crumbs_ld(CR)]
        page(P, f'{c["title"]} | Ladder', c["summary"], main, ld)
        print("wrote", P)


def check(case):
    if "FILL" in json.dumps(case, ensure_ascii=False):
        raise SystemExit("Refusing to build: some fields still say FILL. Only publish approved, real project facts.")


if __name__ == "__main__":
    case = json.loads(pathlib.Path(sys.argv[1]).read_text())
    check(case)
    build(case)
    print("Now add the new URLs to sitemap.xml and link the project from its service page.")
