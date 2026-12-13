# -*- coding: utf-8 -*-
"""English pages for the US/Canada market, each paired with its Hebrew counterpart (see PAIRS in site_gen)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import *

SCRIPTS = ("intake.js?v=2", "he-interact.js?v=2")
EN = "en"


def ctas(p, need, label="Send the set for a quote"):
    return (f'<a class="btn btn-dark btn-lg" href="#start" data-need="{need}">{label} <span class="arr">→</span></a>'
            f'<a class="btn btn-outline btn-lg" href="{link(p, "sample/")}">See a sample estimate</a>')


import re as _re

_SAMPLE = (REPO / "sample/index.html").read_text()


def sample_ev(*ids):
    """Evidence cards (drawing + measurement) lifted from the generated sample page."""
    out = [_re.search(rf'<article class="ev" id="ev-{i}">.*?</article>', _SAMPLE, _re.S).group(0) for i in ids]
    return '      <div class="evs">' + "\n".join(out) + "</div>"


def sample_sheet():
    """The priced estimate sheet from the sample page, without its click-through pane."""
    a = _SAMPLE.index('<div class="sheet">')
    b = _SAMPLE.index('<aside class="pane"', a)
    return '      <div class="smp smp-static">' + _SAMPLE[a:b].rstrip() + "</div>"


LOGOS = [("yorke-construction-corporation", "Yorke Construction Corporation"), ("glynn-group", "Glynn Group"), ("lema-construction", "LEMA Construction"),
         ("romsdahl-companies", "Romsdahl Companies"), ("ador-builders", "ADOR Builders"), ("ice-group-of-companies", "ICE Group of Companies"),
         ("matotah", "Matotah"), ("central-valley-hardware", "Central Valley Hardware"), ("artisan-design", "Artisan Design"), ("elysium", "Elysium")]


def logos(p):
    imgs = "".join(f'<img src="{link(p, "assets/logos/" + f + ".png")}" alt="{a}" loading="lazy" />' for f, a in LOGOS)
    return f'''  <section class="svc-logos" aria-label="Clients">
    <div class="wrap"><p class="sec-label">Estimating for</p><div class="logo-row">{imgs}</div></div>
  </section>'''


def who(items):
    cards = "".join(f'<article><span class="who">{w}</span><h3>{h}</h3><p>{d}</p></article>' for w, h, d in items)
    return f'      <div class="uc uc-{len(items)}">{cards}</div>'


def options(items):
    cells = "".join(f'<div class="opt{" opt-main" if main else ""}"><span class="k">{k}</span><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for k, h, li, main in items)
    return f'      <div class="opts opts-{len(items)}">{cells}</div>'


def how(stp, send):
    ol = "".join(f"<li><h3>{h}</h3><p>{d}</p></li>" for h, d in stp)
    return f'''      <div class="how">
        <ol class="hproc">{ol}</ol>
        <aside class="send"><h3>What to send</h3><ul>{"".join(f"<li>{x}</li>" for x in send)}</ul></aside>
      </div>'''


def case(p, k, h, d, to, cta):
    return f'''      <a class="case" href="{link(p, to)}"><span class="k">{k}</span><h3>{h}</h3><p>{d}</p><span class="go">{cta} →</span></a>'''


CHECKED = '<p class="checked">Every deliverable is reviewed by a cost professional before it leaves Ladder. <a class="link-arrow" href="{}">How we work with AI →</a></p>'

# ---------------------------------------------------------------- Quantity takeoff & BOQ
P = "quantity-takeoff/"
CR = [("", "Ladder"), (P, "Quantity takeoff & BOQ")]
FAQ = [
    ("Can I get quantities without pricing?", "Yes. An unpriced takeoff or bill of quantities is the standard deliverable for bidding. Pricing from our cost database, supplier quotes or your own rates is an option."),
    ("How do you handle conflicts between drawings and specs?", "We write each one as a draft RFI and measure the open line on a stated assumption, so you can see what’s carried and why."),
    ("We already have a takeoff. Can you check it?", "Yes. See <a href=\"../estimate-review/\">estimate and takeoff review</a>: we keep your structure and numbering and list what we found, with the source for each finding."),
    ("What does it cost and how long does it take?", "It depends on the trades in scope, size and repetition, how complete the set is, whether you need pricing, and the bid date. Send a link to the set and we come back with scope, fee and a delivery date before any work starts."),
]
main = hero(P, CR, 'Quantity takeoffs for bid week, <span class="accent">traced to every sheet</span>',
            "Your estimators are tied up on three other bids. Send us the set: you get an Excel bill of quantities by CSI division, marked drawings with every line on its own layer, a short report on what to answer before pricing, and pricing if you want it.",
            ctas(P, "Quantity takeoff / bill of quantities"))
main += logos(P)
main += sec("deliverable", "What it looks like", "Each quantity lists its sheet and calculation", "Two lines from our sample. Every line in the workbook is marked firm, provisional or allowance, and links to the sheet where it was measured.",
            sample_ev("r1", "r3") + f'\n      <p class="fig-cap">From the <a href="{link(P, "sample/")}">sample estimate</a>, an illustrative project. A full deliverable for a restaurant remodel: <a href="{link(P, "sample/taco-bell-029543-report.pdf")}" download>report</a>, <a href="{link(P, "sample/taco-bell-029543-bill-of-quantities.xlsx")}" download>Excel</a>, <a href="{link(P, "sample/taco-bell-029543-quantity-takeoff.pdf")}" download>marked takeoff</a>.</p>', tint=True)
main += sec("who", "Who it’s for", "Who sends us a set", "", who([
    ("General contractors", "Bidding a job", "Quantities by division with draft RFIs before the RFI cutoff, priced or ready for your sub numbers."),
    ("Owner’s reps and PMs", "Issuing a bid", "An unpriced BOQ so bids come back comparable, and an independent estimate to level them against."),
    ("Owners and developers", "Deciding on a project", "A priced takeoff with totals by division and the assumptions behind them."),
    ("Architects", "Completing the bid set", "A takeoff that matches drawings and specs, plus the conflicts found between them.")]))
main += sec("options", "Options", "Pick what the bid needs", "", options([
    ("Quantities", "Unpriced bill of quantities", ["Excel by CSI MasterFormat division, each line firm, provisional or allowance", "Marked takeoff PDF, one layer per line", "Report: questions to answer first and what moves the quantities", "Owner and architect questions, assumptions and exclusions"], False),
    ("Most requested", "Priced bill of quantities", ["Everything in the unpriced bill", "Unit rates from our cost database, supplier quotes or your rates", "Price source noted on each line"], True),
    ("Add-ons", "Scope gaps and more", ["Scope gaps and contradictions report, each item boxed on the drawings", "Detailed rebar by bar size and element, quoted separately"], False)]) + f'''
      <details class="more-box"><summary>Which trades are included</summary>
      <div class="mx-wrap fit"><table class="mx">
        <thead><tr><th scope="col">Trade</th><th scope="col">Status</th><th scope="col">Notes</th></tr></thead>
        <tbody>
          <tr><th scope="row">Demolition and existing conditions</th><td><span class="st in">Included</span></td><td>From demolition plans. <small>No site survey.</small></td></tr>
          <tr><th scope="row">Concrete and structure</th><td><span class="st in">Included</span></td><td>Foundations, slabs, walls, framing, stairs.</td></tr>
          <tr><th scope="row">Reinforcing steel</th><td><span class="st sep">Quoted separately</span></td><td>Default: by ratio per cubic yard. <small>Detailed by bar size and element from rebar drawings is quoted separately.</small></td></tr>
          <tr><th scope="row">Masonry, metals, wood</th><td><span class="st in">Included</span></td><td>Divisions 04 to 06.</td></tr>
          <tr><th scope="row">Envelope: roofing, waterproofing, insulation</th><td><span class="st in">Included</span></td><td>Division 07.</td></tr>
          <tr><th scope="row">Openings and hardware</th><td><span class="st in">Included</span></td><td>From door, window and hardware schedules.</td></tr>
          <tr><th scope="row">Finishes and specialties</th><td><span class="st in">Included</span></td><td>From finish schedules and plans.</td></tr>
          <tr><th scope="row">Mechanical, plumbing, electrical, fire protection</th><td><span class="st in">Included</span></td><td>When drawn. <small>Without MEP drawings: allowances, marked as such.</small></td></tr>
          <tr><th scope="row">Sitework within the property line</th><td><span class="st in">Included</span></td><td>Paving, landscaping, site utilities to the building.</td></tr>
          <tr><th scope="row">Heavy civil and off-site utilities</th><td><span class="st out">Not currently</span></td><td>Roads, off-site utilities and infrastructure projects.</td></tr>
        </tbody></table></div>
      <p class="fig-cap">These are our defaults. The proposal sets the final scope from the drawings we receive.</p></details>''', tint=True)
main += sec("process", "How it works", "From the set to the takeoff in three steps", "", how([
    ("Send a link to the set", "With the bid date and whether you need it priced."),
    ("Get a proposal", "Scope by trade, what’s excluded, fee and delivery date. If something’s missing from the set, we say what and how it affects the work."),
    ("Receive the takeoff", "The report, the Excel workbook and the marked takeoff PDF. Every measured line is checked against a second, blind takeoff before it ships.")],
    ["A link to the drawings, specs and addenda: Drive, Dropbox or BuildingConnected", "The bid date", "Priced or unpriced, and which trades"]) + "\n      " + CHECKED.format(link(P, "approach/")))
main += sec("example", "Worked example", "Three conflicts in one set", "", case(P, "Worked example", "Three drawing and spec conflicts, $121,000 of scope", "How three bidders read the same conflicts three ways, and what to carry after the RFI deadline.", "guides/drawing-spec-conflicts/", "Read the example"), tint=True)
main += faq_html(FAQ, "Questions about takeoffs", lang=EN)
main += intake(lang=EN)
page(P, "Quantity takeoff services and bill of quantities for bidding | Ladder",
     "Quantity takeoff services for bidding: an Excel takeoff by CSI division with the sheet and calculation behind every quantity, draft RFIs and optional pricing. AI reads the set and a cost professional reviews the numbers.",
     main, [service_ld(P, "Quantity takeoff and bill of quantities", "Quantity takeoff by CSI division with sheet references, draft RFIs and optional pricing, reviewed by a cost professional.", "Quantity takeoff"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Estimate & takeoff review
P = "estimate-review/"
CR = [("", "Ladder"), ("quantity-takeoff/", "Quantity takeoff"), (P, "Estimate & takeoff review")]
FAQ = [
    ("How is a review different from a new takeoff?", "A review works on the estimate or takeoff you already have: we keep its structure, numbering and wording and mark what to fix, add or ask. If the existing document is too thin to review, we say so in the proposal and suggest a <a href=\"../quantity-takeoff/\">new takeoff</a> instead."),
    ("Do you check every line or a sample?", "Depth is set in the proposal. Typically we re-measure the lines that carry most of the cost, check completeness against the full set, and check structure, units and descriptions throughout."),
    ("What do we get back?", "Your workbook with changes marked, and a findings sheet: line, finding, source, proposed correction and status. Questions are written as RFIs you can send as they are."),
    ("What does it cost and how long does it take?", "It depends on the size of the estimate, how much of it we re-measure, and how complete the set is. We send scope, fee and delivery date before any work starts."),
]
diff = lambda code, title, was, now, issue, src, pill, pcls: f'''<article class="dcard"><div class="dcard-h"><b><span class="hboq"><span class="code">{code}</span></span> {title}</b><span class="pill {pcls}">{pill}</span></div>
<div class="dgrid"><div><h4>In the original</h4><span class="was">{was}</span></div><div><h4>Finding</h4>{issue}</div><div><h4>Source</h4><span class="hboq"><span class="ref">{src}</span></span></div><div><h4>After review</h4><span class="now">{now}</span></div></div></article>'''
main = hero(P, CR, 'Estimate and takeoff review: <span class="accent">find what’s wrong before bid day</span>',
            "A consultant’s bill of quantities, a sub’s takeoff, or last month’s numbers on a revised set. We check it against the drawings and specs and give it back in its original structure, with a finding and a source for every change.",
            ctas(P, "Review of an existing estimate or takeoff", "Send it for review"))
main += logos(P)
main += sec("deliverable", "What it looks like", "A finding, its source and the fix", "You get your workbook with changes marked and a findings sheet. Three example findings:", f'''      <div class="diff">
{diff("09 29 00", "Gypsum board partitions", "42,600 SF", "47,900 SF", "Level 3 corridor walls were left out of the measurement.", "A-103 · A-104", "Corrected", "ok")}
{diff("—", "Overflow roof drains", "No line", "New line in 22 14 26", "Spec and plumbing roof plan call for overflow drains at every primary drain. The estimate has none.", "P-501 · Spec 22 14 26", "Line added", "ok")}
{diff("08 71 00", "Door hardware · set 4", "No closers", "Pending answer", "Spec includes a closer in set 4; the door schedule leaves it out.", "Spec 08 71 00 · A-601", "RFI", "q")}
      </div>''', tint=True)
main += sec("who", "Who it’s for", "Who sends us an estimate to check", "", who([
    ("Owners and owner’s reps", "Before the bid goes out", "Wrong quantities in the bid documents come back as change orders. Catch them before bidders price them."),
    ("General contractors", "Before you bid", "When the owner’s quantities are off, it affects your number and your pay applications. See where they’re high, low or missing."),
    ("Anyone on a revised set", "After a design change", "An estimate built on last month’s drawings, checked against the current revision.")]))
main += sec("options", "What we check", "Four checks on every review", "", options([
    ("01", "Quantities", ["Lines that carry most of the cost, re-measured from the drawings"], False),
    ("02", "Completeness", ["Work in the drawings or specs with no line in the estimate", "Lines that appear twice"], False),
    ("03", "Consistency", ["Description, unit and spec reference against what’s drawn and what Division 01 requires"], False),
    ("04", "Pricing", ["If priced: rates out of range for the scope", "Allowances that should be measured"], False)]), tint=True)
main += sec("process", "How it works", "From your file to the findings in three steps", "", how([
    ("Send the estimate and the set", "The existing estimate or takeoff, and the drawings and specs it was based on."),
    ("Get a proposal", "Review depth, fee and delivery date. If the estimate is too thin to review, we tell you here."),
    ("Receive the marked workbook", "Your file in its original structure, with the findings sheet and RFIs you can send as they are.")],
    ["The estimate or takeoff, in Excel if you have it", "A link to the drawings, specs and addenda it was based on", "The current revision, if the design has changed", "When you need it back"]) + "\n      " + CHECKED.format(link(P, "approach/")))
main += sec("example", "Worked example", "One conflict, start to finish", "", case(P, "Worked example", "When the drawings and specs disagree", "Three conflicts, $121,000 of scope: how each was found, the RFI that went out, and what changed in the numbers.", "guides/drawing-spec-conflicts/", "Read the example"), tint=True)
main += faq_html(FAQ, "Questions about reviews", lang=EN)
main += intake('Send the estimate <span class="accent">and the set.</span>', "Add a link to a folder with the existing estimate or takeoff and the drawings. We’ll come back with review scope, fee and delivery date.", lang=EN)
page(P, "Construction estimate and takeoff review | Ladder",
     "Independent review of a construction estimate or quantity takeoff against the drawings and specs: quantities, missing or duplicated scope, units, descriptions and pricing. Your structure kept, a source for every finding.",
     main, [service_ld(P, "Estimate and takeoff review", "Independent review of an existing estimate or takeoff against drawings and specs, with a findings sheet.", "Estimate review"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Cost estimates
P = "cost-estimates/"
CR = [("", "Ladder"), (P, "Cost estimates")]
FAQ = [
    ("How accurate is an early-stage estimate?", "It depends on how much of the project is defined. Every estimate lists what was measured from drawings, what was carried as a parameter and which decisions are still open, and those open decisions are what could move the number."),
    ("What pricing do you use?", "Sources agreed for the project: our cost database, regional cost data, supplier and sub quotes, or your historicals. The source is noted on each line."),
    ("Can you follow AACE estimate classes?", "Yes, when you ask for it. We state the class, the design maturity it reflects and the basis of estimate."),
    ("Can you update the estimate as design develops?", "Yes. An update builds on the last one: what changed in the design, what it does to cost, and where the design is over budget."),
]
stage = lambda i, title, base, get, open_: f'''        <div class="stg" id="stg-{i}" role="tabpanel" aria-labelledby="tab-{i}">
          <h3 class="stg-title">{title}</h3>
          <div><h3>What it’s based on</h3><ul>{"".join(f"<li>{x}</li>" for x in base)}</ul></div>
          <div><h3>What you get</h3><ul>{"".join(f"<li>{x}</li>" for x in get)}</ul></div>
          <div><h3>Still open</h3><ul>{"".join(f"<li>{x}</li>" for x in open_)}</ul></div>
        </div>'''
tabs = [("Concept", "A budget from day one"), ("Schematic design", "First check against the budget"), ("DD and CDs", "Detailed estimate before bid"), ("Revision", "Update after a design change")]
main = hero(P, CR, 'Cost estimates you can explain, <span class="accent">at every design stage</span>',
            "Costs by division or system, a comparison with your budget, and written assumptions that show what could still change. We estimate from whatever exists, from a program and areas to construction documents.",
            '<a class="btn btn-dark btn-lg" href="#start" data-need="Design-stage cost estimate">Get a quote for an estimate <span class="arr">→</span></a>' + f'<a class="btn btn-outline btn-lg" href="{link(P, "sample/")}">See a sample estimate</a>')
main += logos(P)
main += sec("deliverable", "What it looks like", "Every number shows its quantity, rate and source", "An excerpt from our sample estimate at 90% CDs. Open items, addendum changes and allowances are flagged on the line.",
            sample_sheet() + f'\n      <p class="fig-cap">From the <a href="{link(P, "sample/")}">sample estimate</a>, an illustrative project.</p>', tint=True)
main += sec("who", "Who it’s for", "Who orders an estimate, and when", "", who([
    ("Owners and developers", "Deciding whether to build", "What will this cost, based on what’s drawn today, and which decisions could move it?"),
    ("Owner’s reps and PMs", "Holding the budget", "A check against budget at each design stage, with costed options where design is over."),
    ("Architects", "Designing to a budget", "Where the design stands against the owner’s number before the next submission.")]))
main += sec("stages", "Options", "What you get at each stage", "Pick a design stage.", f'''      <div class="stg-tabs" role="tablist" aria-label="Design stage">
        {"".join(f'<button type="button" role="tab" id="tab-{i}" aria-controls="stg-{i}" aria-selected="{"true" if i==0 else "false"}">{t}</button>' for i,(t,_) in enumerate(tabs))}
      </div>
{stage(0, tabs[0][1], ["Program: areas, units, floors and uses", "Building type and agreed quality level", "Cost data from comparable projects"], ["Cost model by system (UniFormat)", "Assumptions for every system", "Range driven by open decisions"], ["Structural system", "Envelope and final finish level", "Site and soil conditions"])}
{stage(1, tabs[1][1], ["Schematic architectural drawings", "Preliminary structural system", "Main consultant requirements"], ["Measured quantities for structure and envelope", "Comparison with the owner’s budget", "Costed alternatives for major systems"], ["Details and specifications", "Full MEP design", "Sitework and utilities"])}
{stage(2, tabs[2][1], ["DD or construction documents and specs", "Consultant drawings", "Door, window and finish schedules"], ["Detailed estimate by CSI division", "A basis to level contractor bids", "RFIs before the bid goes out"], ["Market pricing at bid time", "Answers to open RFIs"])}
{stage(3, tabs[3][1], ["The previous estimate", "The revised drawings"], ["What changed in design and quantities", "Cost impact by division", "Where design is over budget, with options to get back"], ["Changes not yet drawn"])}''', tint=True)
main += sec("process", "How it works", "From what you have to an estimate in three steps", "", how([
    ("Tell us what exists", "Program, schematic or construction drawings, and the budget."),
    ("Get a proposal", "The stage and format of the estimate, an AACE class if you need one, fee and delivery date."),
    ("Receive the estimate", "Costs by division or system, variance to budget and the basis of estimate.")],
    ["Whatever exists: program and areas, schematic drawings, or CDs and specs", "The budget you’re working to", "Your historicals or preferred cost data, if any", "UniFormat or CSI MasterFormat, and an AACE class if required"]) + "\n      " + CHECKED.format(link(P, "approach/")))
main += sec("example", "Worked example", "What drives the fee and the timeline", "", case(P, "Guide", "What an estimate costs, and how long it takes", "One 40,000 SF project hour by hour, and what moves the hours.", "guides/estimate-cost-and-timing/", "Read the guide"), tint=True)
main += faq_html(FAQ, "Questions about estimates", lang=EN)
main += intake('Tell us about <span class="accent">the project.</span>', "What exists (program, schematic or construction drawings) and the budget. We’ll come back with an estimate proposal, fee and delivery date.", lang=EN)
page(P, "Construction cost estimating services from concept to bid | Ladder",
     "Construction cost estimates at every design stage: costs by division or system, measured quantities where drawn, variance to budget and a basis of estimate. AI reads the set; a cost professional prices and reviews.",
     main, [service_ld(P, "Construction cost estimates", "Cost estimates at every design stage with costs by division, variance to budget and a basis of estimate.", "Construction cost estimating"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Bid management
P = "bid-management/"
CR = [("", "Ladder"), (P, "Bid management")]
FAQ = [
    ("What is bid leveling?", "Contractor bids rarely cover exactly the same scope. Leveling fills excluded or unpriced scope from the estimate so you compare the same scope. The low bid as submitted is not always low once that’s done."),
    ("Who picks the winner?", "You do. The report shows the comparison, the gaps, the qualifications and our recommendation; the decision stays with the owner."),
    ("Can we order leveling only?", "Yes. If you already have bids, we check and level them against the bill of quantities and an estimate, and return a comparison report."),
    ("What does it cost and how long does it take?", "It depends on the size of the package, the number of bidders and the bid schedule. We send a proposal with fee and schedule before any work starts."),
]
B = lambda a, b: f'<span data-a="{a}" data-b="{b}">{a}</span>'
lev = f'''      <div class="lev fit" id="lev">
        <div class="lev-top"><p>Three bids for the same job, in $ thousands. Switch between the bids as submitted and leveled for exclusions. Illustrative example.</p>
          <div class="seg" data-seg="lev" data-cls="levelled" role="group" aria-label="View"><button type="button" data-val="0" aria-pressed="true">As submitted</button><button type="button" data-val="1" aria-pressed="false">Leveled</button></div></div>
        <div class="sheet-scroll"><table>
          <thead><tr><th>Scope</th><th class="n">Estimate</th><th class="n">Bidder A</th><th class="n">Bidder B</th><th class="n">Bidder C</th></tr></thead>
          <tbody>
            <tr><td>Concrete and structure</td><td class="n">6,700</td><td class="n">6,850</td><td class="n">6,600</td><td class="n">6,920</td></tr>
            <tr><td>Roofing and waterproofing</td><td class="n">620</td><td class="n">640</td><td class="n"><span class="gap">{B("410","620")}</span><span class="adj">Excludes below-grade waterproofing · filled from estimate</span></td><td class="n">600</td></tr>
            <tr><td>Openings</td><td class="n">1,900</td><td class="n">1,920</td><td class="n">1,880</td><td class="n">1,850</td></tr>
            <tr><td>MEP</td><td class="n">3,500</td><td class="n">3,480</td><td class="n"><span class="gap">{B("3,350","3,870")}</span><span class="adj">Qualified: HVAC excluded · filled from estimate</span></td><td class="n">3,520</td></tr>
            <tr><td>Sitework</td><td class="n">900</td><td class="n">910</td><td class="n"><span class="gap">{B("Not priced","900")}</span><span class="adj">Filled from estimate</span></td><td class="n">880</td></tr>
          </tbody>
          <tfoot><tr><td>Total</td><td class="n">13,620</td>
            <td class="n"><span class="rank" data-rank-a="3" data-rank-b="2">3</span>13,800</td>
            <td class="n"><span class="rank first" data-rank-a="1" data-rank-b="3">1</span>{B("12,240","13,870")}</td>
            <td class="n"><span class="rank" data-rank-a="2" data-rank-b="1">2</span>13,770</td></tr></tfoot>
        </table></div>
        <p class="lev-note">Once excluded scope is filled in from the estimate, the low bid as submitted becomes the highest.</p>
      </div>'''
main = hero(P, CR, 'Bid leveling that shows <span class="accent">who’s really low</span>',
            "Bids with similar totals often cover different scope. We assemble the bid package, run bidder questions with the design team, and level every bid line by line against the estimate, so you compare the same scope before you award.",
            '<a class="btn btn-dark btn-lg" href="#start" data-need="Bid management and leveling">Get a quote for bid management <span class="arr">→</span></a><a class="btn btn-outline btn-lg" href="#leveling">See a leveled comparison</a>')
main += logos(P)
main += sec("leveling", "What it looks like", "The same bids, before and after leveling", "", lev, tint=True)
main += sec("who", "Who it’s for", "Who uses bid management", "", who([
    ("Owners and developers", "Awarding a contract", "A comparison you can defend, with our recommendation. The decision stays with you."),
    ("Owner’s reps and PMs", "Running the bid", "One organized package out, every bidder question answered for everyone, and a report at the end."),
    ("Anyone holding bids", "Already have the numbers", "Leveling only: we check and level the bids you have against a bill of quantities and an estimate.")]))
main += sec("options", "Options", "Full bid management, or leveling only", "", options([
    ("Most requested", "Bid management", ["Bid package: bill of quantities, specs, drawings, bidder instructions and a single bid form", "Bidder questions collected, answered with the design team and issued to everyone", "Leveling and a comparison report with a recommendation"], True),
    ("When you have bids", "Leveling only", ["Bids checked for completeness, exclusions and qualifications", "Leveled against the bill of quantities and an estimate", "Comparison report with outliers flagged"], False)]), tint=True)
main += sec("process", "How it works", "From the drawings to a recommendation in three steps", "", how([
    ("Tell us about the bid", "Where the drawings are, which bidders you want, and the bid date."),
    ("Get a proposal", "What we’ll manage, fee and schedule."),
    ("We run the bid", "Package out, questions answered, bids leveled, and the report in your hands before you award.")],
    ["A link to the drawings and specs", "Your bidder list and the bid date", "An existing estimate or bill of quantities, if you have one", "For leveling only: the bids as received"]) + "\n      " + CHECKED.format(link(P, "approach/")))
main += sec("example", "Worked example", "Four bids, $189,000 apart", "", case(P, "Worked example", "Why bids on the same drawings come in 30% apart", "Four drywall bids on one package, and how leveling changed who was low.", "guides/bid-leveling/", "Read the example"), tint=True)
main += faq_html(FAQ, "Questions about bid management", lang=EN)
main += intake('Tell us about <span class="accent">the bid.</span>', "Where the drawings are, how many bidders and the bid date. We’ll come back with a proposal, fee and schedule.", lang=EN)
page(P, "Bid management and bid leveling services | Ladder",
     "Bid management for construction projects: bid package, bidder questions, and contractor bids leveled line by line against the estimate, with excluded scope filled and a comparison report with a recommendation.",
     main, [service_ld(P, "Bid management and bid leveling", "Bid package, bidder questions, and bid leveling against the estimate with a comparison report.", "Bid management"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)
print("en services ok")
