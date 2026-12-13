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


def steps(items):
    return '      <ol class="hproc">' + "".join(f"<li><h3>{h}</h3><p>{d}</p></li>" for h, d in items) + "</ol>"


def points(items, more=True, p=""):
    cells = "".join(f'<div><span class="k">0{i+1}</span><h3>{h}</h3><p>{d}</p></div>' for i, (h, d) in enumerate(items))
    link_ = f'<p style="margin-top:1.2rem"><a class="link-arrow" href="{link(p, "approach/")}">How we work with AI →</a></p>' if more else ""
    return f'      <div class="cols cols-{len(items)}">{cells}</div>{link_}'


NOTE = "Fee and delivery date confirmed before any work starts."

# ---------------------------------------------------------------- Quantity takeoff & BOQ
P = "quantity-takeoff/"
CR = [("", "Ladder"), (P, "Quantity takeoff & BOQ")]
FAQ = [
    ("Who uses it?", "General contractors bidding a job, owner’s reps issuing a bill of quantities so bids come back comparable, owners who need a number from today’s drawings, and architects asked for quantities with the bid documents."),
    ("Can I get quantities without pricing?", "Yes. An unpriced takeoff or bill of quantities is the standard deliverable for bidding. Pricing from our cost database, supplier quotes or your own rates is an option."),
    ("We already have a takeoff. Can you check it?", "Yes. See <a href=\"../estimate-review/\">estimate and takeoff review</a>: we keep your structure and numbering and list what we found, with the source for each finding."),
    ("What does it cost and how long does it take?", "It depends on the trades in scope, size and repetition, how complete the set is, whether you need pricing, and the bid date. Send a link to the set and we come back with scope, fee and a delivery date before any work starts."),
]
excerpt = '''      <div class="mx-wrap fit"><table class="mx">
        <thead><tr><th scope="col">Code</th><th scope="col">Item</th><th scope="col">Qty</th><th scope="col">Source</th><th scope="col">Note</th></tr></thead>
        <tbody>
          <tr><th scope="row">07 54 23</th><td>TPO roofing, 60 mil, fully adhered</td><td>18,400 SF</td><td>A-501, A-502 · Spec §2.2</td><td>Incl. tapered insulation and flashings</td></tr>
          <tr><th scope="row">08 71 00</th><td>Door hardware sets</td><td>146 EA</td><td>A-601 schedule</td><td>9 set types</td></tr>
          <tr><th scope="row">08 44 13</th><td>Curtain wall, thermally broken</td><td>6,900 SF</td><td>A-301 · Spec 08 44 13</td><td><span class="st sep">RFI #7</span> Head height not dimensioned, assumed 14′-0″</td></tr>
        </tbody></table></div>
      <p class="fig-cap">Three lines from our <a href="../sample/">sample estimate</a>.</p>'''
trades = '''      <details class="more-box"><summary>Which trades are included</summary>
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
      <p class="fig-cap">These are our defaults. The proposal sets the final scope from the drawings we receive.</p></details>'''
main = hero(P, CR, 'Quantity takeoff and bill of quantities <span class="accent">for bidding</span>',
            "An Excel takeoff by CSI division, with the sheet and calculation behind every line, open questions written as RFIs, and optional pricing. " + NOTE,
            ctas(P, "Quantity takeoff / bill of quantities"))
main += sec("deliverable", "", "What you get", "", points([
    ("Takeoff in Excel", "Divisions and sections by CSI MasterFormat, item descriptions, units and quantities. Ready to send to subs or price in-house."),
    ("A source on every line", "Sheet, revision and spec section for each line, with the calculation. Marked-up drawings on request."),
    ("Draft RFIs and assumptions", "Conflicts and missing information between drawings and specs, written as RFIs, and the assumption each open line was measured on."),
    ("Optional pricing", "Unit rates from our cost database, supplier quotes or your rates, with the source noted on each line.")], more=False) + "\n" + excerpt + "\n" + trades, tint=True)
main += sec("process", "", "How it works", "", steps([
    ("Send a link to the set", "Drive, Dropbox or BuildingConnected, with the bid date and whether you need it priced."),
    ("Get a proposal", "Scope by trade, what’s excluded, fee and delivery date. If something’s missing from the set, we say what and how it affects the work."),
    ("Receive the takeoff", "Excel workbook, draft RFIs and assumptions log, plus marked-up drawings or pricing if ordered.")]))
main += sec("different", "", "What makes it different", "", points([
    ("Every sheet read", "Our AI agents read every drawing, spec section and addendum, and keep a list of what was read, used or set aside."),
    ("Every line checkable", "You, your team or your subs can trace any quantity back to its sheet without asking us."),
    ("A cost professional owns it", "A named cost professional reviews every number before delivery.")], p=P), tint=True)
main += faq_html(FAQ, "Questions about takeoffs", lang=EN)
main += intake(lang=EN)
page(P, "Quantity takeoff services and bill of quantities for bidding | Ladder",
     "Quantity takeoff services for bidding: an Excel takeoff by CSI division with the sheet and calculation behind every quantity, draft RFIs and optional pricing. AI reads every sheet; a cost professional reviews every number.",
     main, [service_ld(P, "Quantity takeoff and bill of quantities", "Quantity takeoff by CSI division with sheet references, draft RFIs and optional pricing, reviewed by a cost professional.", "Quantity takeoff"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Estimate & takeoff review
P = "estimate-review/"
CR = [("", "Ladder"), ("quantity-takeoff/", "Quantity takeoff"), (P, "Estimate & takeoff review")]
FAQ = [
    ("How is a review different from a new takeoff?", "A review works on the estimate or takeoff you already have: we keep its structure, numbering and wording and mark what to fix, add or ask. If the existing document is too thin to review, we say so in the proposal and suggest a <a href=\"../quantity-takeoff/\">new takeoff</a> instead."),
    ("Do you check every line or a sample?", "Depth is set in the proposal. Typically we re-measure the lines that carry most of the cost, check completeness against the full set, and check structure, units and descriptions throughout."),
    ("We’re a GC. Is this useful before we bid?", "Yes. When the owner’s quantities are off, it affects your number and your pay applications. The review shows where quantities are high or low against the drawings, and what’s missing, before bid day."),
    ("What does it cost and how long does it take?", "It depends on the size of the estimate, how much of it we re-measure, and how complete the set is. We send scope, fee and delivery date before any work starts."),
]
diff = lambda code, title, was, now, issue, src, pill, pcls: f'''<article class="dcard"><div class="dcard-h"><b><span class="hboq"><span class="code">{code}</span></span> {title}</b><span class="pill {pcls}">{pill}</span></div>
<div class="dgrid"><div><h4>In the original</h4><span class="was">{was}</span></div><div><h4>Finding</h4>{issue}</div><div><h4>Source</h4><span class="hboq"><span class="ref">{src}</span></span></div><div><h4>After review</h4><span class="now">{now}</span></div></div></article>'''
main = hero(P, CR, 'Estimate and takeoff review, <span class="accent">before bid day</span>',
            "We check an existing estimate or takeoff against the drawings and specs, and return it in its original structure with a finding and a source for every change. " + NOTE,
            ctas(P, "Review of an existing estimate or takeoff", "Send it for review"))
main += sec("deliverable", "", "What you get", "Your workbook with changes marked, and a findings sheet: line, finding, source, proposed correction and status. Questions come as RFIs you can send as they are. Three example findings:", f'''      <div class="diff">
{diff("09 29 00", "Gypsum board partitions", "42,600 SF", "47,900 SF", "Level 3 corridor walls were left out of the measurement.", "A-103 · A-104", "Corrected", "ok")}
{diff("—", "Overflow roof drains", "No line", "New line in 22 14 26", "Spec and plumbing roof plan call for overflow drains at every primary drain. The estimate has none.", "P-501 · Spec 22 14 26", "Line added", "ok")}
{diff("08 71 00", "Door hardware · set 4", "No closers", "Pending answer", "Spec includes a closer in set 4; the door schedule leaves it out.", "Spec 08 71 00 · A-601", "RFI", "q")}
      </div>''', tint=True)
main += sec("process", "", "How it works", "", steps([
    ("Send the estimate and the set", "A link to a folder with the existing estimate or takeoff and the drawings and specs it was based on."),
    ("Get a proposal", "Review depth, fee and delivery date. If the estimate is too thin to review, we tell you here."),
    ("Receive the marked workbook", "Your file in its original structure, with the findings sheet and RFIs.")]))
main += sec("different", "", "What we check", "", points([
    ("Quantities", "Lines that carry most of the cost, re-measured from the drawings and compared with what’s in the estimate."),
    ("Completeness", "Work shown in the drawings or specs with no line in the estimate, and lines that appear twice."),
    ("Consistency", "Description, unit and spec reference of each line against what’s drawn and what Division 01 requires."),
    ("Pricing", "If the estimate is priced: rates out of range for the scope, and allowances that should be measured.")], p=P), tint=True)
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
main = hero(P, CR, 'Construction cost estimates, <span class="accent">at every design stage</span>',
            "Costs by division or system, a comparison with your budget, and written assumptions that show what could still change. We estimate from whatever exists, from a program and areas to construction documents. " + NOTE,
            '<a class="btn btn-dark btn-lg" href="#start" data-need="Design-stage cost estimate">Get a quote for an estimate <span class="arr">→</span></a>' + f'<a class="btn btn-outline btn-lg" href="{link(P, "sample/")}">See a sample estimate</a>')
main += sec("stages", "", "What you get at each stage", "Pick a design stage.", f'''      <div class="stg-tabs" role="tablist" aria-label="Design stage">
        {"".join(f'<button type="button" role="tab" id="tab-{i}" aria-controls="stg-{i}" aria-selected="{"true" if i==0 else "false"}">{t}</button>' for i,(t,_) in enumerate(tabs))}
      </div>
{stage(0, tabs[0][1], ["Program: areas, units, floors and uses", "Building type and agreed quality level", "Cost data from comparable projects"], ["Cost model by system (UniFormat)", "Assumptions for every system", "Range driven by open decisions"], ["Structural system", "Envelope and final finish level", "Site and soil conditions"])}
{stage(1, tabs[1][1], ["Schematic architectural drawings", "Preliminary structural system", "Main consultant requirements"], ["Measured quantities for structure and envelope", "Comparison with the owner’s budget", "Costed alternatives for major systems"], ["Details and specifications", "Full MEP design", "Sitework and utilities"])}
{stage(2, tabs[2][1], ["DD or construction documents and specs", "Consultant drawings", "Door, window and finish schedules"], ["Detailed estimate by CSI division", "A basis to level contractor bids", "RFIs before the bid goes out"], ["Market pricing at bid time", "Answers to open RFIs"])}
{stage(3, tabs[3][1], ["The previous estimate", "The revised drawings"], ["What changed in design and quantities", "Cost impact by division", "Where design is over budget, with options to get back"], ["Changes not yet drawn"])}''', tint=True)
main += sec("process", "", "How it works", "", steps([
    ("Tell us what exists", "Program, schematic or construction drawings, and the budget."),
    ("Get a proposal", "The stage and format of the estimate, an AACE class if you need one, fee and delivery date."),
    ("Receive the estimate", "Costs by division or system, variance to budget and the basis of estimate, reviewed by a cost professional.")]))
main += sec("different", "", "In every estimate", "", points([
    ("Costs by division", "UniFormat systems early, CSI MasterFormat divisions once there are construction documents."),
    ("Measured and parametric", "Measured quantities where drawn and marked parameters where not, so you can tell measured lines from assumed ones."),
    ("Price source", "Cost database, regional data, quotes or your historicals, noted on every line."),
    ("Budget and options", "Variance to budget, and costed alternatives where design is over it.")], p=P), tint=True)
main += faq_html(FAQ, "Questions about estimates", lang=EN)
main += intake('Tell us about <span class="accent">the project.</span>', "What exists (program, schematic or construction drawings) and the budget. We’ll come back with an estimate proposal, fee and delivery date.", lang=EN)
page(P, "Construction cost estimating services from concept to bid | Ladder",
     "Construction cost estimates at every design stage: costs by division or system, measured quantities where drawn, variance to budget and a basis of estimate. AI reads the set; a cost professional prices and reviews.",
     main, [service_ld(P, "Construction cost estimates", "Cost estimates at every design stage with costs by division, variance to budget and a basis of estimate.", "Construction cost estimating"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Bid management
P = "bid-management/"
CR = [("", "Ladder"), (P, "Bid management")]
FAQ = [
    ("What is bid leveling?", "Contractor bids rarely cover exactly the same scope. Leveling fills excluded or unpriced scope from the estimate so you compare the same scope. The low bid as submitted is not always low once that’s done. See a <a href=\"../guides/bid-leveling/\">worked example with four bids</a>."),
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
main = hero(P, CR, 'Bid management <span class="accent">and bid leveling</span>',
            "We assemble the bid package, run bidder questions with the design team, and level the bids line by line against the estimate, so you see where bids that look alike cover different scope. " + NOTE,
            '<a class="btn btn-dark btn-lg" href="#start" data-need="Bid management and leveling">Get a quote for bid management <span class="arr">→</span></a><a class="btn btn-outline btn-lg" href="#leveling">See how leveling works</a>')
main += sec("deliverable", "", "What you get", "", points([
    ("Bid package", "Bill of quantities, specs and drawings in one organized issue, with bidder instructions and a single bid form."),
    ("Bidder questions answered", "Questions from all bidders collected, answered with the design team, and issued to everyone."),
    ("Comparison report", "Bids checked for completeness, exclusions and qualifications, leveled against the estimate, with outliers flagged and our recommendation.")], more=False), tint=True)
main += sec("process", "", "How it works", "", steps([
    ("Tell us about the bid", "Where the drawings are, which bidders you want, and the bid date."),
    ("Get a proposal", "What we’ll manage, fee and schedule."),
    ("We run the bid", "Package out, questions answered, bids leveled, and the report in your hands before you award.")]))
main += sec("leveling", "", "Why we level against the estimate", "The low bid as submitted isn’t always the low bid for the same scope.", lev + f'''
      <p style="margin-top:1.2rem"><a class="link-arrow" href="{link(P, "approach/")}">How we work with AI →</a></p>''', tint=True)
main += faq_html(FAQ, "Questions about bid management", lang=EN)
main += intake('Tell us about <span class="accent">the bid.</span>', "Where the drawings are, how many bidders and the bid date. We’ll come back with a proposal, fee and schedule.", lang=EN)
page(P, "Bid management and bid leveling services | Ladder",
     "Bid management for construction projects: bid package, bidder questions, and contractor bids leveled line by line against the estimate, with excluded scope filled and a comparison report with a recommendation.",
     main, [service_ld(P, "Bid management and bid leveling", "Bid package, bidder questions, and bid leveling against the estimate with a comparison report.", "Bid management"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)
print("en services ok")
