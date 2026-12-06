# -*- coding: utf-8 -*-
"""One-off edits to the hand-written English pages: home, approach, company. Safe to re-run."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import header, footer, why_block, REPO, FORMS

# ---------------- home
p = REPO / "index.html"
s = p.read_text()
s = re.sub(r'<header class="site-header">.*?</header>', lambda m: header("", "#start"), s, count=1, flags=re.S)
s = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer(""), s, count=1, flags=re.S)
if "he-pages.css" not in s:
    s = s.replace('<link rel="stylesheet" href="assets/world.css?v=21" />', '<link rel="stylesheet" href="assets/world.css?v=21" />\n  <link rel="stylesheet" href="assets/he-pages.css?v=3" />', 1)
for a, b in [('data-need="Takeoff &amp; bill of quantities"', 'data-need="Quantity takeoff / bill of quantities"'),
             ('data-need="Bid management"', 'data-need="Bid management and leveling"'),
             ('data-need="Cost estimate"', 'data-need="Design-stage cost estimate"')]:
    s = s.replace(a, b)
links = [('<li>Bill of quantities priced from the agreed pricing sources</li>', ['<li class="srv-more"><a class="link-arrow" href="quantity-takeoff/">What’s in our takeoff →</a></li>', '<li class="srv-more"><a class="link-arrow" href="estimate-review/">Have an estimate? Get it reviewed →</a></li>']),
         ('<li>Bid comparison report with a recommendation</li>', ['<li class="srv-more"><a class="link-arrow" href="bid-management/">How we level bids →</a></li>']),
         ('<li>Basis of estimate: quantities, rates and assumptions</li>', ['<li class="srv-more"><a class="link-arrow" href="cost-estimates/">Estimates by design stage →</a></li>'])]
for anchor, extra in links:
    if extra[0] not in s:
        assert anchor in s, anchor
        s = s.replace(anchor, anchor + "\n            " + "\n            ".join(extra), 1)
if 'id="why"' not in s:
    s = s.replace("  <!-- ============ AUDIENCE ============ -->", why_block("") + "\n\n  <!-- ============ AUDIENCE ============ -->", 1)
if 'id="guides"' not in s:
    guides = '''  <!-- ============ GUIDES ============ -->
  <section class="sec tint" id="guides">
    <div class="wrap">
      <div class="sec-head"><div><p class="sec-label">Guides</p><h2 class="sec-title">Before <span class="accent">bid day.</span></h2></div><p class="sec-sub">Answers to the questions that come up on every bid, usable without calling us.</p></div>
      <div class="gcards">
        <a class="gcard" href="guides/bid-set-checklist/"><span class="k">Checklist</span><h3>What to send for a quantity takeoff</h3><p>Tick what you have and see what’s missing and what it changes.</p><span class="go">Open the checklist →</span></a>
        <a class="gcard" href="guides/estimate-cost-and-timing/"><span class="k">Guide</span><h3>What an estimate costs, and how long it takes</h3><p>What drives the fee, and how to compare estimating proposals.</p><span class="go">Read →</span></a>
        <a class="gcard" href="guides/drawing-spec-conflicts/"><span class="k">Worked example</span><h3>When the drawings and specs disagree</h3><p>One conflict, from finding to RFI to estimate.</p><span class="go">Read →</span></a>
      </div>
    </div>
  </section>

  <!-- ============ FAQ ============ -->'''
    s = s.replace("  <!-- ============ FAQ ============ -->", guides, 1)
s = re.sub(r'          <form id="projectForm".*?</div>\n(?=        </div>\n      </div>\n    </div>\n  </section>)', lambda m: FORMS["en"], s, count=1, flags=re.S)
s = s.replace('<p class="sec-sub">Leave your details and we’ll get back to you about the project.</p>',
              '<p class="sec-sub">Tell us about the project and add a link to the drawings. We’ll come back with scope, fee and delivery date.</p>')
s = re.sub(r"<script>\n  document\.querySelectorAll\('\[data-need\]'\).*?</script>\n", '<script src="assets/intake.js?v=2"></script>\n', s, count=1, flags=re.S)
s = s.replace('<script src="assets/site.js?v=2"></script>', '<script src="assets/site.js?v=3"></script>')
# service offers point at their pages
for name, url in [('"name": "Quantity takeoff', "quantity-takeoff/"), ('"name": "Bid management"', "bid-management/"), ('"name": "Cost estimates', "cost-estimates/")]:
    m = re.search(re.escape(name) + r'[^"]*",', s)
    if m and f'getladder.ai/{url}' not in s[m.end():m.end() + 120]:
        s = s[:m.end()] + f'\n       "url": "https://getladder.ai/{url}",' + s[m.end():]
p.write_text(s)

# ---------------- approach: shared header, footer, hreflang pair
p = REPO / "approach/index.html"
s = p.read_text()
s = re.sub(r'<header class="site-header">.*?</header>', lambda m: header("approach/", "../quantity-takeoff/#start"), s, count=1, flags=re.S)
if '<footer class="site-footer">' not in s:
    s = s.replace("</main>\n", "</main>\n\n" + footer("approach/") + "\n", 1)
if 'hreflang="he" href="https://getladder.ai/he/approach/"' not in s:
    s = s.replace('<link rel="canonical" href="https://getladder.ai/approach/" />', '<link rel="canonical" href="https://getladder.ai/approach/" />\n  <link rel="alternate" hreflang="en" href="https://getladder.ai/approach/" />\n  <link rel="alternate" hreflang="he" href="https://getladder.ai/he/approach/" />\n  <link rel="alternate" hreflang="x-default" href="https://getladder.ai/approach/" />', 1)
s = s.replace('<title>Why Ladder — Ladder</title>', '<title>How we work with AI — Ladder, construction cost estimating</title>')
s = s.replace('href="../#start">Get a quote', 'href="../quantity-takeoff/#start">Get a quote')
s = s.replace('<script src="../assets/site.js?v=2"></script>', '<script src="../assets/site.js?v=3"></script>')
p.write_text(s)

# ---------------- company
p = REPO / "company/index.html"
s = p.read_text()
s = re.sub(r'<header class="site-header">.*?</header>', lambda m: header("company/", "../#start"), s, count=1, flags=re.S)
s = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer("company/"), s, count=1, flags=re.S)
p.write_text(s)
print("en home ok")
