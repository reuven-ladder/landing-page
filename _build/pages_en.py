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
    cells = "".join(f'<div class="opt{" opt-main" if main else ""}"><span class="k">{k}</span>{f"<h3>{h}</h3>" if h else ""}<ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for k, h, li, main in items)
    return f'      <div class="opts opts-{len(items)}">{cells}</div>'


def how(stp, send):
    ol = "".join(f"<li><h3>{h}</h3><p>{d}</p></li>" for h, d in stp)
    return f'''      <div class="how">
        <ol class="hproc">{ol}</ol>
        <aside class="send"><h3>What to send</h3><ul>{"".join(f"<li>{x}</li>" for x in send)}</ul></aside>
      </div>'''


def case(p, k, h, d, to, cta):
    return f'''      <a class="case" href="{link(p, to)}"><span class="k">{k}</span>{f"<h3>{h}</h3>" if h else ""}<p>{d}</p><span class="go">{cta} →</span></a>'''


CHECKED = '<p class="checked">Every deliverable is reviewed by a cost professional before it leaves Ladder. <a class="link-arrow" href="{}">How we work with AI →</a></p>'

# ---------------------------------------------------------------- Quantity takeoff & BOQ
P = "quantity-takeoff/"
CR = [("", "Ladder"), (P, "Quantity takeoff & BOQ")]
FAQ = [
    ("Can I get quantities without pricing?", "Yes. An unpriced takeoff or bill of quantities is the standard deliverable for bidding. Pricing from our cost database, supplier quotes or your own rates is an option."),
    ("How do you handle conflicts between drawings and specs?", "We write each one as a draft RFI and measure the open line on a stated assumption, so you can see what’s carried and why."),
    ("What does it cost and how long does it take?", "It depends on the trades in scope, size and repetition, how complete the set is, whether you need pricing, and the bid date. Send a link to the set and we come back with scope, fee and a delivery date before any work starts."),
]
main = hero(P, CR, 'Quantity takeoffs and <span class="accent">bills of quantities</span>',
            "Your estimators are tied up on three other bids. Send us the set: you get an Excel bill of quantities by CSI division, marked drawings with every line on its own layer, a short report on what to answer before pricing, and pricing if you want it.",
            ctas(P, "Quantity takeoff / bill of quantities"))
main += logos(P)
main += sec("deliverable", "What it looks like", "From the drawing to the bill of quantities", "An illustrative project: the drawing, the measured quantities and the lines they become in the workbook.",
            stage_show("en", "0,1", "From drawing to bill of quantities", [
                ("Excel bill of quantities", "Line items by CSI division, each marked firm, provisional or allowance (a set amount where the drawings don’t show enough yet)."),
                ("Marked drawings", "Every measured line on its own layer in the takeoff PDF."),
                ("Questions and assumptions", "Draft RFIs, assumptions and exclusions in writing."),
                ("Review", "An estimator checks quantities against the drawings before delivery.")]) + f'\n      <p class="fig-cap">A full deliverable for a restaurant remodel: <a href="{link(P, "sample/taco-bell-029543-report.pdf")}" download>report</a>, <a href="{link(P, "sample/taco-bell-029543-bill-of-quantities.xlsx")}" download>Excel</a>, <a href="{link(P, "sample/taco-bell-029543-quantity-takeoff.pdf")}" download>marked takeoff</a>.</p>', tint=True)
main = for_line(main, 'For general contractors bidding a job, owner’s reps issuing a bid, and owners and architects checking a set.')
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
main += sec("example", "Worked example", 'Three drawing and spec conflicts, $121,000 of scope', "", case(P, "Worked example", "", "How three bidders read the same conflicts three ways, and what to carry after the RFI deadline.", "guides/drawing-spec-conflicts/", "Read the example"), tint=True)
main += faq_html(FAQ, "Questions about takeoffs", lang=EN)
main += intake(None, "Send a link to the drawings, specs and addenda, the bid date, and whether you need it priced. We’ll come back with scope, fee and delivery date.", lang=EN)
page(P, "Quantity takeoff services and bill of quantities for bidding | Ladder",
     "Quantity takeoff services for bidding: an Excel takeoff by CSI division with the sheet and calculation behind every quantity, draft RFIs and optional pricing. AI reads the set and a cost professional reviews the numbers.",
     main, [service_ld(P, "Quantity takeoff and bill of quantities", "Quantity takeoff by CSI division with sheet references, draft RFIs and optional pricing, reviewed by a cost professional.", "Quantity takeoff"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)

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
main += sec("stages", "From design to bid", 'One estimate that follows <span class="accent">the design.</span>', "Every design stage makes decisions that move the cost. We estimate from what exists at that stage and update it as the design develops: a cost range at concept, a check against budget at schematic design, and a detailed estimate before bid that becomes the basis for leveling contractor bids.",
            design_show("en", "Illustrative project", "Design stage", [
    ("Concept", "A budget from day one", "Before there are drawings: does the project work, and what budget does it need?", [
        ("Based on", "Program areas, units, floors and uses, building type, agreed quality level and cost data from comparable projects."),
        ("What you get", "A cost model by system (UniFormat), assumptions for every system, and a range driven by open decisions."),
        ("Still open", "Structural system, envelope, final finish level and site conditions. These are what will move the number.")]),
    ("Schematic design", "First check against the budget", "First drawings exist: is the design still on budget?", [
        ("Based on", "Schematic architectural drawings, the preliminary structural system and main consultant requirements."),
        ("What you get", "Measured quantities for structure and envelope, a comparison with the budget and costed alternatives for major systems."),
        ("Still open", "Details and specifications, full MEP design, sitework and utilities.")]),
    ("DD and CDs", "Detailed estimate before bid", "Before the bid goes out: what should this cost?", [
        ("Based on", "DD or construction documents, specs, consultant drawings and door, window and finish schedules."),
        ("What you get", "A detailed estimate by CSI division from measured quantities, the basis for leveling contractor bids, and RFIs before the bid goes out."),
        ("Still open", "Market pricing at bid time and answers to open RFIs.")]),
    ("Revision", "Update after a design change", "The design changed: what does it do to the cost?", [
        ("Based on", "The previous estimate and the revised drawings."),
        ("What you get", "What changed in design and quantities, the cost impact by division, and options to get back to budget."),
        ("Still open", "Changes not yet drawn.")])]), tint=True)
main = for_line(main, 'For owners, developers, owner’s reps and architects, from deciding whether to build to holding the budget.')
main += sec("example", "Worked example", 'What an estimate costs, and how long it takes', "", case(P, "Guide", "", "One 40,000 SF project hour by hour, and what moves the hours.", "guides/estimate-cost-and-timing/", "Read the guide"), tint=True)
main += faq_html(FAQ, "Questions about estimates", lang=EN)
main += intake('Tell us about <span class="accent">the project.</span>', "Send whatever exists (program and areas, schematic drawings, or CDs and specs) and your budget. We’ll come back with an estimate proposal, fee and delivery date.", lang=EN)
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
main += sec("leveling", "What it looks like", 'The same bids, before and after leveling', "", lev, tint=True)
main = for_line(main, 'For owners and owner’s reps running a bid, or anyone holding bids that need leveling.')
main += sec("options", "Options", "Full bid management, or leveling only", "", options([
    ("Most requested", "Bid management", ["Bid package: bill of quantities, specs, drawings, bidder instructions and a single bid form", "Bidder questions collected, answered with the design team and issued to everyone", "Leveling and a comparison report with a recommendation"], True),
    ("When you have bids", "Leveling only", ["Bids checked for completeness, exclusions and qualifications", "Leveled against the bill of quantities and an estimate", "Comparison report with outliers flagged"], False)]), tint=True)
main += sec("example", "Worked example", 'Why bids on the same drawings come in 30% apart', "", case(P, "Worked example", "", "Four drywall bids on one package, and how leveling changed who was low.", "guides/bid-leveling/", "Read the example"), tint=True)
main += faq_html(FAQ, "Questions about bid management", lang=EN)
main += intake('Tell us about <span class="accent">the bid.</span>', "Send a link to the drawings and specs, your bidder list and the bid date, or the bids you already have. We’ll come back with a proposal, fee and schedule.", lang=EN)
page(P, "Bid management and bid leveling services | Ladder",
     "Bid management for construction projects: bid package, bidder questions, and contractor bids leveled line by line against the estimate, with excluded scope filled and a comparison report with a recommendation.",
     main, [service_ld(P, "Bid management and bid leveling", "Bid package, bidder questions, and bid leveling against the estimate with a comparison report.", "Bid management"), crumbs_ld(CR), faq_ld(P, FAQ)], scripts=SCRIPTS)
print("en services ok")
