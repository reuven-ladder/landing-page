# -*- coding: utf-8 -*-
"""Schematic drawing crops for the sample (inline SVG). Drawn, not real project sheets."""

DEFS = ('<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<line x1="0" y1="0" x2="0" y2="6" stroke="#bbb" stroke-width="1"/></pattern></defs>')


def frame(sheet, title, body, label):
    return (f'<svg class="dw" viewBox="0 0 420 270" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{DEFS}'
            f'<rect class="sheet" x="3" y="3" width="414" height="264"/>'
            f'<path class="tb" d="M340 3v264M340 200h77M340 230h77"/>'
            f'<text class="tbt" x="347" y="20">{title[0]}</text><text class="tbt" x="347" y="32">{title[1]}</text>'
            f'<text class="tbt" x="347" y="218">SCALE 1:100</text>'
            f'<text class="sn" x="347" y="254">{sheet}</text>{body}</svg>')


def mark(x, y, n):
    return f'<circle class="mk" cx="{x}" cy="{y}" r="9"/><text class="mkt" x="{x}" y="{y+3}" text-anchor="middle">{n}</text>'


def hdim(x1, x2, y, t):
    return (f'<path class="dim" d="M{x1} {y}H{x2}M{x1} {y-4}v8M{x2} {y-4}v8"/>'
            f'<text class="dt" x="{(x1+x2)/2}" y="{y-5}" text-anchor="middle">{t}</text>')


def vdim(x, y1, y2, t):
    return (f'<path class="dim" d="M{x} {y1}V{y2}M{x-4} {y1}h8M{x-4} {y2}h8"/>'
            f'<text class="dt" x="{x+6}" y="{(y1+y2)/2+3}">{t}</text>')


def dig():
    b = ('<rect class="ln" x="30" y="40" width="160" height="100"/>'
         '<rect class="hit" x="30" y="40" width="160" height="100"/>'
         + hdim(30, 190, 30, "32.00") + vdim(198, 40, 140, "20.00") + mark(110, 90, 1) +
         '<text x="30" y="170">SECTION A-A</text>'
         '<path class="ln" d="M30 185H320"/><path class="ln th" d="M30 182H320"/>'
         '<rect class="hit" x="70" y="185" width="200" height="60"/>'
         + vdim(280, 185, 245, "6.60") +
         '<text x="40" y="181" class="tbt">±0.00</text><text x="70" y="258" class="tbt">-6.60 FORMATION</text>')
    return frame("S-101", ("EXCAVATION", "PLAN + SEC."), b, "תוכנית חפירה וחתך A-A עם שטח ועומק החפירה מסומנים")


def raft():
    b = ('<rect class="hit" x="30" y="30" width="200" height="125"/>'
         + hdim(30, 230, 22, "32.00") + vdim(238, 30, 155, "20.00") + mark(130, 92, 2) +
         '<text x="30" y="185">NOTE 3: RAFT t=80cm, B-30</text>'
         '<rect class="hatch" x="30" y="205" width="260" height="30"/>'
         '<rect class="hit" x="30" y="205" width="260" height="30"/>' + vdim(298, 205, 235, "0.80"))
    return frame("S-102", ("RAFT", "FOUNDATION"), b, "תוכנית רפסודה עם מידות ועובי מסומנים")


def walls():
    b = ('<rect class="ln" x="40" y="40" width="200" height="125"/>'
         '<rect class="hitl" x="40" y="40" width="200" height="125"/>'
         + hdim(40, 240, 30, "32.00") + vdim(250, 40, 165, "20.00") + mark(140, 40, 3) +
         '<text x="40" y="190">BASEMENT WALLS t=30cm, B-40</text>'
         '<text x="40" y="205">TOP OF RAFT -5.80 / SLAB ±0.00</text>'
         '<text x="40" y="235" class="dt">PERIMETER 104.0 m × 5.80 × 0.30</text>')
    return frame("S-103", ("BASEMENT", "WALLS"), b, "קירות המרתף מסומנים בהיקף התוכנית")


def slab():
    b = ('<path class="hit" d="M40 50H270V200H40Z"/>'
         '<rect class="ded" x="130" y="95" width="34" height="26"/>'
         '<rect class="ded" x="180" y="100" width="12" height="16"/><rect class="ded" x="200" y="100" width="12" height="16"/>'
         '<text x="125" y="90" class="bt">LIFT 2.60×2.00</text>'
         '<text x="178" y="132" class="bt">RISERS 0.70×1.00</text>'
         + mark(80, 160, 4) +
         '<text x="40" y="230">TYPICAL SLAB t=22cm · 413.3 m² GROSS</text>'
         '<text x="40" y="245" class="bt">OPENINGS −6.6 m² PER FLOOR (×7)</text>')
    return frame("S-205", ("TYPICAL", "SLAB"), b, "תקרה טיפוסית עם פתחי פירים שקוזזו מסומנים בצהוב")


def membrane():
    b = ('<rect class="hatch" x="40" y="120" width="250" height="50"/>'
         '<path class="hitl" d="M40 172H290V100"/>'
         '<path class="ln" d="M40 178H290"/>'
         + vdim(305, 100, 172, "0.20 UPTURN") + mark(160, 172, 5) +
         '<text x="40" y="200">DETAIL 3: BITUMEN MEMBRANE</text>'
         '<text x="40" y="214">UNDER RAFT + PROTECTION BOARD</text>'
         '<text x="40" y="240" class="dt">640.0 + 104.0 × 0.20</text>')
    return frame("A-511", ("WATERPROOF.", "DETAILS"), b, "פרט איטום רפסודה עם קו היריעה וההגבהה מסומנים")


def roof():
    b = ('<path class="ln" d="M40 150H260V80"/><rect class="hatch" x="40" y="150" width="220" height="40"/>'
         '<path class="bad" d="M40 146H256V84"/>'
         + mark(150, 146, 6) +
         '<text x="40" y="70">DETAIL 2: ROOF</text>'
         '<text x="40" y="215" class="bt">DRAWING: 1 LAYER MEMBRANE</text>'
         '<text x="40" y="230" class="bt">SPEC 05.04: 2 LAYERS</text>'
         '<text x="40" y="250" class="dt">467.4 + 87.6 × 0.60 = 520.0</text>'
         + vdim(272, 84, 150, "0.60"))
    return frame("A-512", ("ROOF", "DETAILS"), b, "פרט גג: שכבת איטום אחת בתוכנית מול שתיים במפרט, מסומן בכתום")


def floor():
    b = ('<rect class="ln" x="30" y="35" width="280" height="160"/>'
         '<path class="hit" d="M32 37H150V120H32Z"/><path class="hit" d="M190 37H308V120H190Z"/>'
         '<path class="hit" d="M32 130H120V193H32Z"/><path class="hit" d="M220 130H308V193H220Z"/>'
         '<rect class="hatch" x="150" y="37" width="40" height="156"/>'
         '<rect class="ln" x="120" y="150" width="30" height="43"/><rect class="ln" x="190" y="150" width="30" height="43"/>'
         + mark(90, 80, 7) +
         '<text x="152" y="120" class="tbt">STAIR</text>'
         '<text x="30" y="220">FINISH A-701: PORCELAIN 60/60</text>'
         '<text x="30" y="240" class="dt">NET 365.0 m² / FLOOR × 6</text>')
    return frame("A-203", ("TYPICAL", "FLOOR PLAN"), b, "קומה טיפוסית עם שטחי הריצוף בדירות מסומנים")


def schedule():
    rows = [("W-01", "120/140", "4"), ("W-02", "60/60", "8"), ("W-03", "180/140", "14"), ("W-04", "240/220", "4")]
    b = '<text x="30" y="40">ALUMINIUM SCHEDULE / TYPICAL FLOOR</text>'
    y = 55
    b += '<rect class="ln" x="30" y="50" width="280" height="150"/>'
    for i, (a, s, c) in enumerate([("TYPE", "SIZE", "QTY/FL")] + rows):
        yy = 50 + i * 30
        if a == "W-03":
            b += f'<rect class="hit" x="31" y="{yy}" width="278" height="30"/>'
        b += f'<path class="ln th" d="M30 {yy}H310"/><text x="40" y="{yy+19}">{a}</text><text x="140" y="{yy+19}">{s}</text><text x="250" y="{yy+19}">{c}</text>'
    b += '<path class="ln th" d="M120 50V200M230 50V200"/>' + mark(300, 125, 8)
    b += '<text x="30" y="232" class="dt">W-03: 14 × 6 FLOORS = 84</text>'
    return frame("A-601", ("ALUMINIUM", "SCHEDULE"), b, "רשימת אלומיניום עם טיפוס W-03 מסומן")


FIGS = dict(dig=dig, raft=raft, walls=walls, slab=slab, membrane=membrane, roof=roof, floor=floor, schedule=schedule)
