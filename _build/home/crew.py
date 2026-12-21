# -*- coding: utf-8 -*-
"""Home "How we work": one drawing sheet with AI agents working on it as coloured cursors
(measure, note, re-check) and the estimator's cursor at the side changing or approving each line.
Writes _build/home/how_{en,he}.html, which home_flow.py puts on the page. Motion: assets/crew.js."""
import pathlib

OUT = pathlib.Path(__file__).parent

T = {
    "en": dict(
        label="How we work", title='Software measures.<br><span class="accent">Estimators decide.</span>',
        sub="Our AI agents read every sheet, measure each item and flag what’s unclear. A senior estimator checks scope, prices the work and changes or approves every line before delivery.",
        aria="Illustration: AI agents measuring, noting and checking a floor plan while an estimator approves each line",
        sheet="A-101 · FLOOR PLAN", dim1="44′-0″", dim2="29′-0″", note="Door swing vs. A-601?",
        head="Quantities · A-101", r1=("Exterior walls", "146 LF"), r2=("Door D3", "RFI"),
        st=dict(measuring="Measuring…", checked="Checked", approved="Approved", noted="Note added", changed="Changed: allowance"),
        who=[("t", "Takeoff agent", "Measures every wall and opening."), ("n", "Notes agent", "Writes an RFI where the drawings are unclear."),
             ("q", "QA agent", "Re-measures to double-check."), ("e", "Estimator", "Changes or approves every line.")],
        tags=dict(t="Takeoff agent", n="Notes agent", q="QA agent", e="Estimator"),
        more='<a class="link-arrow" href="approach/">How we work with AI →</a>'),
    "he": dict(
        label="איך אנחנו עובדים", title='התוכנה מודדת.<br><span class="accent">הכמאים מחליטים.</span>',
        sub="סוכני ה-AI של Ladder קוראים כל תוכנית, מודדים כל סעיף ומסמנים מה לא ברור. כמאי בודק את ההיקף, מתמחר, ומשנה או מאשר כל שורה לפני המסירה.",
        aria="המחשה: סוכני AI מודדים, רושמים הערות ובודקים תוכנית קומה, וכמאי מאשר כל שורה",
        sheet="A-101 · תוכנית קומה", dim1="13.40", dim2="8.85", note="כיוון פתיחה מול A-601?",
        head="כמויות · A-101", r1=("קירות חוץ", "44.5 מ״א"), r2=("דלת D3", "שאלת הבהרה"),
        st=dict(measuring="במדידה…", checked="נבדק", approved="אושר", noted="נוספה הערה", changed="שונה: סעיף אומדן"),
        who=[("t", "סוכן מדידה", "מודד כל קיר ופתח."), ("n", "סוכן הערות", "כותב שאלת הבהרה כשהתוכנית לא ברורה."),
             ("q", "סוכן בקרה", "מודד שוב לבדיקה כפולה."), ("e", "כמאי", "משנה או מאשר כל שורה.")],
        tags=dict(t="סוכן מדידה", n="סוכן הערות", q="סוכן בקרה", e="כמאי"),
        more='<a class="link-arrow" href="approach/">איך אנחנו עובדים עם AI ←</a>'),
}

ARROW = '<svg viewBox="0 0 16 20" aria-hidden="true"><path d="M1 1l13 10-6 1 3.5 6.5-2.5 1.3L5.6 13 1 17z"/></svg>'


def build(lang):
    c = T[lang]
    st = c["st"]
    cursors = "".join(f'<div class="cr-cur cr-{k}" data-who="{k}">{ARROW}<span>{c["tags"][k]}</span></div>' for k in "tnqe")
    legend = "".join(f'<li class="cr-{k}"><i></i><b>{h}</b><span>{d}</span></li>' for k, h, d in c["who"])
    return f'''  <section class="sec" id="how">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <p class="sec-label">{c["label"]}</p>
          <h2 class="sec-title">{c["title"]}</h2>
        </div>
        <p class="sec-sub">{c["sub"]}</p>
      </div>

      <div class="crew" dir="ltr" role="img" aria-label="{c["aria"]}">
        <div class="cr-sheet">
          <svg viewBox="0 0 560 400" aria-hidden="true">
            <rect class="cr-border" x="8" y="8" width="544" height="384" rx="3"/>
            <path class="cr-grid" d="M150 8v384M300 8v384M450 8v384M8 120h544M8 240h544M8 360h544"/>
            <g class="cr-plan">
              <path class="cr-wall" d="M40 40H480V330H160M120 330H40Z"/>
              <path class="cr-wall thin" d="M260 40V330M260 190H480"/>
              <path class="cr-door" d="M120 330A40 40 0 0 1 160 290M120 330V290"/>
              <path class="cr-fx" d="M300 70h60v40h-60zM380 230h70v60h-70zM70 70h50v30H70z"/>
            </g>
            <path class="cr-meas" pathLength="1" d="M40 40H480V330"/>
            <g class="cr-dims">
              <path d="M40 24H480M40 18v12M480 18v12"/><text x="260" y="20">{c["dim1"]}</text>
              <path d="M498 40V330M492 40h12M492 330h12"/><text x="510" y="190" transform="rotate(90 510 190)">{c["dim2"]}</text>
            </g>
            <g class="cr-chk"><circle cx="190" cy="40" r="9"/><path d="M185 40l3.5 3.5 6.5-7"/><circle cx="480" cy="210" r="9"/><path d="M475 210l3.5 3.5 6.5-7"/></g>
            <g class="cr-note"><rect x="150" y="238" width="170" height="34" rx="6"/><path d="M166 272l-8 12 18-12"/><text x="235" y="260">{c["note"]}</text></g>
            <rect class="cr-tb" x="368" y="350" width="184" height="42"/><text class="cr-tbt" x="380" y="376">{c["sheet"]}</text>
          </svg>
        </div>
        <div class="cr-panel" dir="auto">
          <p class="cr-head">{c["head"]}</p>
          <div class="cr-row" data-row="1"><b>{c["r1"][0]}</b><span class="q">{c["r1"][1]}</span>
            <em data-s="measuring">{st["measuring"]}</em><em data-s="checked">✓ {st["checked"]}</em><em data-s="approved">✓ {st["approved"]}</em><button type="button" tabindex="-1">✓</button></div>
          <div class="cr-row" data-row="2"><b>{c["r2"][0]}</b><span class="q">{c["r2"][1]}</span>
            <em data-s="noted">{st["noted"]}</em><em data-s="changed">✎ {st["changed"]}</em><button type="button" tabindex="-1">✎</button></div>
        </div>
        {cursors}
      </div>
      <ul class="cr-legend">{legend}</ul>
      <p class="cr-more">{c["more"]}</p>
    </div>
  </section>'''


for lang in T:
    (OUT / f"how_{lang}.html").write_text(build(lang))
print("crew ok")
