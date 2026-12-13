# -*- coding: utf-8 -*-
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import *

SCRIPTS = ("intake.js?v=2",)
EN = "en"
HUB = "guides/"
G1, G2, G3 = "guides/bid-leveling/", "guides/estimate-cost-and-timing/", "guides/drawing-spec-conflicts/"
GUIDES = [
    (G3, "Worked example", "When the drawings and specs disagree: from conflict to RFI", "Three conflicts in one bid set, $121,000 of scope, and three bidders who each read it differently. What to ask, and what to carry when the RFI deadline has passed."),
    (G1, "Worked example", "Why bids on the same drawings come in 30% apart", "Four drywall bids from $612,000 to $801,000. Where the scope gaps hide, and how leveling changed who was low."),
    (G2, "Guide", "What a construction estimate costs, and how long it takes", "One 40,000 SF project hour by hour, three buildings of the same size with very different effort, and what a cheap estimate really costs."),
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


def article(p, title_tag, desc, h1, lede, tldr, toc, body, crumbs, nxt, extra_ld=(), intake_title=None):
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
    main += intake(intake_title, lang=EN)
    page(p, title_tag, desc, main, [article_ld(p, re.sub(r"<[^>]+>", "", h1), desc), crumbs_ld(crumbs), *extra_ld], og_title=title_tag, scripts=SCRIPTS)


# ------------------------------------------------------------------ hub
CR = [("", "Ladder"), (HUB, "Guides")]
cards = "".join(f'<a class="gcard" href="{link(HUB, t)}"><span class="k">{k}</span><h3>{h}</h3><p>{d}</p><span class="go">Read →</span></a>' for t, k, h, d in GUIDES)
main = hero(HUB, CR, 'Guides for <span class="accent">takeoffs, estimates and bids</span>', "Worked examples from the estimating desk: where money hides in a bid set, how bids drift apart, and what an estimate takes.")
main += f'''  <section class="sec tint" id="list"><div class="wrap"><div class="gcards">{cards}</div>
  <div class="teaser" style="margin-top:1.5rem"><div class="teaser-head"><div><h3>Sample estimate</h3><p>Estimate lines with the drawing, calculation and review result behind each quantity, plus the findings report.</p></div><a class="btn btn-dark" href="{link(HUB, 'sample/')}">See the sample <span class="arr">→</span></a></div></div>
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


body = f'''<p class="story"><b>Three bids came back on the same set.</b> On three lines alone they were $74,000 apart, and the low bidder was $92,000 short of what the documents, read together, actually require. Nobody made an arithmetic error. Each bidder read the same three conflicts differently and priced the reading that suited them, and the owner, comparing totals, saw a clear winner.</p>
<p>The project is a three-story, 38,000 SF office and retail building, issued as a bid set plus one addendum. On the first read our agents flagged 41 places where two documents disagree. Most were cosmetic: a room name that changed between plan and finish schedule, a detail tag pointing to the wrong sheet. Three of them moved money, and each moved it in a different way, which is why they’re worth following one at a time.</p>
{EX}
<h2 id="reading">Choose your reading</h2>
<p>Before the detail, try being the bidder. For each conflict, pick how you’d carry it, or load how each of the three bidders read the set. The gap at the right is what doesn’t disappear when you leave it out of a bid: it comes back after award, when the competition is over.</p>
''' + cf_widget() + f'''
<h2 id="three">Three conflicts, three kinds of money</h2>
<p>The first conflict is the smallest and the least negotiable. Hardware set 4 covers twelve doors. Spec section 08 71 00 lists a closer in the set; the door schedule on A-601 shows none. It looks like a coin toss until you open the life-safety plan, G-101, and see that eight of those twelve doors are 90-minute openings. A rated door needs a self-closing device whatever the schedule says, so at least eight closers aren’t a matter of reading at all. They’re required by code, and the fire marshal will not sign off without them. At about $540 a door installed, all twelve come to $6,480. The amount is small but certain: a bidder who prices zero will get it back as a change order.</p>
<div class="vs">
<figure>{sched_svg}<figcaption><b>The drawings:</b> the door schedule on A-601 shows no closer for set 4.</figcaption></figure>
<figure><div class="spec">08 71 00 Door Hardware, §2.4<br/><br/>Hardware set 4: hinges, lockset, <mark>closer</mark>, kick plate, silencers.</div><figcaption><b>The spec:</b> section 08 71 00 includes a closer in set 4.</figcaption></figure>
</div>
<p>The RFI that went out shows what a useful question looks like. It quoted both sources, said what the conflict affected, and proposed a default, so the design team only had to answer yes or no:</p>
<div class="callout"><b>RFI #9 · Closers, hardware set 4</b><br/>Spec 08 71 00 §2.4 includes a closer in hardware set 4. The door schedule on A-601 shows none. Eight of the twelve set 4 doors are fire-rated per G-101. Please confirm closers on the remaining four. Until answered, the estimate carries closers on the eight rated doors.</div>
<p>The second conflict is the one takeoff software can’t see. Detail 5/A-501 shows a single-ply membrane over 3 inches of polyiso. Spec section 07 54 23 calls for two layers totalling 5.5 inches, with a half-inch cover board, sized to meet the energy code. Every bidder measured the same 14,200 SF of roof, and the takeoffs matched to the foot. The estimates didn’t, because the spec assembly costs about $3.10 more per square foot: $44,000 on the field of the roof alone.</p>
<div class="vs">
<figure>{roof_svg}<figcaption><b>The drawings:</b> detail 5/A-501 shows single-ply over 3″ polyiso.</figcaption></figure>
<figure><div class="spec">07 54 23 TPO Roofing, §2.3<br/><br/>Insulation: <mark>two layers polyiso, 5.5″ total</mark>, staggered joints, ½″ <mark>cover board</mark>, fully adhered.</div><figcaption><b>The spec:</b> two layers and a cover board, sized to the energy code R-value.</figcaption></figure>
</div>
<p>And the gap doesn’t stop at the field. Another two and a half inches of insulation lifts the roof surface, so the parapet flashing gets taller, the wood blocking at every curb and edge gets deeper, and the drain bodies may need extension rings. Each of those is a few hundred dollars. Together they’re the reason a “same quantity” conflict deserves an RFI. Here the spec is almost certainly right, since the thinner assembly would fail the energy calculation, which means Bidder A either lost money on the roof or planned to recover it later.</p>
<blockquote class="pull">The document that governs is clear. It just only describes the first domino.</blockquote>
<p>The third conflict is the expensive one, and it came from an addendum. Addendum 1 upsized two rooftop units from 15 to 25 tons. The mechanical schedule was revised by narrative. The electrical and structural sheets were not reissued. Bigger units mean heavier curbs and added framing at two bays, about $18,000 on S-301; larger feeders, breakers and disconnects, about $24,000 across E-201 and the panel schedule; and the units themselves, $29,000. Bidder A priced the units. Bidder B priced the units and the electrical. Nobody priced the steel, because nobody draws steel that isn’t on a sheet. It’s the classic addendum conflict: the document that governs is clear, it just only describes the first domino. The question worth asking of every addendum is what else it changes, and whether that sheet was reissued.</p>

<h2 id="after">When the RFI deadline has passed</h2>
<p>The question deadline usually falls a week before bid day, and the answers arrive in the last addendum, or not at all. So a conflict is often still open when the number has to go in, and there are four ways to carry it. You can qualify the bid (“excludes closers not shown on the schedule”), which works when the owner reads qualifications carefully and fails when, as often happens, they’re ignored at award and argued about later. You can carry an allowance, which suits scope that’s real but undefined, at the cost of handing the owner a soft number to push on. You can price an alternate, the cleanest choice when both readings are reasonable, as the roof was before anyone checked the energy calculation. Or you can carry the worst case, which is right for code and life-safety items like the closers, and for conflicts where the governing document is clear, like the addendum, even though it may price you above bidders who didn’t look.</p>
<p>Our own default follows from that: the worst case on code-driven items, an alternate on cost-driven ones, and every open conflict written into the estimate log with its source sheets, so whoever reads the number knows what it assumes. You can see that log format in the <a href="{link(G3, "sample/")}">sample estimate</a>.</p>
<p>Many bidders lean on the order of precedence instead. The general conditions or Division 01 usually rank the documents: addenda over earlier documents, specs over drawings, large-scale details over small ones. That settles which document governs. It doesn’t tell you what the full scope is. In the rooftop unit case the addendum governs and nobody disputes it, yet the steel still isn’t drawn anywhere, and no precedence clause will put it into anyone’s bid. Precedence helps you win the argument during construction; finding the conflict before bid day avoids the argument. In our experience the places to look first are the same on almost every job: hardware sets against the door schedule and life-safety plan, roof and waterproofing assemblies against energy compliance, equipment schedules after an addendum, finish legends against room finish schedules, and any sheet reissued without the sheets that reference it.</p>'''
article(G3, "When the drawings and specs disagree: from conflict to RFI | Ladder",
        "A worked example of drawing and spec conflicts in a bid set, with an interactive bid picker: three conflicts, $121,000 of scope, how three bidders read them, the RFIs, what to carry after the RFI deadline, and where conflicts cluster.",
        'When the drawings and specs disagree: <span class="accent">from conflict to RFI</span>',
        "Three conflicts in one bid set. Three bidders read them three ways, and the low bid came in $92,000 short of what the documents require.",
        "<ul><li>On a complete set, most of the spread between bids comes from how bidders read conflicts, not from pricing.</li><li>A conflict changes the unit price or the knock-on scope more often than the count.</li><li>Before the RFI deadline, ask. After it, choose on purpose: qualify, carry an allowance, price an alternate or carry the worst case.</li></ul>",
        [("reading", "Choose your reading"), ("three", "Three conflicts"), ("after", "After the RFI deadline")],
        body, [("", "Ladder"), (HUB, "Guides"), (G3, "Drawings vs specs")],
        [("estimate-review/", "The service", "Estimate and takeoff review"), (G1, "Next guide", "Why bids come in 30% apart")],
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
<h2 id="low">The low bid wasn’t low</h2>
<p>Before the details, here’s where the afternoon ends up. Each toggle below is one gap the estimator found: something a bid left out, priced as a guess, or counted twice. Turn them on one at a time and watch the bars, and the low bidder, move.</p>
''' + lv_widget() + '''
<p>With every gap priced, the spread falls from 31% to 11%, and the order changes. Sub B is now low by $18,000. Sub A, who looked $43,000 cheaper than B at 1:40, turns out to be $18,000 more expensive. None of the subs made an arithmetic error, and none of them was trying to hide anything. They read the same package differently, and the totals on the bid form don’t show that.</p>

<h2 id="gaps">Two hours, six gaps</h2>
<p>The estimator starts with the cover letters. Sub A’s says “firestopping by others,” which sounds harmless until you ask who the others are. There’s no firestopping package on this job, so the others are the general contractor. Head-of-wall joints and penetrations at the rated partitions come to about $28,000, and if nobody carries them at bid they arrive later as a change order, with markup, at a point when nobody is competing for the work. An exclusion is a list of things you’re about to buy; the open question is from whom.</p>
<p>The same letter carries a $10,000 allowance for patching around the MEP rough-in. The estimator’s own takeoff puts that work at $34,000. An allowance that low doesn’t cover the risk. It hands the risk back to the general contractor, and the sub bills the overrun later at time and material. Allowances make sense for work nobody can measure yet. When the scope is drawn, as it is here, the allowance should be replaced with a price, and the difference of $24,000 goes into A’s leveled number.</p>
<blockquote class="pull">An exclusion, read properly, is a list of things you’re about to buy.</blockquote>
<p>By 2:30 the estimator is on Sub B, whose bid looks clean apart from one line: $50,000 for Level 5 finish at the feature walls. Exactly $50,000. A real takeoff almost never lands on a round number, so a round number on a specialty finish usually means a guess made under time pressure. Measuring the feature walls gives 6,800 SF, about $66,000. B isn’t being dishonest, but the missing $16,000 still has to come from somewhere, and it’s better found now than in the first pay application.</p>
<p>Back on Sub A, the quantities tell a story of their own. A’s board count is 9,000 SF lower than the other three, and the other three agree with each other within a few percent. When one bidder is far off and the rest cluster, the usual explanation is a missed area rather than a better method. A five-minute call (“what did you measure on A-202?”) confirms it: a corridor ceiling on level 2 and the shaft walls, about $25,000. Three gaps in, A’s $612,000 is really $689,000.</p>
<p>Sub D, the high bidder, has the opposite problem. D included the installation of hollow metal frames and doors, which this project carries in the carpentry package. It’s generous, and it’s also $38,000 the owner would pay twice if D and the carpentry sub were both awarded as bid. D also priced overtime to meet “the schedule as shown,” but the schedule has float in the drywall window, so that $19,000 premium buys nothing. Both come out of D’s number, and both become questions for D before award. D drops to $744,000, still high, but no longer an outlier for reasons that have nothing to do with drywall.</p>

<h2 id="takeoff">Level to your takeoff, not to the low bid</h2>
<p>All of this worked for one reason: the estimator had a scope list of their own, built from their own takeoff. It’s the step most often skipped on a bid day. Leveling to the most complete bid trusts whoever made the fewest mistakes, and leveling to the low bid inherits all its gaps. Your own takeoff shows what each bid is missing; comparing bids to each other only shows how they differ.</p>
<p>That’s also how we level bids at Ladder. The scope list comes from our takeoff, and every adjustment cites both the bid line and the drawing or spec behind our number, so anyone reading the table can check it. Questions go back to the subs before award, with the specific line and amount, so a sub who disagrees can show us their reading. If A really does have firestopping covered somewhere, or if their board count is right and ours is wrong, that’s what the call is for.</p>
<p>At 3:55 the prime bid goes in with Sub B’s number, plus $16,000 to carry the Level 5 finish properly, and three questions on their way to A and D. Before plugging a number like that, the estimator asks four questions. Is every exclusion carried by another package or by the leveled number? Does each quantity match the takeoff, and where it doesn’t, is the reason known? Has every allowance on drawn scope been replaced with a price? And will the sub confirm the leveled scope in writing in the subcontract?</p>'''
article(G1, "Bid leveling: why bids on the same drawings come in 30% apart | Ladder",
        "A bid day leveling example with an interactive chart: four drywall bids from $612,000 to $801,000, the exclusions, allowances, plugged numbers, scope split and quantity gaps behind the spread, and how leveling changed who was low.",
        'Why bids on the same drawings <span class="accent">come in 30% apart</span>',
        "Bid day. Four drywall numbers, $189,000 apart. Two hours later the low bidder wasn’t low.",
        "<ul><li>Raw bid totals almost never cover the same scope.</li><li>Leveling means pricing what each bid left out, against your own takeoff.</li><li>The gaps hide in exclusions, allowances, round numbers, quantity and scope split.</li></ul>",
        [("low", "The low bid wasn’t low"), ("gaps", "Two hours, six gaps"), ("takeoff", "Level to your takeoff")],
        body, [("", "Ladder"), (HUB, "Guides"), (G1, "Bid leveling")],
        [("bid-management/", "The service", "Bid management and leveling"), (G2, "Next guide", "What an estimate costs")],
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
<h2 id="hours">Where 54 hours go</h2>
<p>The estimate took 54 hours of work. Six went into reading and triaging the set: which revision governs, which sheets are missing, what the scope split is. That step is short, but the proposal comes out of it, and so does every assumption the estimate will carry. Fourteen hours went into measuring and writing lines, which is the step people picture when they think of a takeoff, and the one that has changed most. Most of the measuring is now done by our agents, and the people check the traces and settle what the drawings leave ambiguous. Ten hours went into conflicts and RFIs: writing them, chasing them, and updating lines when the answers came back. Sixteen went into pricing, unit rates and sub quotes on the big trades and general conditions, and eight into a senior review of missing scope, structure and ratios against similar buildings.</p>
<p>Measuring, the visible part of the job, is about a quarter of the work, and the hours don’t set the calendar. Fifty-four hours of work took seven to nine business days, and most of that time was spent waiting for the design team to answer RFIs. Try changing the project below and watch where the hours move.</p>
''' + hc_widget() + '''
<h2 id="moves">What moves the hours</h2>
<p>The building type is the biggest lever. A repetitive multifamily building measures one typical unit and multiplies it; the 48 apartments here are really four or five unit types, measured carefully once. A K–8 school of the same area has almost no repetition: every classroom wing, the gym, the kitchen and the site are their own small projects, with heavy MEP and casework on top, and it takes about two and a half times the effort. An office fit-out sits in between, around 1.8 times, because the drawings are simpler but existing conditions, demolition and phasing add work the drawings only hint at.</p>
<blockquote class="pull">Measuring is now the cheap part. The review is the part not to cut.</blockquote>
<p>A missing MEP set feels like it should be faster, since there’s less to measure, but MEP then goes in as parametric allowances, and those need assumptions, ratios and more review to be worth anything. The net is usually about twenty percent more effort. Asking for quantities only removes the pricing step, roughly sixteen hours on this project, but leaves the review in place, because unchecked quantities sent to subs come back as unchecked bids. And an addendum in the middle of an estimate costs fifteen to thirty percent of the original effort: the affected trades are rerun and the review is repeated, and a large addendum touches nearly every line. A short bid date leaves these hours as they are; it puts more people on the job in parallel and removes the time to wait for answers, so more lines go out on assumptions.</p>

<h2 id="cheap">What a cheap estimate costs</h2>
<p>The fee is the cost you see; what the estimate misses usually costs more. In our <a href="''' + link(G2, G3) + '''">drawings vs specs example</a>, an addendum upsized two rooftop units, and $18,000 of roof framing followed from it without ever being drawn. At bid time that’s one line. Found during construction, it’s a change order with markup, a resequenced steel delivery, a week lost on the roofing schedule, and a dispute about who should have caught it. That one item costs more than the difference in fee between a careful estimate and a fast one. When an estimate is cheap, the review is usually what got cut, because it’s the step the client never sees.</p>
<p>So when two estimating proposals arrive at different prices, it’s worth checking that they describe the same job before comparing the numbers. Are MEP, sitework and general conditions in both? Is one priced and the other quantities only? Does one deliver a spreadsheet and the other the calculations, marked-up drawings and draft RFIs behind it? Is there a second-person review before delivery, and by whom? And what happens, and what does it cost, when an addendum arrives? The cheapest way to get an estimate faster, meanwhile, has nothing to do with the estimator: send one complete issue and hold changes until delivery, put the scope split and bid date in the first email, name one person on the design team who answers RFIs, and send any earlier estimate, however rough. At Ladder the delivery date is fixed in the proposal, after we’ve looked at the set, because until then nobody knows which of these 54-hour stories the project is.</p>'''
article(G2, "How much does a construction estimate cost, and how long does it take? | Ladder",
        "What sets the effort and turnaround of a construction estimate, with an interactive hours calculator: a 40,000 SF project hour by hour, what moves the hours, same-size buildings compared, the cost of a cheap estimate, and how to compare proposals.",
        'What a construction estimate costs, <span class="accent">and how long it takes</span>',
        "Two 40,000 SF buildings can be a three-day estimate and a three-week one. Here’s where the hours go, and what moves them.",
        "<ul><li>Effort follows trades, repetition and how complete the set is, more than square footage.</li><li>Measuring is now the fast step. RFIs and review set the calendar.</li><li>A cheap estimate that misses scope costs more than the fee difference.</li></ul>",
        [("hours", "Where 54 hours go"), ("moves", "What moves the hours"), ("cheap", "What a cheap estimate costs")],
        body, [("", "Ladder"), (HUB, "Guides"), (G2, "What an estimate costs")],
        [(G1, "Previous guide", "Why bids come in 30% apart"), (G3, "Next guide", "When drawings and specs disagree")],
        intake_title='Get a proposal <span class="accent">for your project.</span>')
print("en guides ok")
