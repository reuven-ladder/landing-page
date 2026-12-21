# -*- coding: utf-8 -*-
"""One-off edits to the hand-written English pages: home, approach, company. Safe to re-run."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import header, footer, REPO, FORMS

# ---------------- home
p = REPO / "index.html"
s = p.read_text()
s = re.sub(r'<header class="site-header">.*?</header>', lambda m: header("", "#start"), s, count=1, flags=re.S)
s = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer(""), s, count=1, flags=re.S)
if "he-pages.css" not in s:
    s = s.replace('<link rel="stylesheet" href="assets/world.css?v=22" />', '<link rel="stylesheet" href="assets/world.css?v=22" />\n  <link rel="stylesheet" href="assets/he-pages.css?v=13" />', 1)
for a, b in [('data-need="Takeoff &amp; bill of quantities"', 'data-need="Quantity takeoff / bill of quantities"'),
             ('data-need="Bid management"', 'data-need="Bid management and leveling"'),
             ('data-need="Cost estimate"', 'data-need="Design-stage cost estimate"')]:
    s = s.replace(a, b)
# service cards on the home page link their own pages; "Why Ladder" lives inside How we work
if 'id="guides"' not in s:
    guides = '''  <!-- ============ GUIDES ============ -->
  <section class="sec tint" id="guides">
    <div class="wrap">
      <div class="sec-head"><div><p class="sec-label">Guides</p><h2 class="sec-title">Before <span class="accent">bid day.</span></h2></div><p class="sec-sub">Answers to the questions that come up on every bid, written so you can use them without calling us.</p></div>
      <div class="gcards">
        <a class="gcard" href="guides/bid-leveling/"><span class="k">Worked example</span><h3>Why bids on the same drawings come in 30% apart</h3><p>Four drywall bids, and how leveling changed who was low.</p><span class="go">Read →</span></a>
        <a class="gcard" href="guides/estimate-cost-and-timing/"><span class="k">Guide</span><h3>What an estimate costs, and how long it takes</h3><p>One 40,000 SF project hour by hour, and what moves the hours.</p><span class="go">Read →</span></a>
        <a class="gcard" href="guides/drawing-spec-conflicts/"><span class="k">Worked example</span><h3>When the drawings and specs disagree</h3><p>Three conflicts, $121,000 of scope, and how three bidders read them.</p><span class="go">Read →</span></a>
      </div>
    </div>
  </section>

  <!-- ============ FAQ ============ -->'''
    s = s.replace("  <!-- ============ FAQ ============ -->", guides, 1)
s = re.sub(r'          <form id="projectForm".*?</div>\n(?=        </div>\n      </div>\n    </div>\n  </section>)', lambda m: FORMS["en"], s, count=1, flags=re.S)
s = s.replace('<p class="sec-sub">Leave your details and we’ll get back to you about the project.</p>',
              '<p class="sec-sub">Tell us about the project and add a link to the drawings. We’ll come back with scope, fee and delivery date.</p>')
s = re.sub(r"<script>\n  document\.querySelectorAll\('\[data-need\]'\).*?</script>\n", '<script src="assets/intake.js?v=2"></script>\n', s, count=1, flags=re.S)
s = s.replace('<script src="assets/site.js?v=6"></script>', '<script src="assets/site.js?v=3"></script>')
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
s = s.replace('<script src="../assets/site.js?v=6"></script>', '<script src="../assets/site.js?v=3"></script>')
p.write_text(s)

# ---------------- company
p = REPO / "company/index.html"
s = p.read_text()
s = re.sub(r'<header class="site-header">.*?</header>', lambda m: header("company/", "../#start"), s, count=1, flags=re.S)
s = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer("company/"), s, count=1, flags=re.S)
p.write_text(s)
print("en home ok")
