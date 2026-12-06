# -*- coding: utf-8 -*-
"""Adds the evidence layer to the English sample (/sample/): click a line to see the drawing, the calculation
and the review result. Works from the original page (sample_en_src.html) so it can be re-run."""
import html, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import header, footer, REPO
from drawings import frame, mark, hdim, vdim

e = html.escape
SRC = pathlib.Path(__file__).parent / "sample_en_src.html"
if not SRC.exists():
    SRC.write_text((REPO / "sample/index.html").read_text())
s = SRC.read_text()


def roof():
    b = ('<rect class="hit" x="30" y="40" width="250" height="140"/><rect class="hitl" x="30" y="40" width="250" height="140"/>'
         + hdim(30, 280, 30, "184&#39;-0&quot;") + vdim(290, 40, 180, "100&#39;") + mark(150, 110, 1) +
         '<text x="30" y="205">ROOF AREA 17,260 SF · PARAPET 1,140 LF</text><text x="30" y="222">TURN-UP 1&#39;-0&quot; (DETAIL 4/A-502)</text>')
    return frame("A-501", ("ROOF", "PLAN"), b, "Roof plan with the roof area and parapet measured")


def hardware():
    rows = [("SET", "TYPE", "DOORS"), ("1", "Passage", "38"), ("2", "Office", "52"), ("3", "Storeroom", "18"), ("4", "Rated / closer", "12"), ("5-9", "Other", "26")]
    b = '<text x="30" y="38">HARDWARE SCHEDULE · 9 SETS</text><rect class="ln" x="30" y="46" width="280" height="168"/>'
    for i, (a, t, c) in enumerate(rows):
        y = 46 + i * 28
        b += f'<path class="ln th" d="M30 {y}H310"/><text x="40" y="{y+18}">{a}</text><text x="110" y="{y+18}">{t}</text><text x="260" y="{y+18}">{c}</text>'
    b += '<path class="ln th" d="M100 46V214M250 46V214"/><rect class="hit" x="250" y="74" width="60" height="140"/>' + mark(300, 140, 2)
    b += '<text x="30" y="240" class="dt">38+52+18+12+26 = 146 SETS</text>'
    return frame("A-601", ("DOOR", "SCHEDULE"), b, "Hardware schedule with the door count per set highlighted")


def curtain():
    b = '<rect class="ln" x="30" y="40" width="280" height="150"/>'
    for x in range(30, 311, 35):
        b += f'<path class="ln th" d="M{x} 40V190"/>'
    for y in (90, 140):
        b += f'<path class="ln th" d="M30 {y}H310"/>'
    b += '<rect class="hit" x="30" y="40" width="280" height="150"/><path class="bad" d="M30 36H310"/>'
    b += '<text x="40" y="30" class="bt">L3 HEAD HEIGHT NOT DIMENSIONED</text>' + mark(170, 115, 3)
    b += '<text x="30" y="215">CW-1 · NORTH + EAST ELEVATIONS</text><text x="30" y="232" class="dt">ASSUMED HEAD 14&#39;-0&quot; · RFI #7</text>'
    return frame("A-301", ("EXTERIOR", "ELEVATIONS"), b, "Curtain wall elevation with the undimensioned head height marked")


def rtu():
    rows = [("TAG", "TONS", "NOTE"), ("RTU-1", "15", ""), ("RTU-2", "15", ""), ("RTU-3", "20 → 25", "ADD. 3"), ("RTU-4", "10", "")]
    b = '<text x="30" y="38">ROOFTOP UNIT SCHEDULE</text><rect class="ln" x="30" y="46" width="280" height="140"/>'
    for i, (a, t, n) in enumerate(rows):
        y = 46 + i * 28
        if a == "RTU-3":
            b += f'<rect class="ded" x="31" y="{y}" width="278" height="28"/>'
        b += f'<path class="ln th" d="M30 {y}H310"/><text x="40" y="{y+18}">{a}</text><text x="130" y="{y+18}">{t}</text><text x="230" y="{y+18}">{n}</text>'
    b += mark(300, 116, 4) + '<text x="30" y="215" class="bt">ADDENDUM 3, ITEM 12: RTU-3 RESIZED</text>'
    return frame("M-401", ("MECHANICAL", "SCHEDULES"), b, "Rooftop unit schedule with RTU-3 resized by addendum 3")


def demo():
    b = ('<rect class="ln" x="30" y="40" width="260" height="150"/><path class="bad" d="M80 40V190M150 40V120M150 120H290M220 120V190"/>'
         '<text x="40" y="60" class="bt">REMOVE PARTITIONS</text>' + mark(115, 150, 5) +
         '<text x="30" y="215">NOTE 4: VERIFY EXISTING CONDITIONS</text><text x="30" y="232" class="dt">ALLOWANCE · 25,600 SF FLOOR AREA</text>')
    return frame("D-101", ("DEMOLITION", "PLAN"), b, "Demolition plan with partitions to remove marked")


EV = {
    "07 54 23": ("r1", roof, "18,400 SF", "roof area (A-501)          17,260 SF\nparapet 1,140 LF × 1.0 ft   1,140 SF\ntotal                      18,400 SF",
                 "ok", "Reviewed", "Roof area checked against A-501 and the tapered insulation plan; turn-up height per detail 4/A-502.", "Tapered insulation and flashings included in the line."),
    "08 71 00": ("r2", hardware, "146 EA", "sets 1–9 per A-601 hardware schedule\n38 + 52 + 18 + 12 + 26 = 146 doors\ncross-check: door count on plans = 146",
                 "ok", "Reviewed", "Door count on the plans matches the hardware schedule. Set 4 closer question tracked separately (RFI #9).", ""),
    "08 44 13": ("r3", curtain, "6,900 SF", "north elevation 260 ft × 14.0 ft   3,640 SF\neast elevation  233 ft × 14.0 ft   3,262 SF\ntotal (head assumed 14'-0\")       6,902 SF",
                 "ask", "Open · RFI #7", "Level 3 head height isn’t dimensioned on A-301. Area carried at 14'-0\"; the price range holds until the RFI is answered.", ""),
    "23 74 13": ("r4", rtu, "4 EA", "RTU-1, -2, -4 per M-401 schedule\nRTU-3 resized 20 → 25 ton (Add. 3, item 12)\n4 units, priced at addendum sizes",
                 "chg", "Updated for Addendum 3", "Addie (addenda agent) flagged the resize; RTU-3 repriced at 25 ton from two supplier quotes.", ""),
    "02 41 19": ("r5", demo, "25,600 SF", "affected floor area (D-101) 25,600 SF\ncarried as an allowance per SF\nuntil the existing-conditions survey",
                 "ask", "Allowance", "No existing-conditions survey yet (D-101 note 4). Allowance listed in the assumption log.", ""),
}
STATUS_TXT = {"ok": "rv ok", "chg": "rv chg", "ask": "rv ask"}

# 1. rows get data-ev
for code, (rid, *_rest) in EV.items():
    pat = re.compile(r'<tr( class="[^"]*")?><td class="n">' + re.escape(code) + "</td>")
    s, n = pat.subn(lambda m: f'<tr{m.group(1) or ""} data-ev="{rid}"><td class="n">{code}</td>', s)
    assert n == 1, code

# 2. evidence cards
cards = ""
for code, (rid, fig, qty, calc, st, stt, rev, note) in EV.items():
    title = re.search(r'data-ev="' + rid + r'"><td class="n">[^<]*</td><td class="desc"><b>(.*?)</b>', s).group(1)
    sheet = re.search(r'class="sn" x="347" y="254">([^<]+)<', fig()).group(1)
    n = f'<div><h4>Notes</h4><p>{e(note)}</p></div>' if note else ""
    cards += (f'<article class="ev" id="ev-{rid}"><div class="ev-head"><div><span class="code">{code}</span><h3>{title}</h3></div>'
              f'<div class="hboq"><span class="num" style="font-size:1rem">{qty}</span></div></div>'
              f'<figure class="ev-sheet" style="margin:0">{fig()}<figcaption><span>{sheet}</span><span>Schematic drawing for illustration</span></figcaption></figure>'
              f'<div class="ev-body"><div><h4>How the quantity was measured</h4><div class="calc">{e(calc)}</div></div>'
              f'<div class="{STATUS_TXT[st]}"><b>{stt}</b>{e(rev)}</div>{n}</div></article>\n')

# 3. layout: table + pane, then the cards list
s = s.replace('<div class="sheet">', '<div class="smp"><div class="sheet">', 1)
s = s.replace('</div>\n    </div>\n\n    <div class="panel">', '''</div>
        <aside class="pane" id="pane" aria-live="polite" aria-label="Line detail">
          <button class="pane-close" type="button">Close ✕</button>
          <p class="pane-empty">Pick a line to see its drawing and calculation.</p>
        </aside>
      </div>
      <div class="scrim" id="scrim"></div>
      <p class="fine">Click a line to see the drawing, the measurement and what the review found.</p>
    </div>

    <div class="panel" id="evidence">
      <div class="panel-head"><p class="eyebrow">Evidence</p><h2>Where every quantity <span class="accent">came from.</span></h2><p>For each line: the sheet, the measurement and the review result.</p></div>
      <div class="evs" id="evs">
''' + cards + '''      </div>
    </div>

    <div class="panel">''', 1)
assert 'id="pane"' in s

# 4. head: styles, js flag, hreflang pair
s = s.replace('<link rel="stylesheet" href="../assets/site.css?v=7" />',
              '<link rel="stylesheet" href="../assets/site.css?v=7" />\n  <link rel="stylesheet" href="../assets/he-pages.css?v=3" />\n  <script>document.documentElement.classList.add(\'js\')</script>', 1)
s = s.replace('<link rel="canonical" href="https://getladder.ai/sample/" />',
              '<link rel="canonical" href="https://getladder.ai/sample/" />\n  <link rel="alternate" hreflang="en" href="https://getladder.ai/sample/" />\n  <link rel="alternate" hreflang="he" href="https://getladder.ai/he/sample/" />\n  <link rel="alternate" hreflang="x-default" href="https://getladder.ai/sample/" />', 1)
s = s.replace('<script src="../assets/site.js?v=2"></script>', '<script src="../assets/sample.js?v=2"></script>\n<script src="../assets/site.js?v=3"></script>')
s = re.sub(r'<header class="site-header">.*?</header>', lambda m: header("sample/", "../quantity-takeoff/#start"), s, flags=re.S)
s = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer("sample/"), s, flags=re.S)
s = s.replace('href="../#start">Request a quote', 'href="../quantity-takeoff/#start">Request a quote')
(REPO / "sample/index.html").write_text(s)
print("sample en ok")
