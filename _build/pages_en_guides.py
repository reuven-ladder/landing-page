# -*- coding: utf-8 -*-
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import *

SCRIPTS = ("intake.js?v=2", "he-interact.js?v=2")
EN = "en"
HUB = "guides/"
G1, G2, G3 = "guides/bid-set-checklist/", "guides/estimate-cost-and-timing/", "guides/drawing-spec-conflicts/"
GUIDES = [
    (G1, "Checklist", "What to send for a quantity takeoff or bid estimate", "Which drawings, specs and bid documents you need before ordering a takeoff, and what changes when something’s missing. Interactive, with a list you can forward to the design team."),
    (G2, "Guide", "What a construction estimate costs, and how long it takes", "What drives the fee and the delivery date, and how to compare estimating proposals."),
    (G3, "Worked example", "When the drawings and specs disagree: from conflict to RFI", "One conflict from start to finish: how it was found, the RFI, and what changed in the estimate."),
]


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
main = hero(HUB, CR, 'Guides for <span class="accent">takeoffs, estimates and bids</span>', "What contractors, owner’s reps and developers ask us before bid day, written so you can use it without calling us.")
main += f'''  <section class="sec tint" id="list"><div class="wrap"><div class="gcards">{cards}</div>
  <div class="teaser" style="margin-top:1.5rem"><div class="teaser-head"><div><h3>Sample estimate</h3><p>Estimate lines with the drawing, calculation and review result behind each quantity, plus the findings report.</p></div><a class="btn btn-dark" href="{link(HUB, 'sample/')}">See the sample <span class="arr">→</span></a></div></div>
  </div></section>
'''
main += intake(lang=EN)
page(HUB, "Guides to quantity takeoffs, estimates and bidding | Ladder", "Practical guides for construction takeoffs, estimates and bids: what to send for a takeoff, what an estimate costs, and what to do when drawings and specs disagree.",
     main, [{"@type": "CollectionPage", "@id": f"{SITE}/{HUB}#page", "name": "Guides to takeoffs, estimates and bids", "inLanguage": "en", "url": f"{SITE}/{HUB}",
             "hasPart": [{"@id": f"{SITE}/{t}#article"} for t, *_ in GUIDES]}, crumbs_ld(CR)], scripts=SCRIPTS)

# ------------------------------------------------------------------ G1 checklist
ITEMS = [
    ("Drawings", [
        ("arch", 1, "Architectural drawings, current issue", "Plans, sections, elevations", "Without the bid issue, any quantity can change after you’ve priced it."),
        ("struct", 1, "Structural drawings", "Foundations, framing, slabs, schedules", "Without structural drawings there are no concrete or steel quantities; structure goes in as a parameter per SF."),
        ("sched", 1, "Door, window and hardware schedules", "Types, sizes, counts, hardware sets", "Without schedules, openings are counted from plans only, with no type-by-type scope."),
        ("finish", 1, "Finish schedule", "Floor, wall and ceiling finishes by room", "Without a finish schedule, finishes go in on an assumption and an RFI opens."),
        ("mep", 1, "MEP and fire protection drawings", "At least floor plans and riser diagrams", "Without MEP drawings, those divisions go in as allowances, marked in the takeoff."),
        ("civil", 0, "Civil and site drawings", "Grading, paving, utilities, landscape", "Without civil, sitework goes in as an allowance or stays out of scope."),
    ]),
    ("Project manual", [
        ("div01", 1, "Divisions 00 and 01", "Bid form, alternates, unit prices, general requirements", "The bid form decides how quantities are grouped; Division 01 adds scope that isn’t drawn."),
        ("tech", 1, "Technical specifications", "Divisions 02 onward", "Specs set materials and methods. Without them, descriptions are too generic to price consistently."),
        ("geo", 0, "Geotechnical report", "", "Without it, excavation and foundations are measured on assumed soil and water conditions."),
    ]),
    ("Bid context", [
        ("addenda", 1, "All addenda, in order", "", "Every addendum can change quantities. Missing one means pricing a set that no longer exists."),
        ("date", 1, "Bid date and RFI cutoff", "", "The cutoff decides whether questions can be answered, or go into the bid as assumptions."),
        ("scope", 1, "Your scope split", "What’s in your contract, what’s by others or the owner", "Without it, scope can be counted twice or fall between packages."),
        ("existing", 0, "Existing estimate or takeoff", "", "If quantities already exist, we can review them instead of re-measuring, which is faster."),
        ("rates", 0, "Your rates or sub quotes", "", "Without them, pricing comes from our cost database and is labeled that way."),
    ]),
]
grp = ""
for g, items in ITEMS:
    rows = "".join(f'<label class="ck-i"><input type="checkbox" value="{v}" data-req="{r}" data-label="{l}" data-why="{w}"><span class="ck-t"><b>{l}{" · required" if r else ""}</b>{f"<span>{s}</span>" if s else ""}<span class="why">{w}</span></span></label>' for v, r, l, s, w in items)
    grp += f'<div class="ck-g"><h3>{g}</h3>{rows}</div>'
ck = f'''<div class="ck" data-ck data-lang="en">
  <div class="ck-groups">{grp}</div>
  <aside class="ck-out" aria-live="polite">
    <h3>Bid set readiness</h3>
    <div class="meter"><i></i></div>
    <p class="ck-score">Tick what you already have</p>
    <p class="ck-verdict">The list updates as you tick items.</p>
    <ol class="ck-missing"></ol>
    <button class="btn btn-dark" type="button" data-copy>Copy the missing items</button>
    <p class="ck-copied"></p>
    <a class="btn btn-outline" href="#start" data-need="Quantity takeoff / bill of quantities">Send what you have for a quote</a>
  </aside>
</div>'''
body = f'''<h2 id="checklist">The checklist</h2>
<p>Tick what’s already in the folder. Each item says what happens when it’s missing. At the end, copy the missing items and send them to the design team.</p>
</div></div></section>
<section class="sec tint" style="padding-top:2rem"><div class="wrap">{ck}</div></section>
<section class="sec"><div class="wrap art"><div class="ph">
<h2 id="missing">What happens when something’s missing</h2>
<p>A gap in the set doesn’t always stop the work. It changes what goes into the takeoff. There are four ways to handle it, and each has a cost:</p>
<table><thead><tr><th>Handling</th><th>When</th><th>The cost</th></tr></thead><tbody>
<tr><td><strong>Written assumption</strong></td><td>When there’s enough to make a reasonable call, such as a standard finish without a finish schedule.</td><td>If the assumption is wrong, the difference comes back as a change order.</td></tr>
<tr><td><strong>Allowance</strong></td><td>When a whole trade isn’t designed, such as MEP without drawings.</td><td>Bidders price risk, and bids become harder to compare.</td></tr>
<tr><td><strong>RFI</strong></td><td>When a conflict or gap changes price, and there’s time before the cutoff.</td><td>The line waits for an answer, or goes out on an assumption and gets updated.</td></tr>
<tr><td><strong>Excluded</strong></td><td>When the work belongs to another contract.</td><td>Someone else has to carry it. Make sure they do.</td></tr>
</tbody></table>
<div class="callout"><b>Rule of thumb:</b> a missing structural set or project manual changes many lines. A missing civil set changes one division. Chase the gaps that change the most first.</div>
<h2 id="order">What to collect first</h2>
<ol>
<li><strong>Architectural and structural drawings in one issue.</strong> Most quantities come from them.</li>
<li><strong>Schedules.</strong> They set the descriptions for openings and finishes.</li>
<li><strong>Divisions 00 and 01, and the technical specs.</strong> Without them, lines can’t be written so bidders price them the same way.</li>
<li><strong>Addenda.</strong> All of them, in order.</li>
<li><strong>MEP and civil.</strong> If they’re late, start without them and add them when they arrive.</li>
</ol>
<h2 id="send">How to send it</h2>
<p>One folder (Drive, Dropbox, BuildingConnected) with a subfolder per discipline and file names that include sheet number and revision. Where a sheet has several revisions, keep only the current one, or note which governs.</p>
<p>If something is still missing, send what you have. We’ll go through the set and come back with scope, fee and delivery date, and say what’s missing and how it affects the work.</p>'''
article(G1, "What to send for a quantity takeoff or bid estimate (checklist) | Ladder",
        "Interactive bid-set checklist: the drawings, specs and bid documents you need before ordering a quantity takeoff or estimate, what changes when something is missing, and how to send it.",
        'What to send for a <span class="accent">quantity takeoff or bid estimate</span>',
        "A checklist for contractors, owner’s reps and architects before ordering a takeoff. Tick what you have, and see what’s missing and what it changes.",
        "<ul><li>Required: current architectural and structural drawings, schedules, MEP drawings, Divisions 00 and 01, technical specs, all addenda, bid date and your scope split.</li><li>Helpful: civil drawings, geotechnical report, an existing estimate, your rates or sub quotes.</li><li>Anything missing goes into the takeoff as an assumption, an allowance or an RFI, and that affects how bids compare.</li></ul>",
        [("checklist", "The checklist"), ("missing", "When something’s missing"), ("order", "What to collect first"), ("send", "How to send it")],
        body, [("", "Ladder"), (HUB, "Guides"), (G1, "What to send")],
        [(G2, "Next guide", "What an estimate costs"), ("quantity-takeoff/", "The service", "Quantity takeoff for bidding")],
        extra_ld=[{"@type": "HowTo", "name": "How to prepare a bid set for a quantity takeoff", "inLanguage": "en",
                   "step": [{"@type": "HowToStep", "name": n} for n in ["Architectural and structural drawings in one issue", "Schedules", "Divisions 00 and 01 and technical specs", "All addenda, in order", "MEP and civil drawings"]]}],
        intake_title='Set ready? <span class="accent">Send it.</span>')

# ------------------------------------------------------------------ G2 cost & timing
body = '''<h2 id="fee">What drives the fee</h2>
<p>There’s no single price for an estimate, because two projects of the same size can take very different amounts of work. These are the factors that move it:</p>
<table><thead><tr><th>Factor</th><th>Why it matters</th></tr></thead><tbody>
<tr><td><strong>Trades in scope</strong></td><td>Concrete only is a different job from a full estimate with envelope, finishes, MEP and sitework. Each trade is another set of drawings to measure.</td></tr>
<tr><td><strong>Repetition</strong></td><td>A building with one typical floor repeated ten times measures faster than one where every floor is different, even at the same size.</td></tr>
<tr><td><strong>How complete the set is</strong></td><td>A complete set in one issue measures straight through. A partial or conflicting set needs RFIs, assumptions and updates.</td></tr>
<tr><td><strong>Existing estimate</strong></td><td>Reviewing an existing estimate is usually shorter than starting from scratch, as long as it’s complete enough.</td></tr>
<tr><td><strong>Pricing</strong></td><td>Quantities alone are enough to send to subs. Pricing is another step.</td></tr>
<tr><td><strong>Bid date</strong></td><td>A short deadline means more people in parallel and less time to wait for design-team answers.</td></tr>
</tbody></table>
<h2 id="time">What drives the timeline</h2>
<p>Turnaround has four steps. Only one of them is measuring:</p>
<ol class="flow">
<li><b>Receiving the set and a first read</b>What’s there, what’s missing, and which revision governs. The proposal comes out of this.</li>
<li><b>Measuring and writing the lines</b>The step that has changed most in recent years. Tools that measure from the drawings shorten it a lot.</li>
<li><b>RFIs</b>Depends on how fast the design team answers, not the estimator.</li>
<li><b>Review before delivery</b>A cost professional checks quantities, structure and missing scope. This is the step not to cut.</li>
</ol>
<div class="callout"><b>How it works at Ladder:</b> our AI agents read every sheet and do the measuring, so most of our cost professionals’ time goes into review, RFIs and pricing. The delivery date is set in the proposal, after we’ve looked at the set.</div>
<h2 id="compare">How to compare estimating proposals</h2>
<p>Two proposals at different prices often cover different work. Before you compare, check:</p>
<ul>
<li><strong>Same trades:</strong> are MEP and sitework in both?</li>
<li><strong>Priced or not:</strong> quantities only, or a priced estimate?</li>
<li><strong>What’s delivered:</strong> just a spreadsheet, or also calculations, marked-up drawings and draft RFIs?</li>
<li><strong>Who reviews:</strong> is there a second-person review before delivery?</li>
<li><strong>Revisions:</strong> what happens when an addendum arrives, and what does it cost?</li>
</ul>
<h2 id="faster">How to get it faster</h2>
<ul>
<li>Send a complete set in one issue, and hold changes until delivery where you can.</li>
<li>State your scope split and bid date in the first email.</li>
<li>Name one person on the design team who answers RFIs.</li>
<li>If there’s an existing estimate, send it too.</li>
</ul>'''
article(G2, "How much does a construction estimate cost, and how long does it take? | Ladder",
        "What drives the cost and turnaround of a construction estimate or quantity takeoff: trades in scope, repetition, completeness of the set, existing estimates and pricing. And how to compare estimating proposals.",
        'What a construction estimate costs, <span class="accent">and how long it takes</span>',
        "There’s no price list for an estimate. There are a few factors that set the scope of work, and knowing them makes proposals easier to compare and deadlines easier to hit.",
        "<ul><li>The fee depends on trades in scope, repetition, how complete the set is, any existing estimate, and pricing.</li><li>The timeline depends less on measuring and more on the set and how fast RFIs get answered.</li><li>To compare proposals, check they cover the same trades, deliverables and review.</li></ul>",
        [("fee", "What drives the fee"), ("time", "What drives the timeline"), ("compare", "Comparing proposals"), ("faster", "Getting it faster")],
        body, [("", "Ladder"), (HUB, "Guides"), (G2, "What an estimate costs")],
        [(G1, "Previous guide", "What to send for a takeoff"), (G3, "Next guide", "When drawings and specs disagree")],
        intake_title='Get a proposal <span class="accent">for your project.</span>')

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
body = f'''<h2 id="case">The case</h2>
<p>A three-story building going out to bid. In Division 08, hardware set 4 covers twelve doors. When our openings agent read the set, two documents said different things:</p>
<div class="vs">
<figure>{sched_svg}<figcaption><b>The drawings:</b> the door schedule on A-601 shows no closer for set 4.</figcaption></figure>
<figure><div class="spec">08 71 00 Door Hardware, §2.4<br/><br/>Hardware set 4: hinges, lockset, <mark>closer</mark>, kick plate, silencers.</div><figcaption><b>The spec:</b> section 08 71 00 includes a closer in set 4.</figcaption></figure>
</div>
<h2 id="matters">Why it matters</h2>
<p>Twelve closers is not a big number. But some of those doors are fire-rated, and a rated door needs a closer whatever the schedule says. If the estimate follows the schedule, the closers show up later as a change order. If it follows the spec on every door, it may carry closers the design didn’t intend.</p>
<p>And if the line goes out ambiguous, each bidder picks the reading that suits them, and the bids no longer cover the same thing.</p>
<h2 id="question">How to ask</h2>
<p>A good RFI quotes both sources, says what it affects, and proposes a default. This is the one that went out:</p>
<div class="callout"><b>RFI #9 · Closers, hardware set 4</b><br/>Spec 08 71 00 §2.4 includes a closer in hardware set 4. The door schedule on A-601 shows none. Eight of the twelve set 4 doors are fire-rated per the life-safety plan (G-101). Please confirm closers on the remaining four. Until answered, the estimate carries closers on the eight rated doors.</div>
<h2 id="change">What changes in the estimate</h2>
<ol class="flow">
<li><b>Before the answer</b>Closers priced on the 8 rated doors. The other 4 are marked open, with the assumption written in the log.</li>
<li><b>The answer</b>The architect confirms closers on all set 4 doors and updates the schedule in the next issue.</li>
<li><b>The update</b>The line goes from 8 to 12, the RFI closes with its date and answer, and the source column points to the new revision.</li>
</ol>
<p>You can see this kind of line, with its sources, in the <a href="{link(G3, 'approach/')}#check">how we work</a> page and the <a href="{link(G3, 'sample/')}">sample estimate</a>.</p>
<h2 id="types">Conflicts worth looking for</h2>
<table><thead><tr><th>Conflict</th><th>Example</th><th>What usually changes</th></tr></thead><tbody>
<tr><td>Drawing vs spec</td><td>Hardware in a set, roofing layers, insulation thickness</td><td>Unit price</td></tr>
<tr><td>Plan vs schedule</td><td>Window count on a floor vs the window schedule</td><td>Quantity</td></tr>
<tr><td>Architectural vs structural</td><td>Wall thickness or an opening that doesn’t match</td><td>Quantity, sometimes description</td></tr>
<tr><td>Between revisions</td><td>A sheet reissued without updating the sheets that reference it</td><td>Quantity, description or both</td></tr>
<tr><td>Addendum vs schedule</td><td>Equipment resized in an addendum but not in the schedule</td><td>Unit price</td></tr>
</tbody></table>
<div class="callout warn"><b>On order of precedence:</b> the contract or Division 01 usually says which document governs when they conflict. Even where it does, it’s cheaper to ask before bid day than to argue about it during construction.</div>'''
article(G3, "When the drawings and specs disagree: from conflict to RFI | Ladder",
        "A worked example of a drawing–specification conflict in a bid set: door hardware closers in the spec but not the schedule, how the RFI was written, what changed in the estimate, and the conflicts worth looking for before bid day.",
        'When the drawings and specs disagree: <span class="accent">from conflict to RFI</span>',
        "One conflict from start to finish: what we found, why it changes the bids, how the RFI was written, and what changed in the estimate.",
        "<ul><li>A drawing–spec conflict usually changes unit price or scope, not just the count.</li><li>A line that goes out ambiguous invites different readings from bidders, and change orders later.</li><li>A good RFI quotes both sources, says what it affects and proposes a default.</li></ul>",
        [("case", "The case"), ("matters", "Why it matters"), ("question", "How to ask"), ("change", "What changes"), ("types", "Conflicts to look for")],
        body, [("", "Ladder"), (HUB, "Guides"), (G3, "Drawings vs specs")],
        [("estimate-review/", "The service", "Estimate and takeoff review"), (G1, "Guide", "What to send for a takeoff")],
        intake_title='Want us to check <span class="accent">your set?</span>')
print("en guides ok")
