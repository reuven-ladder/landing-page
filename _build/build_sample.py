# -*- coding: utf-8 -*-
import html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sample_data import ROWS, PROJECT, STATUS_HE
from drawings import FIGS

REPO = pathlib.Path(__file__).resolve().parent.parent
e = html.escape


def row_html(r):
    cls = {"chg": ' class="chg"', "ask": ' class="ask"'}.get(r["status"], "")
    tag = ""
    if r["status"] == "chg":
        tag = '<span><span class="tag al">תוקן בבדיקה</span>קוזזו פתחי פירים</span>'
    elif r["status"] == "ask":
        tag = '<span><span class="tag q">שאלת הבהרה 4</span>שכבה אחת או שתיים</span>'
    qty = f'<s>{r["qty_before"]}</s> {r["qty"]}' if r.get("qty_before") else r["qty"]
    return (f'<tr{cls} data-ev="{r["id"]}"><td class="code">{r["code"]}</td>'
            f'<td class="desc"><b>{e(r["title"])}</b>{tag}</td><td>{r["unit"]}</td><td class="num">{qty}</td>'
            f'<td class="ref">{e(r["ref"])}</td>'
            f'<td><a class="row-btn" href="#ev-{r["id"]}" aria-controls="pane"><span class="sr-txt">מאיפה הכמות?</span></a></td></tr>')


def ev_html(r):
    qty = f'<s>{r["qty_before"]}</s> {r["qty"]}' if r.get("qty_before") else r["qty"]
    note = f'<div><h4>הערות והנחות</h4><p>{e(r["note"])}</p></div>' if r["note"] else ""
    return (f'<article class="ev" id="ev-{r["id"]}">'
            f'<div class="ev-head"><div><span class="code">{r["code"]}</span><h3>{e(r["title"])}</h3></div>'
            f'<div class="hboq"><span class="num" style="font-size:1rem">{qty}</span> {r["unit"]}</div></div>'
            f'<figure class="ev-sheet" style="margin:0">{FIGS[r["fig"]]()}'
            f'<figcaption><span dir="ltr">{r["sheet"]} · {r["rev"]}</span><span>שרטוט סכמטי להמחשה</span></figcaption></figure>'
            f'<div class="ev-body"><div><h4>חישוב הכמות</h4><div class="calc">{e(r["calc"])}</div></div>'
            f'<div class="rv {r["status"]}"><b>{STATUS_HE[r["status"]]}</b>{e(r["review"])}</div>{note}</div></article>')


rows = "\n".join(row_html(r) for r in ROWS)
evs = "\n".join(ev_html(r) for r in ROWS)

page = (pathlib.Path(__file__).parent / "sample_template.html").read_text()
page = page.replace("<!--ROWS-->", rows).replace("<!--EVS-->", evs)
for k, v in PROJECT.items():
    page = page.replace("{{%s}}" % k, e(v))
out = REPO / "he" / "sample" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page)
print("wrote", out, len(page))
