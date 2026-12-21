# -*- coding: utf-8 -*-
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import *

SCRIPTS = ("intake.js?v=2",)
EN = "en"
HUB = "guides/"
G1, G2, G3 = "guides/bid-leveling/", "guides/estimate-cost-and-timing/", "guides/drawing-spec-conflicts/"
G4 = "guides/hebrew-drawing-ocr/"
GUIDES = [
    ("ai-construction-estimating/", "AI and estimating", "AI construction estimating: why the agents need an estimator", "The engineers who build AI agents fully hand off only a fifth of their work at most. What that means for takeoffs and estimates."),
    (G3, "Worked example", "When the drawings and specs disagree: from conflict to RFI", "Three conflicts in one bid set, $121,000 of scope, and three bidders who each read it differently. What to ask, and what to carry when the RFI deadline has passed."),
    (G1, "Worked example", "Why bids on the same drawings come in 30% apart", "Four drywall bids from $612,000 to $801,000. Where the scope gaps hide, and how leveling changed who was low."),
    (G2, "Guide", "What a construction estimate costs, and how long it takes", "One 40,000 SF project hour by hour, three buildings of the same size with very different effort, and what a cheap estimate really costs."),
    (G4, "From our engineering", "Reading Hebrew construction drawings: why one OCR engine isn’t enough", "Six OCR engines stall near 83% of words on Hebrew CAD sheets. Giving several readings to an LLM judge reached 91%, and most of the gain came from the judge."),
]
EX = '<p class="ex-note">Illustrative example on a composite project. Figures are rounded and are not from a single client job.</p>'


def tw(head, rows, num_cols=(), tot=False):
    """Scrollable table. head: list of str; rows: list of lists; num_cols: right-aligned column indexes; tot: last row is a total."""
    th = "".join(f'<th{" class=num" if i in num_cols else ""}>{h}</th>' for i, h in enumerate(head))
    out = []
    for r_i, r in enumerate(rows):
        cls = ' class="tot"' if tot and r_i == len(rows) - 1 else ""
        out.append(f"<tr{cls}>" + "".join(f'<td{" class=num" if i in num_cols else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>")
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{"".join(out)}</tbody></table></div>'


def article(p, title_tag, desc, h1, lede, tldr, toc, body, crumbs, nxt, extra_ld=(), intake_title=None, faqs=()):
    c = L[EN]
    toc_html = f'<nav class="toc" aria-label="{c["toc"]}"><b>{c["toc"]}</b><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ol></nav>"
    tl = f'<aside class="tldr"><h2>{c["tldr"]}</h2>' + tldr + "</aside>"
    nx = '<div class="next">' + "".join(f'<a href="{link(p, t)}"><small>{k}</small><b>{h}</b></a>' for t, k, h in nxt) + "</div>"
    main = hero(p, crumbs, h1, lede, extra=tl + f'<p class="meta-line">{c["updated"]}</p>')
    main += f'''  <section class="sec" id="content">
    <div class="wrap art">
      <div class="ph">
{body}
      {nx}
      </div>
      {toc_html}
    </div>
  </section>
'''
    if faqs:
        main += faq_html(faqs, title="Common questions", lang=EN) + "\n"
        extra_ld = (*extra_ld, faq_ld(p, faqs))
    main += intake(intake_title, lang=EN)
    page(p, title_tag, desc, main, [article_ld(p, re.sub(r"<[^>]+>", "", h1), desc), crumbs_ld(crumbs), *extra_ld], og_title=title_tag, scripts=SCRIPTS)


# ------------------------------------------------------------------ hub
CR = [("", "Ladder"), (HUB, "Guides")]
cards = "".join(f'<a class="gcard" href="{link(HUB, t)}"><span class="k">{k}</span><h3>{h}</h3><p>{d}</p><span class="go">Read →</span></a>' for t, k, h, d in GUIDES)
main = hero(HUB, CR, 'Guides for <span class="accent">takeoffs, estimates and bids</span>', "Worked examples from the estimating desk: where money hides in a bid set, how bids drift apart, and what an estimate takes.")
main += f'''  <section class="sec tint" id="list"><div class="wrap"><div class="gcards">{cards}</div>
  </div></section>
'''
main += intake(lang=EN)
page(HUB, "Guides to quantity takeoffs, estimates and bidding | Ladder", "Worked examples for construction estimating: drawing and spec conflicts and RFIs, bid leveling, and what a construction estimate costs and how long it takes.",
     main, [{"@type": "CollectionPage", "@id": f"{SITE}/{HUB}#page", "name": "Guides to takeoffs, estimates and bids", "inLanguage": "en", "url": f"{SITE}/{HUB}",
             "hasPart": [{"@id": f"{SITE}/{t}#article"} for t, *_ in GUIDES]}, crumbs_ld(CR)], scripts=SCRIPTS)

# ------------------------------------------------------------------ G3 conflicts
sched_svg = '''<svg viewBox="0 0 300 170" role="img" aria-label="Door schedule A-601: hardware set 4 doors with no closer" xmlns="http://www.w3.org/2000/svg">
<rect x="1" y="1" width="298" height="168" fill="#fff" stroke="#1a1a1a"/>
<text x="16" y="24" font-family="monospace" font-size="11" fill="#333">A-601 · DOOR SCHEDULE</text>
<g font-family="monospace" font-size="11" fill="#555"><text x="16" y="50">DOOR</text><text x="100" y="50">SET</text><text x="170" y="50">RATING</text><text x="240" y="50">CLOSER</text></g>
<path d="M12 58H288" stroke="#999"/>
<g font-family="monospace" font-size="12" fill="#1a1a1a"><text x="16" y="80">104</text><text x="100" y="80">4</text><text x="170" y="80">90 MIN</text>
<text x="16" y="104">105</text><text x="100" y="104">4</text><text x="170" y="104">90 MIN</text>
<text x="16" y="128">106</text><text x="100" y="128">4</text><text x="170" y="128">—</text></g>
<rect x="232" y="66" width="52" height="70" fill="rgba(194,65,12,.08)" stroke="#c2410c" stroke-dasharray="5 3"/>
<g font-family="monospace" font-size="13" fill="#c2410c" font-weight="700"><text x="250" y="80">—</text><text x="250" y="104">—</text><text x="250" y="128">—</text></g>
<text x="16" y="156" font-family="monospace" font-size="11" fill="#c2410c" font-weight="700">NO CLOSER SHOWN FOR SET 4</text>
</svg>'''
roof_svg = '''<svg viewBox="0 0 300 170" role="img" aria-label="Roof detail 5/A-501: single-ply membrane over 3 inch polyiso" xmlns="http://www.w3.org/2000/svg">
<rect x="1" y="1" width="298" height="168" fill="#fff" stroke="#1a1a1a"/>
<text x="16" y="24" font-family="monospace" font-size="11" fill="#333">5/A-501 · ROOF AT PARAPET</text>
<path d="M30 140H270" stroke="#1a1a1a" stroke-width="6"/>
<rect x="30" y="112" width="240" height="22" fill="rgba(194,65,12,.08)" stroke="#c2410c" stroke-dasharray="5 3"/>
<path d="M30 110H270" stroke="#1a1a1a" stroke-width="2"/>
<path d="M270 60V140" stroke="#1a1a1a" stroke-width="10"/>
<g font-family="monospace" font-size="11" fill="#1a1a1a"><text x="40" y="104">SINGLE-PLY MEMBRANE</text><text x="40" y="127" fill="#c2410c" font-weight="700">3" POLYISO</text><text x="40" y="160">METAL DECK</text></g>
</svg>'''
CF = [  # conflict, options (label, amount), required
    ("1 · Closers, hardware set 4", [("Follow the schedule: no closers", 0), ("Closers on the 8 rated doors", 4320), ("Follow the spec: all 12", 6480)], 6480),
    ("2 · Roof insulation", [("Follow the detail: 3″ polyiso", 0), ("Follow the spec: 5.5″ + cover board", 44000)], 44000),
    ("3 · RTU resize, Addendum 1", [("Bigger units only", 29000), ("Units and electrical", 53000), ("Units, electrical and steel", 71000)], 71000),
]
CF_PRESETS = [("Bidder A", [0, 0, 0]), ("Bidder B", [2, 1, 1]), ("Bidder C", [1, 1, 0]), ("The full set", [2, 1, 2])]


def cf_widget():
    req = sum(r for *_, r in CF)
    groups = ""
    for gi, (name, opts, _r) in enumerate(CF):
        o = "".join(f'<label class="cf-o"><input type="radio" name="cf{gi}" value="{a}"{" checked" if oi == 0 else ""} /><span>{lab}<small>${a:,}</small></span></label>' for oi, (lab, a) in enumerate(opts))
        groups += f'<fieldset class="cf-g"><legend>{name}</legend>{o}</fieldset>'
    pre = "".join(f'<button type="button" data-p="{",".join(map(str, p))}">{n}</button>' for n, p in CF_PRESETS)
    return f'''<div class="lv cf" data-req="{req}">
<div class="cf-pre"><span>Read it like:</span>{pre}</div>
<div class="cf-gs">{groups}</div>
<div class="cf-out"><div><small>Your bid carries</small><b class="cf-c">$0</b></div><div><small>The set requires</small><b>${req:,}</b></div><div class="cf-gap"><small>Arrives later as change orders</small><b class="cf-g2">$0</b></div></div>
<div class="lv-track cf-track"><div class="lv-bar cf-bar"></div></div>
</div>
<script>
(function(){{var w=document.currentScript.previousElementSibling,req=+w.dataset.req,gs=w.querySelectorAll(".cf-g");
function f(n){{return "$"+n.toLocaleString("en-US")}}
function draw(){{var c=0;gs.forEach(function(g){{c+=+g.querySelector("input:checked").value}});w.querySelector(".cf-c").textContent=f(c);w.querySelector(".cf-g2").textContent=f(req-c);w.querySelector(".cf-bar").style.width=(c/req*100)+"%";w.classList.toggle("is-full",c===req)}}
w.querySelectorAll("input").forEach(function(i){{i.addEventListener("change",draw)}});
w.querySelectorAll(".cf-pre button").forEach(function(b){{b.addEventListener("click",function(){{b.dataset.p.split(",").forEach(function(v,i){{gs[i].querySelectorAll("input")[+v].checked=true}});draw()}})}});
draw();}})();
</script>'''


body = f'''<p class="story"><b>Three bids came back on the same set.</b> On three lines alone they were $74,000 apart, and the low bidder was $92,000 short of what the documents, read together, require. Nobody made an arithmetic error. Each bidder read the same three conflicts differently and priced the reading that suited them, and the owner, comparing totals, saw a clear winner.</p>
<p>The project is a three-story, 38,000 SF office and retail building, issued as a bid set plus one addendum. On the first read our agents flagged 41 places where two documents disagree. Most were cosmetic: a room name that changed between plan and finish schedule, a detail tag pointing to the wrong sheet. Three of them moved money, each in a different way, so we follow them one at a time.</p>
{EX}
<h2 id="reading">How would you carry each conflict?</h2>
<p>For each conflict, pick how you’d carry it, or load how one of the three bidders read the set. Scope you leave out of a bid comes back after award, when the competition is over; the gap on the right shows how much.</p>
''' + cf_widget() + f'''
<h2 id="three">Which drawing and spec conflicts cost the most?</h2>
<p>The first conflict is the smallest and the least negotiable. Hardware set 4 covers twelve doors. Spec section 08 71 00 lists a closer in the set; the door schedule on A-601 shows none. It looks like a coin toss until you open the life-safety plan, G-101, and see that eight of those twelve doors are 90-minute openings. A rated door needs a self-closing device whatever the schedule says, so code requires at least eight closers, whatever anyone reads into the documents, and the fire marshal will not sign off without them. At about $540 a door installed, all twelve come to $6,480. The amount is small, and a bidder who prices zero will get it back as a change order.</p>
<div class="vs">
<figure>{sched_svg}<figcaption><b>The drawings:</b> the door schedule on A-601 shows no closer for set 4.</figcaption></figure>
<figure><div class="spec">08 71 00 Door Hardware, §2.4<br/><br/>Hardware set 4: hinges, lockset, <mark>closer</mark>, kick plate, silencers.</div><figcaption><b>The spec:</b> section 08 71 00 includes a closer in set 4.</figcaption></figure>
</div>
<p>The RFI quoted both sources, said what the conflict affected, and proposed a default, so the design team only had to answer yes or no:</p>
<div class="callout"><b>RFI #9 · Closers, hardware set 4</b><br/>Spec 08 71 00 §2.4 includes a closer in hardware set 4. The door schedule on A-601 shows none. Eight of the twelve set 4 doors are fire-rated per G-101. Please confirm closers on the remaining four. Until answered, the estimate carries closers on the eight rated doors.</div>
<p>Takeoff software can’t see the second conflict, because the quantities agree. Detail 5/A-501 shows a single-ply membrane over 3 inches of polyiso. Spec section 07 54 23 calls for two layers totalling 5.5 inches, with a half-inch cover board, sized to meet the energy code. Every bidder measured the same 14,200 SF of roof, and the takeoffs matched to the foot. The estimates didn’t, because the spec assembly costs about $3.10 more per square foot: $44,000 on the field of the roof alone.</p>
<div class="vs">
<figure>{roof_svg}<figcaption><b>The drawings:</b> detail 5/A-501 shows single-ply over 3″ polyiso.</figcaption></figure>
<figure><div class="spec">07 54 23 TPO Roofing, §2.3<br/><br/>Insulation: <mark>two layers polyiso, 5.5″ total</mark>, staggered joints, ½″ <mark>cover board</mark>, fully adhered.</div><figcaption><b>The spec:</b> two layers and a cover board, sized to the energy code R-value.</figcaption></figure>
</div>
<p>And the gap doesn’t stop at the field. Another two and a half inches of insulation lifts the roof surface, so the parapet flashing gets taller, the wood blocking at every curb and edge gets deeper, and the drain bodies may need extension rings. Each of those is a few hundred dollars. Together they’re the reason a “same quantity” conflict deserves an RFI. Here the spec is almost certainly right, since the thinner assembly would fail the energy calculation, which means Bidder A either lost money on the roof or planned to recover it later.</p>
<blockquote class="pull">The document that governs is clear. It just only describes the first domino.</blockquote>
<p>The third conflict is the expensive one, and it came from an addendum. Addendum 1 upsized two rooftop units from 15 to 25 tons. The mechanical schedule was revised by narrative. The electrical and structural sheets were not reissued. Bigger units mean heavier curbs and added framing at two bays, about $18,000 on S-301; larger feeders, breakers and disconnects, about $24,000 across E-201 and the panel schedule; and the units themselves, $29,000. Bidder A priced the units, and Bidder B the units and the electrical. Nobody priced the steel, because nobody draws steel that isn’t on a sheet. It’s the classic addendum conflict: the document that governs is clear, it just only describes the first domino. The question worth asking of every addendum is what else it changes, and whether that sheet was reissued.</p>

<h2 id="after">What if the RFI deadline has passed?</h2>
<p>The question deadline usually falls a week before bid day, and the answers arrive in the last addendum, or not at all. So a conflict is often still open when the number has to go in, and there are four ways to carry it. You can qualify the bid (“excludes closers not shown on the schedule”), which works when the owner reads qualifications carefully and fails when, as often happens, they’re ignored at award and argued about later. You can carry an allowance, which suits scope that’s real but undefined, at the cost of handing the owner a soft number to push on. You can price an alternate, the cleanest choice when both readings are reasonable, as the roof was before anyone checked the energy calculation. Or you can carry the worst case, which is right for code and life-safety items like the closers, and for conflicts where the governing document is clear, like the addendum, even though it may price you above bidders who didn’t look.</p>
<p>Our own default follows from that: the worst case on code-driven items, an alternate on cost-driven ones, and every open conflict written into the estimate log with its source sheets, so whoever reads the number knows what it assumes. You can see that log format in the <a href="{link(G3, "sample/")}">sample estimate</a>.</p>
<p>Many bidders lean on the order of precedence instead. The general conditions or Division 01 usually rank the documents: addenda over earlier documents, specs over drawings, large-scale details over small ones. That settles which document governs, but not what the full scope is. In the rooftop unit case the addendum governs and nobody disputes it, yet the steel still isn’t drawn anywhere, and no precedence clause will put it into anyone’s bid. Precedence helps you win the argument during construction; finding the conflict before bid day avoids the argument. In our experience the places to look first are the same on almost every job: hardware sets against the door schedule and life-safety plan, roof and waterproofing assemblies against energy compliance, equipment schedules after an addendum, finish legends against room finish schedules, and any sheet reissued without the sheets that reference it.</p>'''
article(G3, "When the drawings and specs disagree: from conflict to RFI | Ladder",
        "A worked example of drawing and spec conflicts in a bid set, with an interactive bid picker: three conflicts, $121,000 of scope, how three bidders read them, the RFIs, what to carry after the RFI deadline, and where conflicts cluster.",
        'When the drawings and specs disagree: <span class="accent">from conflict to RFI</span>',
        "Three bidders read the same three conflicts three ways, and the low bid came in $92,000 short of what the documents require.",
        "<ul><li>On a complete set, how bidders read conflicts explains more of the spread between bids than their pricing does.</li><li>A conflict changes the unit price or the knock-on scope more often than the count.</li><li>Before the RFI deadline, ask. After it, choose on purpose: qualify, carry an allowance, price an alternate or carry the worst case.</li></ul>",
        [("reading", "Choose your reading"), ("three", "Three conflicts"), ("after", "After the RFI deadline")],
        body, [("", "Ladder"), (HUB, "Guides"), (G3, "Drawings vs specs")],
        [("quantity-takeoff/", "The service", "Quantity takeoff and BOQ"), (G1, "Next guide", "Why bids come in 30% apart")],
        intake_title='Want us to check <span class="accent">your set?</span>')
# ------------------------------------------------------------------ G1 bid leveling
LV_BIDS = [("A", 612000), ("B", 655000), ("C", 703000), ("D", 801000)]
LV_GAPS = [  # id, bidder index, delta, label, short
    ("fs", 0, 28000, "A excludes firestopping", "Firestopping “by others” → +$28k"),
    ("pa", 0, 24000, "A’s patching allowance is too low", "Patching allowance $10k vs $34k real → +$24k"),
    ("qt", 0, 25000, "A is 9,000 SF of board short", "Missed corridor ceiling and shafts → +$25k"),
    ("l5", 1, 16000, "B plugged the Level 5 finish", "Round $50k plug vs $66k measured → +$16k"),
    ("hm", 3, -38000, "D includes door install from another package", "Frames and doors already in carpentry → −$38k"),
    ("ot", 3, -19000, "D priced overtime the schedule doesn’t need", "Overtime premium → −$19k"),
]


def lv_widget():
    bars = "".join(
        f'<div class="lv-row" data-i="{i}"><span class="lv-name">Sub {n}</span><div class="lv-track"><div class="lv-bar" style="width:0"></div><span class="lv-val">${b:,}</span></div><span class="lv-tag">low</span></div>'
        for i, (n, b) in enumerate(LV_BIDS))
    toggles = "".join(
        f'<label class="lv-t"><input type="checkbox" data-b="{b}" data-d="{d}" /><span><b>{lab}</b><small>{sh}</small></span></label>'
        for _id, b, d, lab, sh in LV_GAPS)
    data = ",".join(str(b) for _, b in LV_BIDS)
    return f'''<div class="lv" data-bids="{data}">
<div class="lv-head"><span class="lv-status">As submitted: 31% spread</span><button type="button" class="lv-all">Level all</button></div>
<div class="lv-bars">{bars}</div>
<div class="lv-toggles">{toggles}</div>
</div>
<script>
(function(){{var w=document.currentScript.previousElementSibling,bids=w.dataset.bids.split(",").map(Number),rows=w.querySelectorAll(".lv-row"),cbs=w.querySelectorAll("input"),st=w.querySelector(".lv-status"),all=w.querySelector(".lv-all"),MIN=500000,MAX=820000;
function f(n){{return "$"+n.toLocaleString("en-US")}}
function draw(){{var t=bids.slice(),on=0;cbs.forEach(function(c){{if(c.checked){{t[+c.dataset.b]+=+c.dataset.d;on++}}}});var lo=Math.min.apply(0,t),hi=Math.max.apply(0,t);
rows.forEach(function(r,i){{r.querySelector(".lv-bar").style.width=((t[i]-MIN)/(MAX-MIN)*100)+"%";r.querySelector(".lv-val").textContent=f(t[i]);r.classList.toggle("is-low",t[i]===lo)}});
st.textContent=(on?(on===cbs.length?"Fully leveled: ":"Leveling: "):"As submitted: ")+Math.round((hi/lo-1)*100)+"% spread";all.textContent=on===cbs.length?"Reset":"Level all"}}
cbs.forEach(function(c){{c.addEventListener("change",draw)}});all.addEventListener("click",function(){{var s=!Array.prototype.every.call(cbs,function(c){{return c.checked}});cbs.forEach(function(c){{c.checked=s}});draw()}});
requestAnimationFrame(draw);}})();
</script>'''


body = '''<p class="story"><b>Bid day, 1:40 pm.</b> The general contractor’s estimator has four numbers on the screen for the drywall and framing package, and the prime bid is due at 4:00. The low one is $612,000. The high one is $801,000. Between the lowest sub and the next one sits $43,000, which is exactly the kind of money that wins a hard-bid job when it goes straight into the prime number. Every instinct on a bid day says to plug the low number and move on to the next package.</p>
<p>The four subs bid the same drawings, the same specs and the same addendum. A 31% spread on identical documents almost always means the subs priced different scope, and the cover letters, exclusions and quantities say where. The estimator has a little over two hours to find it.</p>
''' + EX + '''
<h2 id="low">Why isn’t the low bid always the lowest?</h2>
<p>Each toggle below is one gap the estimator found that afternoon: something a bid left out, priced as a guess, or counted twice. Turn them on one at a time and watch the bars, and the low bidder, move.</p>
''' + lv_widget() + '''
<p>With every gap priced, the spread falls from 31% to 11%, and the order changes. Sub B is now low by $18,000. Sub A, who looked $43,000 cheaper than B at 1:40, turns out to be $18,000 more expensive. None of the subs made an arithmetic error, and none of them was trying to hide anything. They read the same package differently, and the totals on the bid form don’t show that.</p>

<h2 id="gaps">Where do scope gaps hide in a bid?</h2>
<p>The estimator starts with the cover letters. Sub A’s says “firestopping by others,” which sounds harmless until you ask who the others are. There’s no firestopping package on this job, so the others are the general contractor. Head-of-wall joints and penetrations at the rated partitions come to about $28,000, and if nobody carries them at bid they arrive later as a change order, with markup, at a point when nobody is competing for the work. An exclusion is a list of things you’re about to buy; the open question is from whom.</p>
<p>The same letter carries a $10,000 allowance for patching around the MEP rough-in. The estimator’s own takeoff puts that work at $34,000. An allowance that low hands the risk back to the general contractor, and the sub bills the overrun later at time and material. Allowances make sense for work nobody can measure yet. When the scope is drawn, as it is here, the allowance should be replaced with a price, and the difference of $24,000 goes into A’s leveled number.</p>
<blockquote class="pull">An exclusion, read properly, is a list of things you’re about to buy.</blockquote>
<p>By 2:30 the estimator is on Sub B, whose bid looks clean apart from one line: exactly $50,000 for Level 5 finish at the feature walls. A real takeoff almost never lands on a round number, so a round number on a specialty finish usually means a guess made under time pressure. Measuring the feature walls gives 6,800 SF, about $66,000. The missing $16,000 still has to come from somewhere, and it’s better found now than in the first pay application.</p>
<p>Back on Sub A, the quantities are off too. A’s board count is 9,000 SF lower than the other three, and the other three agree with each other within a few percent. When one bidder is far off and the rest cluster, the usual explanation is a missed area rather than a better method. A five-minute call (“what did you measure on A-202?”) confirms it: a corridor ceiling on level 2 and the shaft walls, about $25,000. Three gaps in, A’s $612,000 is really $689,000.</p>
<p>Sub D, the high bidder, has the opposite problem. D included the installation of hollow metal frames and doors, which this project carries in the carpentry package. It’s generous, and it’s also $38,000 the owner would pay twice if D and the carpentry sub were both awarded as bid. D also priced overtime to meet “the schedule as shown,” but the schedule has float in the drywall window, so that $19,000 premium buys nothing. Both come out of D’s number, and both become questions for D before award. D drops to $744,000, still high, but no longer an outlier for reasons that have nothing to do with drywall.</p>

<h2 id="takeoff">What should you level bids against?</h2>
<p>All of this depended on the estimator having a scope list of their own, built from their own takeoff. That’s the step most often skipped on a bid day. Leveling to the most complete bid trusts whoever made the fewest mistakes, and leveling to the low bid inherits all its gaps. Your own takeoff shows what each bid is missing; comparing bids to each other only shows how they differ.</p>
<p>That’s also how we level bids at Ladder. The scope list comes from our takeoff, and every adjustment cites both the bid line and the drawing or spec behind our number, so anyone reading the table can check it. Questions go back to the subs before award, with the specific line and amount, so a sub who disagrees can show us their reading. If A really does have firestopping covered somewhere, or if their board count is right and ours is wrong, that’s what the call is for.</p>
<p>At 3:55 the prime bid goes in with Sub B’s number, plus $16,000 to carry the Level 5 finish properly, and three questions on their way to A and D. Before plugging a number like that, the estimator asks four questions. Is every exclusion carried by another package or by the leveled number? Does each quantity match the takeoff, and where it doesn’t, is the reason known? Has every allowance on drawn scope been replaced with a price? And will the sub confirm the leveled scope in writing in the subcontract?</p>'''
LV_FAQ = [
    ("What is bid leveling?", "Bid leveling adjusts subcontractor bids so they cover the same scope before you compare them. You price each exclusion, replace allowances on drawn scope with a real price, correct quantity gaps and take out scope that belongs to another package. What you get is one leveled number per bidder, for the same work."),
    ("What is the difference between bid leveling and bid tabulation?", "A bid tabulation lists the bids side by side as they were submitted. Leveling goes one step further and adjusts each bid to a common scope. A tabulation shows who bid lowest; a leveled comparison shows who is lowest for the scope you actually need."),
    ("When does bid leveling happen in construction?", "After the subcontractor bids arrive and before the number is used. For a general contractor on hard-bid work that is bid day, before the prime bid goes in. For owners and construction managers it happens during buyout or before a contract is awarded."),
    ("How do you level bids?", "Start from your own takeoff and scope list, not from the low bid. Read each cover letter for exclusions and allowances, compare each bidder’s quantities with the takeoff, move scope that belongs to another package, and price every gap. Then send the specific line and amount back to each bidder before award, and confirm the leveled scope in the subcontract."),
]
article(G1, "Bid leveling: why bids on the same drawings come in 30% apart | Ladder",
        "A bid day leveling example with an interactive chart: four drywall bids from $612,000 to $801,000, the exclusions, allowances, plugged numbers, scope split and quantity gaps behind the spread, and how leveling changed who was low.",
        'Why bids on the same drawings <span class="accent">come in 30% apart</span>',
        "On bid day, four drywall numbers came in $189,000 apart. Two hours later the low bidder wasn’t low.",
        "<ul><li>Raw bid totals almost never cover the same scope.</li><li>Leveling means pricing what each bid left out, against your own takeoff.</li><li>The gaps hide in exclusions, allowances, round numbers, quantity and scope split.</li></ul>",
        [("low", "The low bid wasn’t low"), ("gaps", "Two hours, six gaps"), ("takeoff", "Level to your takeoff")],
        body, [("", "Ladder"), (HUB, "Guides"), (G1, "Bid leveling")],
        [("bid-management/", "The service", "Bid management and leveling"), (G2, "Next guide", "What an estimate costs")],
        faqs=LV_FAQ,
        intake_title='Bids in? <span class="accent">We’ll level them.</span>')
# ------------------------------------------------------------------ G2 cost & timing
def hc_widget():
    return '''<div class="lv hc">
<div class="hc-in">
<label>Building<select data-k="type"><option value="1">Multifamily, repetitive</option><option value="2.5">K–8 school</option><option value="1.8">Office interior fit-out</option></select></label>
<label class="lv-t"><input type="checkbox" data-k="mep" checked /><span><b>MEP drawings in the set</b><small>Without them, MEP becomes allowances that need more review</small></span></label>
<label class="lv-t"><input type="checkbox" data-k="unique" /><span><b>Every floor different</b><small>Nothing repeats, so every floor is measured</small></span></label>
<label class="lv-t"><input type="checkbox" data-k="price" checked /><span><b>Priced estimate</b><small>Off means quantities only</small></span></label>
<label class="lv-t"><input type="checkbox" data-k="add" /><span><b>Addendum mid-estimate</b><small>Affected trades rerun and reviewed again</small></span></label>
</div>
<div class="hc-bars"></div>
<div class="cf-out"><div><small>Hours</small><b class="hc-h">54</b></div><div><small>Business days</small><b class="hc-d">7–9</b></div><div><small>Measuring share</small><b class="hc-m">26%</b></div></div>
</div>
<script>
(function(){var w=document.currentScript.previousElementSibling,S=[["Read and triage",6],["Measure",14],["RFIs",10],["Pricing",16],["Review",8]],box=w.querySelector(".hc-bars");
box.innerHTML=S.map(function(s){return '<div class="lv-row"><span class="lv-name">'+s[0]+'</span><div class="lv-track"><div class="lv-bar"></div><span class="lv-val"></span></div><span></span></div>'}).join("");
function g(k){var e=w.querySelector('[data-k="'+k+'"]');return e.type==="checkbox"?e.checked:+e.value}
function draw(){var m=g("type"),h=S.map(function(s){return s[1]*m});if(g("unique"))h[1]*=2;if(!g("mep")){h[1]*=.85;h[2]*=1.3;h[4]*=1.4}if(!g("price"))h[3]=0;if(g("add"))h=h.map(function(x){return x*1.25});
h=h.map(Math.round);var t=h.reduce(function(a,b){return a+b},0),mx=Math.max.apply(0,h.concat(40));
w.querySelectorAll(".hc-bars .lv-row").forEach(function(r,i){r.querySelector(".lv-bar").style.width=(h[i]/mx*100)+"%";r.querySelector(".lv-val").textContent=h[i]+" h"});
var lo=Math.ceil(t/10)+1;w.querySelector(".hc-h").textContent=t;w.querySelector(".hc-d").textContent=lo+"–"+(lo+2);w.querySelector(".hc-m").textContent=Math.round(h[1]/t*100)+"%"}
w.querySelectorAll("input,select").forEach(function(e){e.addEventListener("change",draw)});draw();})();
</script>'''


body = '''<p class="story"><b>Two 40,000 SF buildings can be a three-day estimate and a three-week one.</b> Square footage is the number everyone quotes when they ask what an estimate costs, and it’s almost the least useful number in the conversation. The effort is set by things the floor area doesn’t show: how many trades are in scope, how much of the building repeats, how complete the set is, and how fast the design team answers questions. That’s why an estimating fee quoted per square foot, before anyone has opened the drawings, is either padded or about to change.</p>
<p>Follow one project hour by hour, then change one thing at a time. The project here is a four-story mixed-use building, retail at grade with three floors of apartments above, issued as a full permit set with one addendum, estimated across all trades and priced.</p>
''' + EX + '''
<h2 id="hours">How long does a construction estimate take?</h2>
<p>The estimate took 54 hours of work. Six went into reading and triaging the set: which revision governs, which sheets are missing, what the scope split is. That step is short, but the proposal comes out of it, and so does every assumption the estimate will carry. Fourteen hours went into measuring and writing lines, which is the step people picture when they think of a takeoff, and the one that has changed most. Most of the measuring is now done by our agents, and our estimators check the traces and settle what the drawings leave ambiguous. Ten hours went into conflicts and RFIs: writing them, chasing them, and updating lines when the answers came back. Sixteen went into pricing, unit rates and sub quotes on the big trades and general conditions, and eight into a senior review of missing scope, structure and ratios against similar buildings.</p>
<p>Measuring, the visible part of the job, is about a quarter of the work, and the hours don’t set the calendar. Fifty-four hours of work took seven to nine business days, and most of that time was spent waiting for the design team to answer RFIs. Try changing the project below and watch where the hours move.</p>
''' + hc_widget() + '''
<h2 id="moves">What makes an estimate take longer?</h2>
<p>The building type is the biggest lever. A repetitive multifamily building measures one typical unit and multiplies it; the 48 apartments here are really four or five unit types, measured carefully once. A K–8 school of the same area has almost no repetition: every classroom wing, the gym, the kitchen and the site are their own small projects, with heavy MEP and casework on top, and it takes about two and a half times the effort. An office fit-out sits in between, around 1.8 times, because the drawings are simpler but existing conditions, demolition and phasing add work the drawings only hint at.</p>
<blockquote class="pull">Measuring is now cheap. Review is what you shouldn’t cut.</blockquote>
<p>A missing MEP set feels like it should be faster, since there’s less to measure, but MEP then goes in as parametric allowances, and those need assumptions, ratios and more review to be worth anything. The net is usually about twenty percent more effort. Asking for quantities only removes the pricing step, roughly sixteen hours on this project, but leaves the review in place, because unchecked quantities sent to subs come back as unchecked bids. And an addendum in the middle of an estimate costs fifteen to thirty percent of the original effort: the affected trades are rerun and the review is repeated, and a large addendum touches nearly every line. A short bid date leaves these hours as they are; it puts more people on the job in parallel and removes the time to wait for answers, so more lines go out on assumptions.</p>

<h2 id="cheap">What does a cheap estimate really cost?</h2>
<p>The fee is the cost you see; what the estimate misses usually costs more. In our <a href="''' + link(G2, G3) + '''">drawings vs specs example</a>, an addendum upsized two rooftop units, and $18,000 of roof framing followed from it without ever being drawn. At bid time that’s one line. Found during construction, it’s a change order with markup, a resequenced steel delivery, a week lost on the roofing schedule, and a dispute about who should have caught it. That one item costs more than the difference in fee between a careful estimate and a fast one. When an estimate is cheap, the review is usually what got cut, because it’s the step the client never sees.</p>
<p>So when two estimating proposals arrive at different prices, it’s worth checking that they describe the same job before comparing the numbers. Are MEP, sitework and general conditions in both? Is one priced and the other quantities only? Does one deliver a spreadsheet and the other the calculations, marked-up drawings and draft RFIs behind it? Is there a second-person review before delivery, and by whom? And what happens, and what does it cost, when an addendum arrives? The cheapest way to get an estimate faster, meanwhile, has nothing to do with the estimator: send one complete issue and hold changes until delivery, put the scope split and bid date in the first email, name one person on the design team who answers RFIs, and send any earlier estimate, however rough. At Ladder the delivery date is fixed in the proposal, after we’ve looked at the set, because until then nobody knows which of these 54-hour stories the project is.</p>'''
article(G2, "How much does a construction estimate cost, and how long does it take? | Ladder",
        "What sets the effort and turnaround of a construction estimate, with an interactive hours calculator: a 40,000 SF project hour by hour, what moves the hours, same-size buildings compared, the cost of a cheap estimate, and how to compare proposals.",
        'What a construction estimate costs, <span class="accent">and how long it takes</span>',
        "Two 40,000 SF buildings can be a three-day estimate and a three-week one. Here’s where the hours go, and what moves them.",
        "<ul><li>Effort follows trades, repetition and how complete the set is, more than square footage.</li><li>Measuring is now the fast step. RFIs and review set the calendar.</li><li>A cheap estimate that misses scope costs more than the fee difference.</li></ul>",
        [("hours", "Where 54 hours go"), ("moves", "What moves the hours"), ("cheap", "What a cheap estimate costs")],
        body, [("", "Ladder"), (HUB, "Guides"), (G2, "What an estimate costs")],
        [(G1, "Previous guide", "Why bids come in 30% apart"), (G4, "Next guide", "Reading Hebrew drawings with OCR")],
        intake_title='Get a proposal <span class="accent">for your project.</span>')
# ------------------------------------------------------------------ G4 Hebrew OCR
HE = lambda t: f'<span lang="he" dir="rtl">{t}</span>'


def ob(rows, mx=1.0, dig=3, mark=None):
    """Static bar chart. rows: (label, value, cls, text|None). cls: '' | 'hi' | 'y'."""
    out = []
    for lab, v, cls, txt in rows:
        m = f'<span class="og-mark" style="left:{mark / mx * 100:.1f}%"></span>' if mark is not None else ""
        out.append(f'<div class="og-row"><span class="og-lab">{lab}</span><div class="og-track"><div class="og-fill {cls}" style="width:{v / mx * 100:.1f}%"></div>{m}</div><span class="og-v">{txt or f"{v:.{dig}f}"}</span></div>')
    return '<div class="og-bars">' + "".join(out) + "</div>"


OCR_ENG = [("Tesseract, tessdata_best heb", .828, .84, "Apache-2.0", "CPU"), ("Surya 2.5", .827, .91, "Apache-2.0 code; OpenRAIL weights", "GPU"),
           ("paddleocr-hebrew", .825, .77, "Apache-2.0", "CPU"), ("Tesseract, standard heb", .816, .80, "Apache-2.0", "CPU"),
           ("Indra", .770, .89, "Apache-2.0 code; OpenRAIL-M weights", "CPU"), ("HeOCR R7", .68, .83, "Apache-2.0", "CPU (trained on old books)"),
           ("HeOCR R8b", .61, .82, "Apache-2.0", "CPU (trained on old books)")]
OCR_CMB = [("Best single engine", .83, .84), ("Union: every word either engine reads", .92, .80), ("Two-of-three vote", .86, .94)]
OCR_DEC = [("Surya 2.5 (server)", .552, .811, ""), ("Tesseract, tessdata_best", .841, .916, ""), ("Judge, one reader", .902, .936, "hi"), ("Judge, two readers", .908, .936, "y")]
OCR_GATES = [("Words read right on the key", "≥ 0.858", "0.908", 1), ("Junk phrases, unseen round", "43% → ≤ 5%", "39.4%", 0), ("Scale captions on 2 sheets", "both parse", "0 of 2", 0)]

cmb_html = "".join(f'<div class="og-pair"><div class="og-pl">{n}</div>' + ob([("", r, "hi", None)], dig=2) + ob([("", p, "", None)], dig=2) + "</div>" for n, r, p in OCR_CMB)
gates_html = "".join(f'<div class="og-gate{"" if ok else " f"}"><span class="og-tag">{"Pass" if ok else "Fail"}</span><b>{got}</b><div>{lab}</div><small>Target: {tgt}</small></div>' for lab, tgt, got, ok in OCR_GATES)
rd = lambda t: f'<span class="og-rd" lang="he" dir="rtl">{t}</span>'

body = f'''<div class="og-slab"><b>0.908</b><span>words read right, against 0.841 for the best single engine</span></div>
<figure style="margin-top:0"><img src="../../assets/guides/hebrew-ocr-crop.webp" alt="Crop of a Hebrew architectural floor plan with room-data tables. Each Hebrew word is boxed: green where Tesseract read it correctly, red where it missed it." width="1400" height="620" /><figcaption><span class="og-key"><i style="border-color:#1f9d55;background:#1f9d5533"></i>read right</span><span class="og-key"><i style="border-color:#e6261f;background:#e6261f33"></i>missed</span>Tesseract on a floor-plan crop: 161 of 200 Hebrew words (0.805). Misses gather on abbreviations and joined words.</figcaption></figure>
<div class="og-figs"><div><b>6</b><span>OCR engines benchmarked</span></div><div><b>2,559</b><span>Hebrew words in the answer key</span></div><div><b>0.83</b><span>ceiling of every single engine</span></div><div><b>+0.061</b><span>lift from the LLM judge</span></div><div><b>+0.006</b><span>lift from a second engine</span></div></div>

<h2 id="why">The words on a drawing are the estimate</h2>
<p>A contractor pricing a building reads the drawings for more than geometry. Room names say what each space is: {HE("מחסן")} (storeroom), {HE("לובי")} (lobby), {HE('ממ"ד')} (safe room). Finish tables say what goes on each floor, wall and ceiling. Notes give the wall type, the ceiling system and the fire rating. The scale caption, {HE('קנ"מ 1:50')}, turns millimetres on paper into square metres on site. If a word is missed, an item is missed. If the scale is misread, every quantity on the sheet is wrong.</p>
<p>In the US, most drawing sets we see still carry a text layer: the PDF knows its words. Israeli sets often don’t. Many are exported with CAD stroke fonts converted to vector lines, so the PDF holds thousands of tiny strokes and no characters. In the tender round we test on below, <strong>all 12 of 12 pages</strong> were like this. The only way to read them is to look at them, which means OCR.</p>
<p>We needed to know how well OCR can read Hebrew drawings, which engine to use, and whether combining engines helps. This article reports what we measured.</p>

<h2 id="hard">Why Hebrew drawings defeat standard OCR</h2>
<p>Hebrew OCR is a solved problem for books. Drawings are a different domain, and most of what makes them hard is missing from the data OCR models are trained on.</p>
<div class="og-hard">
<div><span class="og-eg" lang="he" dir="rtl">קנ"מ 1:50</span><p><strong>Mixed direction.</strong> Right-to-left words sit beside left-to-right numbers, ratios and dimensions on the same line. Engines often split the line or reverse its order.</p></div>
<div><span class="og-eg" lang="he" dir="rtl">ע"ג · מ"ר · ממ"ד</span><p><strong>Abbreviations.</strong> Drawings are full of abbreviations marked with gershayim (″). They are short and rare in prose, so a language model built into an engine pushes them toward common words.</p></div>
<div><span class="og-eg">Stroke fonts</span><p><strong>CAD lettering.</strong> Single-line engineering fonts with even strokes and odd letter shapes, nothing like book type.</p></div>
<div><span class="og-eg">Hollow letters</span><p><strong>Outline-only text.</strong> Room names and captions are often drawn as letter outlines with no fill. Every free engine we tried fails on these.</p></div>
<div><span class="og-eg">Tiny, dense</span><p><strong>Tables and tags.</strong> Finish schedules and room tags pack 2–3 mm text into cells crossed by grid lines and hatching.</p></div>
<div><span class="og-eg">Rotated</span><p><strong>Turned blocks.</strong> Title blocks and notes run at 90°, sometimes on the same sheet as upright text.</p></div>
</div>

<h2 id="test">What we tested, and how we scored it</h2>
<p>We asked two questions in order:</p>
<ul><li><strong>Which single engine reads Hebrew drawings best?</strong> We took six engines with permissive licences, from classic Tesseract to newer neural readers, including two trained specifically on Hebrew.</li>
<li><strong>Can combining engines beat the best one?</strong> First as a cheap offline vote, then as a production pipeline with an LLM as judge.</li></ul>
<h3>An answer key that writes itself</h3>
<p>Hand-typing a key for thousands of drawing words is slow and error-prone. Instead we found drawing sets that do keep a text layer, set in the same CAD Hebrew fonts as the printed lettering. We render each page to an image, give the engine only the image, and match the Hebrew words it returns against the page’s own hidden text. Every Hebrew word on the sheet is counted, and the key can’t drift.</p>
<p>The key is <strong>7 architectural sheets from one public-sector office building, 2,559 Hebrew words</strong>: floor plans, room-data tables, finish schedules and title blocks. We dropped three electrical sheets from the same set because their text layer is itself scrambled ({HE("הרואת")} where the sheet prints {HE("תאורה")}, “lighting”). A key you can’t trust is worse than no key.</p>
<figure><img src="../../assets/guides/hebrew-ocr-sheet.webp" alt="Whole floor-plan sheet: a long office floor with room tags, dimension strings and quantity tables, all lettered in Hebrew." width="1531" height="766" loading="lazy" /><figcaption>One key sheet in full. A typical sheet carries 200–670 Hebrew words, mostly short tags, table cells and notes, not paragraphs. Title block blurred.</figcaption></figure>
<h3>Two measures, and a held-out round</h3>
<ul><li><strong>Words read right</strong> (recall): the share of key words the system returns. This is the main measure, because a missed word is a missed item.</li>
<li><strong>Precision / real-word share</strong>: the share of what the system returns that is real key words, not noise.</li></ul>
<p>We also ran the full pipeline on a separate, unseen tender round of 12 sheets with no text layer at all. There we measured what the key can’t show: how much junk comes out, and whether scale captions survive.</p>

<h2 id="engines">Six engines, one ceiling: about 83%</h2>
<p>The first result surprised us. Engines with very different designs (a 1990s-lineage classic, a transformer reader, a Hebrew-specific fine-tune) landed within 0.003 of each other.</p>
<div class="og-chart">{ob([(e[0], e[1], "hi" if i == 0 else "", None) for i, e in enumerate(OCR_ENG)], mark=.858)}
<p class="og-cap">Dark bar = best of the group. Dashed line = 0.858, the bar we later set for the combined system (best single + 0.03).</p></div>
{tw(["Engine", "Words read right", "Real-word share", "Licence", "Runs on"], [[e[0], f"{e[1]:.3f}", f"{e[2]:.2f}", e[3], e[4]] for e in OCR_ENG], num_cols=(1, 2))}
<p>Two engines trained on Hebrew (HeOCR) did worst: they learned from old printed books, and drawings look nothing like that. Surya, a modern transformer, had the cleanest output (91% real words) but needs a GPU, about 6.5 minutes a page on a laptop CPU. Swapping Tesseract’s default Hebrew model for its larger <code>tessdata_best</code> model was worth about one point, for free.</p>
<p>The ceiling raised a question: if the engines are this different, do they miss <em>the same</em> words?</p>

<h2 id="idea">The idea: collect several readings, let a judge decide</h2>
<p>They don’t miss the same words. When we pooled each engine’s words per page offline, taking every word that either Tesseract or Surya read, recall jumped from 0.83 to <strong>0.92</strong>. The engines fail in different places: one stumbles on abbreviations, another on dense tables, another on stroke shapes. The correct reading is usually there in someone’s output. The hard part is picking it.</p>
<div class="og-chart">{cmb_html}<p class="og-cap">Each pair: words read right (dark), real-word share (light). Offline combination of per-page word sets, no model involved.</p></div>
<p>A plain union picks up every engine’s noise too (real-word share falls to 0.80). A two-of-three majority vote is cleaner, 0.86 recall and 0.94 real-word share, better than any single engine on both measures. But a vote can only choose a reading that two engines happen to agree on. When all of them are a little wrong, it can’t fix the word.</p>
<blockquote class="pull">So we stopped voting and started judging.</blockquote>
<p>The design has three steps:</p>
<ul><li><strong>Read the same region several ways.</strong> Each text region on the sheet is read by more than one engine.</li>
<li><strong>Line up the readings.</strong> Readings that cover the same spot are aligned into one set of candidates for that phrase: what engine A saw, what engine B saw.</li>
<li><strong>Ask a judge.</strong> A multimodal LLM gets the image tile and the candidate readings, and returns the phrase as printed. It can pick one reading, combine them, or correct a letter when the image clearly shows it. It may not invent text that isn’t on the sheet.</li></ul>
<div class="og-flow" aria-label="Diagram: sheet tile, two readers, aligned readings, LLM judge, decided phrase">
<div class="og-st"><h3>Sheet tile</h3><div>A region of the drawing, rendered as an image</div></div><span class="og-ar" aria-hidden="true">→</span>
<div class="og-st"><h3>Readers</h3><div>Engine A and engine B read the same region independently</div></div><span class="og-ar" aria-hidden="true">→</span>
<div class="og-st"><h3>Aligned readings</h3><div>{rd("מחסן צ'וד")}{rd("מחסו איוד")}</div></div><span class="og-ar" aria-hidden="true">→</span>
<div class="og-st j"><h3>LLM judge</h3><div>Sees the image + both readings. Knows the drawing vocabulary.</div></div><span class="og-ar" aria-hidden="true">→</span>
<div class="og-st"><h3>Decided phrase</h3><div>{rd("מחסן ציוד")}“equipment store”</div></div>
</div>
<p class="og-cap">Illustration. Each reading is wrong in a different letter; the second is Surya’s real misreading from our tests. A vote has nothing to agree on, but a judge that can see the image and knows the term gets it right.</p>
<h3>Why a judge beats a vote</h3>
<p>A judge brings what the engines lack: <strong>the image and the context</strong>. It can see that a mark is a ″ and not a stray line, that {HE('ע"ג')} (“on top of”) is a normal drawing abbreviation, that a phrase sits in a finish-schedule cell and so is probably a material. The engines’ readings keep it anchored. It is correcting text that was detected, not reading the sheet from scratch, which keeps it fast, cheap and hard to fool into making things up.</p>

<h2 id="results">Results: the judge does almost all the work</h2>
<p>In production we run Tesseract (with <code>tessdata_best</code>) on every text region, Surya on a GPU service as the second reader, and Claude Opus as the judge. The first live run hit an access error on every Surya call, which by accident gave us a clean control: the judge with only one reader.</p>
<div class="og-chart">{ob([(d[0], d[1], d[3], None) for d in OCR_DEC], mark=.858)}</div>
{tw(["Setup (7 key sheets, 2,559 words)", "Words read right", "Precision"], [[d[0], f"{d[1]:.3f}", f"{d[2]:.3f}"] for d in OCR_DEC], num_cols=(1, 2))}
<blockquote class="pull">The judge with one reader scored 0.902. With two readers, 0.908.</blockquote>
<p>The judge alone added +0.061 over Tesseract. The second engine added +0.006 on top. Looking at the image and knowing the domain matters far more than having a second opinion. A good judge with one reading plus the picture already has most of what it needs.</p>
<p>The second reader was also weaker than expected: Surya scored 0.552 on the server, against 0.827 in our first local run. We haven’t found the cause yet; the rendering and the client path differ. Even at full strength, a second engine has little room to help once the judge is in place.</p>
<h3>Cost and speed of the second reader</h3>
<p>Surya needs a GPU. Warm, on one instance:</p>
<div class="og-chart">{ob([("Median", 30, "", "30 s"), ("95th percentile", 57, "", "57 s"), ("Slowest", 89, "hi", "89 s")], mx=89)}
<p class="og-cap">With one GPU and pages read in parallel, Surya was rate-limited on 5 of 12 pages; the system falls back to Tesseract alone. The judge for both runs cost about $5 in total over 19 pages.</p></div>

<h2 id="short">Where it falls short</h2>
<p>We set three gates before running anything, so the result couldn’t be argued after the fact. The judge passed the one that matters most and failed the other two, for reasons that taught us something.</p>
<div class="og-gates">{gates_html}</div>
<h3>A judge keeps the boundaries it is given</h3>
<p>Junk barely moved (43% → 39%) because the judge works <em>inside</em> each phrase the engine found. If Tesseract outlines a smudge of hatching as a “phrase”, the judge cleans its letters, but the phrase is still there. Correcting text and deciding what counts as text are separate jobs.</p>
<h3>You can’t judge what nobody read</h3>
<p>Two scale captions failed. One is set in hollow letters and the other sits in a title block rotated 90°. No engine detected any text there, so there was nothing for the judge to work with. Text that was never detected needs a different tool, such as a dedicated title-block reader. A better judge won’t help.</p>

<h2 id="cleanup">A guarded cleanup pass</h2>
<p>To attack junk directly, we added a second LLM pass after the judge. It may do exactly two things: <strong>join</strong> phrases that belong together (a scale word and its number, split by the engine) and <strong>drop</strong> phrases that are noise. Plain code then checks every drop: a phrase holding a digit, a scale word or a Hebrew word is never removed, whatever the model says.</p>
<p>The model proposed 129 joins and 867 drops. The guard accepted 153 joined phrases and 641 drops. Recall held at 0.902, so not one key word was lost. Scale captions that had been split now read whole: {HE('קנ"מ 1:50')}.</p>
<div class="og-chart">
<h3>Junk share, unseen round</h3>{ob([("Tesseract alone", 43.0, "", "43.0%"), ("After judge", 40.2, "", "40.2%"), ("After cleanup", 28.3, "hi", "28.3%"), ("Rule upper limit", .1, "", "0.1%")], mx=45)}
<h3>Junk among phrases of 3+ characters</h3>{ob([("After judge", 16.5, "", "16.5%"), ("After cleanup", 13.1, "hi", "13.1%")], mx=45)}
<h3>Phrases on the page</h3>{ob([("After judge", 2041, "", "2,041"), ("After cleanup", 1680, "hi", "1,680")], mx=2041)}
<p class="og-cap">“Rule upper limit” is the most a join-and-drop pass could achieve under the guard, measured for free from cached answers before the paid run.</p></div>
<h3>The 5% junk target measured the wrong thing</h3>
<ul><li>361 of the 476 phrases still counted as “junk” are one or two characters: <code>-</code>, <code>.</code>, <code>/</code>, a lone letter. They are real printed marks, and keeping them is correct.</li>
<li>About 100 are Hebrew lettering an engine read as Latin (<code>yam</code>, <code>msn</code>). They are real text, and dropping them would be wrong. The fix belongs in reading, not cleanup.</li></ul>
<p>On phrases of three or more characters, junk fell from 16.5% to 13.1%.</p>

<h2 id="takeaways">Takeaways</h2>
<ul><li><strong>Single OCR engines have a ceiling on drawings,</strong> and on Hebrew CAD lettering it sits near 83% whatever the engine’s design. A bigger model of the same kind won’t break through.</li>
<li><strong>Engines fail on different words.</strong> The right reading usually exists somewhere. Whoever picks it gets the gain.</li>
<li><strong>A judge with the image beats a vote among readers.</strong> It can fix words that no engine got fully right, and it does nearly as well with one reading as with two.</li>
<li><strong>Keep the judge on a leash.</strong> It corrects detected text and doesn’t invent new text. Code, not the model, has the final say on deletions.</li>
<li><strong>Know the judge’s blind spots.</strong> It can’t remove phrase boundaries that shouldn’t exist, and it can’t read text that no engine detected. Those need separate tools.</li>
<li><strong>Set gates before the run,</strong> and when one fails, check whether the gate measured the right thing.</li></ul>
<p class="ex-note">Sheet images show one key page. “Words read right” is recall against the page’s own text layer. Engine licences are as published by their authors at the time of testing.</p>'''
article(G4, "Reading Hebrew construction drawings with OCR: engines vs an LLM judge | Ladder",
        "A benchmark of six OCR engines on Hebrew CAD drawings against a 2,559-word answer key, with charts and annotated sheet crops: why every engine stalls near 83%, and how several readings judged by a multimodal LLM reach 91%.",
        'Reading Hebrew construction drawings: <span class="accent">why one OCR engine isn’t enough, and what is</span>',
        "Six OCR engines tested on Hebrew CAD drawings all top out near 83% of words. When we gave several engines’ readings of each phrase to a multimodal LLM acting as judge, recall rose to 91%. Most of that gain came from the judge, not from adding more readers.",
        "<ul><li>On Hebrew CAD lettering, every single OCR engine tops out near 83% of words.</li><li>Engines miss different words; a vote can’t fix a word they all got slightly wrong.</li><li>A multimodal LLM judge added 0.061. A second engine added 0.006.</li></ul>",
        [("why", "Why it matters"), ("hard", "Why Hebrew is hard"), ("test", "What we tested"), ("engines", "Single engines"), ("idea", "Readings + judge"),
         ("results", "Results"), ("short", "Where it falls short"), ("cleanup", "Cleanup"), ("takeaways", "Takeaways")],
        body, [("", "Ladder"), (HUB, "Guides"), (G4, "Hebrew drawing OCR")],
        [("quantity-takeoff/", "The service", "Quantity takeoff"), (G3, "Next guide", "When drawings and specs disagree")],
        intake_title='Hebrew drawing set? <span class="accent">Send it over.</span>')

print("en guides ok")
