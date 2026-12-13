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


def related(p, items):
    cards = "".join(f'<a class="gcard" href="{link(p, t)}"><span class="k">{k}</span><h3>{h}</h3><p>{d}</p><span class="go">Read →</span></a>' for t, k, h, d in items)
    return f'<div class="gcards">{cards}</div>'


def uc(who, h, q, out, need, role):
    return (f'<article><span class="who">{who}</span><h3>{h}</h3><dl><dt>The question</dt><dd>{q}</dd><dt>What you get</dt><dd>{out}</dd></dl>'
            f'<a class="btn btn-outline btn-sm" href="#start" data-need="{need}" data-role="{role}">Get a quote</a></article>')


# ---------------------------------------------------------------- Quantity takeoff & BOQ
P = "quantity-takeoff/"
CR = [("", "Ladder"), (P, "Quantity takeoff & BOQ")]
FAQ = [
    ("Can I get quantities without pricing?", "Yes. An unpriced takeoff or bill of quantities is the standard deliverable for bidding. Pricing from our cost database, supplier quotes or your own rates is an option."),
    ("What format is the takeoff in?", "An Excel workbook organized by CSI MasterFormat division, with item, unit, quantity and a source column pointing to the sheet, revision and spec section behind every line. Open questions come as draft RFIs, and assumptions in their own log."),
    ("We already have a takeoff. Can you check it?", "Yes. See <a href=\"../estimate-review/\">estimate and takeoff review</a>: we keep your structure and numbering and list what we found, with the source for each finding."),
    ("What does it cost and how long does it take?", "It depends on the trades in scope, size and repetition, how complete the set is, and whether you need pricing. Send a link to the set and we come back with scope, fee and a delivery date before any work starts."),
]
main = hero(P, CR, 'Quantity takeoff and bill of quantities <span class="accent">for bidding</span>',
            "Send the drawings and specs. Our AI agents read every sheet and measure; a cost professional checks every number and owns the result. You get an Excel takeoff by CSI division with the sheet and calculation behind every line, open questions written as RFIs, and optional pricing.",
            ctas(P, "Quantity takeoff / bill of quantities"), ["CSI MasterFormat", "Sheet reference on every line", "Draft RFIs", "Reviewed before delivery"])
main += sec("deliverable", "What you get", 'A takeoff you can check <span class="accent">line by line.</span>', "Every quantity points to the sheet or spec section it was measured from, so anyone reviewing it, you or your subs, can go back to the source.", '''      <div class="cols">
        <div><span class="k">01 · The workbook</span><h3>Takeoff in Excel</h3><p>Divisions and sections by CSI MasterFormat, item descriptions, units and quantities. Ready to send to subs or price in-house.</p></div>
        <div><span class="k">02 · Sources</span><h3>A reference on every line</h3><p>Sheet, revision and spec section for each line, with the calculation. Marked-up drawings on request.</p></div>
        <div><span class="k">03 · Gaps</span><h3>Draft RFIs and assumptions</h3><p>Conflicts and missing information between drawings and specs, written as RFIs, and the assumption each open line was measured on.</p></div>
        <div><span class="k">04 · Optional</span><h3>Pricing</h3><p>Unit rates from our cost database, supplier quotes or your rates, with the source noted on each line.</p></div>
      </div>''', tint=True)
main += sec("scope", "What’s included", 'Which trades <span class="accent">go in.</span>', "Actual scope is set in the proposal, based on the drawings we receive. This is how we work by default.", '''      <div class="mx-wrap"><table class="mx">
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
      <div class="mx-legend"><span class="st in">Included</span><span class="st sep">Quoted separately</span><span class="st out">Not currently</span></div>''')
main += sec("who", "Who it’s for", 'One takeoff, <span class="accent">four uses.</span>', "", '<div class="uc">' +
            uc("General contractors", "Bidding a job", "Bid day is close and your estimators are tied up on three other bids.", "Quantities by division with draft RFIs before the RFI cutoff, priced or ready for your sub numbers.", "Quantity takeoff / bill of quantities", "General contractor") +
            uc("Owner’s reps and project managers", "Issuing a bid", "You need a bill of quantities so bids come back comparable.", "An unpriced BOQ for bidders and an independent estimate to level bids against.", "Quantity takeoff / bill of quantities", "Owner’s rep or project manager") +
            uc("Owners and developers", "Need a number before deciding", "What will this cost, based on the drawings you have today?", "A priced takeoff with totals by division and the assumptions behind them.", "Bid estimate (priced)", "Owner or developer") +
            uc("Architects", "Completing the bid set", "The owner asked for quantities with the bid documents.", "A takeoff that matches drawings and specs, plus the conflicts found between them.", "Quantity takeoff / bill of quantities", "Architect or engineer") + '</div>', tint=True)
main += why_block(P)
main += sec("fees", "Fee and delivery", 'A proposal for your project, <span class="accent">before we start.</span>', "We don’t use a price list. We look at your set and come back with a fee and a date that fit it.", '''      <ol class="hproc">
        <li><h3>Send a link to the set</h3><p>Drive, Dropbox or BuildingConnected, with the bid date and what you need: priced or unpriced.</p></li>
        <li><h3>Get a proposal</h3><p>Scope by trade, what’s excluded, fee and delivery date. If something’s missing, we say what and how it affects the work.</p></li>
        <li><h3>Approve and receive the takeoff</h3><p>Excel workbook, draft RFIs and assumptions log, and marked-up drawings or pricing if ordered.</p></li>
      </ol>
      <ul class="drivers"><li>Number of trades</li><li>Size, floors and repetition</li><li>How complete the set is</li><li>New takeoff or review</li><li>Priced or unpriced</li><li>Bid date</li></ul>''')
main += sec("more", "", 'Keep <span class="accent">reading</span>', "", related(P, [
    ("sample/", "Sample", "Sample estimate", "Lines with the drawing, calculation and review result behind each quantity."),
    ("guides/drawing-spec-conflicts/", "Worked example", "When drawings and specs disagree", "Three conflicts, $121,000 of scope, and what to carry after the RFI deadline."),
    ("guides/estimate-cost-and-timing/", "Guide", "What an estimate costs", "What drives the fee and the delivery date.")]), tint=True)
main += faq_html(FAQ, 'Questions about <span class="accent">takeoffs</span>', lang=EN)
main += intake(lang=EN)
page(P, "Quantity takeoff services and bill of quantities for bidding | Ladder",
     "Quantity takeoff services for bidding: an Excel takeoff by CSI division with the sheet and calculation behind every quantity, draft RFIs and optional pricing. AI reads every sheet; a cost professional reviews every number.",
     main, [service_ld(P, "Quantity takeoff and bill of quantities", "Quantity takeoff by CSI division with sheet references, draft RFIs and optional pricing, reviewed by a cost professional.", "Quantity takeoff"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Estimate & takeoff review
P = "estimate-review/"
CR = [("", "Ladder"), ("quantity-takeoff/", "Takeoff & BOQ"), (P, "Estimate & takeoff review")]
FAQ = [
    ("How is a review different from a new takeoff?", "A review works on the estimate or takeoff you already have: we keep its structure, numbering and wording and mark what to fix, add or ask. If the existing document is too thin to review, we say so in the proposal and suggest the cheaper route."),
    ("Do you check every line or a sample?", "Depth is set in the proposal. Typically we re-measure the lines that carry most of the cost, check completeness against the full set, and check structure, units and descriptions throughout."),
    ("We’re a GC. Is this useful before we bid?", "Yes. When the owner’s quantities are off, it affects your number and your pay applications. The review shows where quantities are high or low against the drawings, and what’s missing, before bid day."),
    ("What do we get back?", "Your workbook with changes marked, and a findings sheet: line, finding, source, proposed correction and status. Questions are written as RFIs you can send as they are."),
]
diff = lambda code, title, was, now, issue, src, pill, pcls: f'''<article class="dcard"><div class="dcard-h"><b><span class="hboq"><span class="code">{code}</span></span> {title}</b><span class="pill {pcls}">{pill}</span></div>
<div class="dgrid"><div><h4>In the original</h4><span class="was">{was}</span></div><div><h4>Finding</h4>{issue}</div><div><h4>Source</h4><span class="hboq"><span class="ref">{src}</span></span></div><div><h4>After review</h4><span class="now">{now}</span></div></div></article>'''
main = hero(P, CR, 'Estimate and takeoff review, <span class="accent">before bid day.</span>',
            "Have an estimate or takeoff from a consultant, a sub or last month’s version of the set? Our cost professionals check it against the drawings and specs: quantities, missing or duplicated scope, and units and descriptions that don’t match the design. You get it back in its original structure, with a finding and a source for every change.",
            ctas(P, "Review of an existing estimate or takeoff", "Send it for review"), ["Keeps your structure", "Source for every finding", "For owners before issue, GCs before bid"])
main += sec("checks", "What we check", 'Four checks, <span class="accent">on every review.</span>', "", '''      <div class="cols">
        <div><span class="k">01</span><h3>Quantities</h3><p>Lines that carry most of the cost, re-measured from the drawings and compared with what’s in the estimate.</p></div>
        <div><span class="k">02</span><h3>Completeness</h3><p>Work shown in the drawings or specs with no line in the estimate, and lines that appear twice.</p></div>
        <div><span class="k">03</span><h3>Consistency</h3><p>Description, unit and spec reference of each line against what’s drawn and what Division 01 requires.</p></div>
        <div><span class="k">04</span><h3>Pricing</h3><p>If the estimate is priced: rates out of range for the scope, and allowances that should be measured.</p></div>
      </div>''', tint=True)
main += sec("findings", "What a finding looks like", 'What it said, <span class="accent">what we found, and where.</span>', "Three example findings, to show the format. In the real report each finding links to its sheet and spec section.", f'''      <div class="diff">
{diff("09 29 00", "Gypsum board partitions", "42,600 SF", "47,900 SF", "Level 3 corridor walls were left out of the measurement.", "A-103 · A-104", "Corrected", "ok")}
{diff("—", "Overflow roof drains", "No line", "New line in 22 14 26", "Spec and plumbing roof plan call for overflow drains at every primary drain. The estimate has none.", "P-501 · Spec 22 14 26", "Line added", "ok")}
{diff("08 71 00", "Door hardware · set 4", "No closers", "Pending answer", "Spec includes a closer in set 4; the door schedule leaves it out.", "Spec 08 71 00 · A-601", "RFI", "q")}
      </div>''')
main += why_block(P, tint=True)
main += sec("more", "", 'Keep <span class="accent">reading</span>', "", related(P, [
    ("guides/drawing-spec-conflicts/", "Guide", "When drawings and specs disagree", "One conflict from start to finish: how we found it, the RFI, and what changed."),
    ("quantity-takeoff/", "Service", "New quantity takeoff", "When there’s no takeoff yet, or the existing one is too thin to review."),
    ("sample/", "Sample", "Sample estimate", "Lines with the drawing and calculation behind each quantity.")]))
main += faq_html(FAQ, 'Questions about <span class="accent">reviews</span>', lang=EN)
main += intake('Send the estimate <span class="accent">and the set.</span>', "Add a link to a folder with the existing estimate or takeoff and the drawings. We’ll come back with review scope, fee and delivery date.", lang=EN)
page(P, "Construction estimate and takeoff review | Ladder",
     "Independent review of a construction estimate or quantity takeoff against the drawings and specs: quantities, missing or duplicated scope, units, descriptions and pricing. Your structure kept, a source for every finding.",
     main, [service_ld(P, "Estimate and takeoff review", "Independent review of an existing estimate or takeoff against drawings and specs, with a findings sheet.", "Estimate review"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Cost estimates
P = "cost-estimates/"
CR = [("", "Ladder"), (P, "Cost estimates")]
FAQ = [
    ("How accurate is an early-stage estimate?", "It depends on how much of the project is defined. So every estimate lists what was measured from drawings, what was carried as a parameter, and which decisions are still open, so you can see what could move the number."),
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
main = hero(P, CR, 'Construction cost estimates, <span class="accent">at every design stage.</span>',
            "An estimate that fits what’s on the table: a program and areas at concept, schematic drawings, or construction documents. At every stage you get costs by division or system, a comparison with budget and written assumptions, so you can see what could move the number as design develops.",
            '<a class="btn btn-dark btn-lg" href="#start" data-need="Design-stage cost estimate">Get a quote for an estimate <span class="arr">→</span></a><a class="btn btn-outline btn-lg" href="#stages">What each stage includes</a>',
            ["CSI MasterFormat or UniFormat", "Variance to budget", "Price source on every line"])
main += sec("stages", "By stage", 'What the estimate knows <span class="accent">at each stage.</span>', "Pick a design stage.", f'''      <div class="stg-tabs" role="tablist" aria-label="Design stage">
        {"".join(f'<button type="button" role="tab" id="tab-{i}" aria-controls="stg-{i}" aria-selected="{"true" if i==0 else "false"}">{t}</button>' for i,(t,_) in enumerate(tabs))}
      </div>
{stage(0, tabs[0][1], ["Program: areas, units, floors and uses", "Building type and agreed quality level", "Cost data from comparable projects"], ["Cost model by system (UniFormat)", "Assumptions for every system", "Range driven by open decisions"], ["Structural system", "Envelope and final finish level", "Site and soil conditions"])}
{stage(1, tabs[1][1], ["Schematic architectural drawings", "Preliminary structural system", "Main consultant requirements"], ["Measured quantities for structure and envelope", "Comparison with the owner’s budget", "Costed alternatives for major systems"], ["Details and specifications", "Full MEP design", "Sitework and utilities"])}
{stage(2, tabs[2][1], ["DD or construction documents and specs", "Consultant drawings", "Door, window and finish schedules"], ["Detailed estimate by CSI division", "A basis to level contractor bids", "RFIs before the bid goes out"], ["Market pricing at bid time", "Answers to open RFIs"])}
{stage(3, tabs[3][1], ["The previous estimate", "The revised drawings"], ["What changed in design and quantities", "Cost impact by division", "Where design is over budget, with options to get back"], ["Changes not yet drawn"])}''')
main += sec("inside", "In every estimate", 'A number you can <span class="accent">explain.</span>', "", '''      <div class="cols">
        <div><span class="k">01</span><h3>Costs by division</h3><p>UniFormat systems early, CSI MasterFormat divisions once there are construction documents.</p></div>
        <div><span class="k">02</span><h3>Measured and parametric</h3><p>Measured quantities where drawn, marked parameters where not. You see what was measured and what was assumed.</p></div>
        <div><span class="k">03</span><h3>Price source</h3><p>Cost database, regional data, quotes or your historicals, noted on every line.</p></div>
        <div><span class="k">04</span><h3>Budget and options</h3><p>Variance to budget, and costed alternatives where design is over it.</p></div>
      </div>''', tint=True)
main += why_block(P)
main += sec("more", "", 'Keep <span class="accent">reading</span>', "", related(P, [
    ("quantity-takeoff/", "Service", "Quantity takeoff for bidding", "When CDs are ready and the estimate becomes a takeoff for bidders."),
    ("bid-management/", "Service", "Bid management and leveling", "The estimate is the basis for leveling contractor bids."),
    ("guides/estimate-cost-and-timing/", "Guide", "What an estimate costs", "What drives the fee and the delivery date.")]), tint=True)
main += faq_html(FAQ, 'Questions about <span class="accent">estimates</span>', lang=EN)
main += intake('Tell us about <span class="accent">the project.</span>', "What exists (program, schematic or construction drawings) and the budget. We’ll come back with an estimate proposal, fee and delivery date.", lang=EN)
page(P, "Construction cost estimating services from concept to bid | Ladder",
     "Construction cost estimates at every design stage: costs by division or system, measured quantities where drawn, variance to budget and a basis of estimate. AI reads the set; a cost professional prices and reviews.",
     main, [service_ld(P, "Construction cost estimates", "Cost estimates at every design stage with costs by division, variance to budget and a basis of estimate.", "Construction cost estimating"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

# ---------------------------------------------------------------- Bid management
P = "bid-management/"
CR = [("", "Ladder"), (P, "Bid management")]
FAQ = [
    ("What does bid management include?", "The bid package (bill of quantities, specs and drawings), distribution to the bidders you approve, bidder questions collected and answered with the design team, and bids checked and leveled line by line and against the estimate."),
    ("What is bid leveling?", "Contractor bids rarely cover exactly the same scope. Leveling fills excluded or unpriced scope from the estimate so you compare the same scope. The low bid as submitted is not always low once that’s done."),
    ("Who picks the winner?", "You do. The report shows the comparison, the gaps, the qualifications and our recommendation; the decision stays with the owner."),
    ("Can we order leveling only?", "Yes. If you already have bids, we check and level them against the bill of quantities and an estimate, and return a comparison report."),
]
B = lambda a, b: f'<span data-a="{a}" data-b="{b}">{a}</span>'
lev = f'''      <div class="lev" id="lev">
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
            "From bill of quantities to recommendation: we assemble the bid package, collect bidder questions and answer them with the design team, and level bids line by line and against the estimate. The report shows where bids that look alike cover different scope.",
            '<a class="btn btn-dark btn-lg" href="#start" data-need="Bid management and leveling">Get a quote for bid management <span class="arr">→</span></a><a class="btn btn-outline btn-lg" href="#leveling">How we level bids</a>',
            ["Bid package", "Bidder questions", "Line-by-line leveling", "Report and recommendation"])
main += sec("leveling", "Bid leveling", 'The low bid <span class="accent">isn’t always low.</span>', "", lev, tint=True)
main += sec("process", "What’s included", 'From bid package <span class="accent">to recommendation.</span>', "", '''      <ol class="hproc">
        <li><h3>Bid package</h3><p>Bill of quantities, specs and drawings in one organized issue, with bidder instructions and a single bid form.</p></li>
        <li><h3>Bidder questions</h3><p>Questions from all bidders collected, answered with the design team, and issued to everyone.</p></li>
        <li><h3>Leveling and report</h3><p>Completeness, exclusions and qualifications checked, bids leveled against the estimate, outliers flagged, report with a recommendation.</p></li>
      </ol>''')
main += why_block(P, tint=True)
main += sec("more", "", 'Keep <span class="accent">reading</span>', "", related(P, [
    ("quantity-takeoff/", "Service", "Bill of quantities for bidding", "A common bill of quantities is what makes bids comparable."),
    ("cost-estimates/", "Service", "Estimate before bid", "The basis every bid is checked against."),
    ("guides/bid-leveling/", "Worked example", "Why bids come in 30% apart", "Four bids on one package, and how leveling changed who was low.")]))
main += faq_html(FAQ, 'Questions about <span class="accent">bid management</span>', lang=EN)
main += intake('Tell us about <span class="accent">the bid.</span>', "Where the drawings are, how many bidders and the bid date. We’ll come back with a proposal, fee and schedule.", lang=EN)
page(P, "Bid management and bid leveling services | Ladder",
     "Bid management for construction projects: bid package, bidder questions, and contractor bids leveled line by line against the estimate, with excluded scope filled and a comparison report with a recommendation.",
     main, [service_ld(P, "Bid management and bid leveling", "Bid package, bidder questions, and bid leveling against the estimate with a comparison report.", "Bid management"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)
print("en services ok")
