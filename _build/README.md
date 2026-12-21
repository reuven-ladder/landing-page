# Site build (Hebrew and English generated pages)

Jekyll skips this folder, so nothing here is published. Run every script from inside `_build/`.

Generated pages
- `python3 pages_services.py` → /he/boq-review/, /he/cost-estimates/, /he/tender-management/
- `python3 pages_guides.py` → /he/guides/ and its three guides
- `python3 pages_en.py` → /quantity-takeoff/, /estimate-review/, /cost-estimates/, /bid-management/
- `python3 pages_en_guides.py` → /guides/ and its three guides
- `python3 build_sample.py` → /he/sample/ (rows in `sample_data.py`, drawings in `drawings.py`)
- `python3 build_sample_en.py` → /sample/ evidence layer, from `sample_en_src.html`
- `python3 build_approach_he.py` → /he/approach/, translated from /approach/
- `python3 build_xlsx.py`, `build_template.py` → Hebrew sample Excel and blank template

Hand-written pages, touched by scripts
- `seo_pass.py` (run last, after any build): brand entity, company/approach/sample schema, Hebrew OG image, Hebrew bid-comparison FAQ, robots.txt. Idempotent.
- `rechrome.py` re-applies the shared header and footer to /he/, /he/boq/, /he/company/ and the sample template
- `en_home.py` applies the shared header, footer, intake form and links to /, /approach/, /company/

Shared
- `site_gen.py`: header, footer, intake forms, hreflang pairs (PAIRS), schema helpers, the "why Ladder" block

Case studies
- `python3 case_page.py cases/<slug>.json` builds /he/projects/<slug>/ and/or /projects/<slug>/. It refuses to build while any field says FILL. Copy `cases/TEMPLATE.json` and fill only approved facts.

Docs
- `MEASUREMENT.md`: queries, AI prompts and events to track monthly
- `OUTREACH.md`: testimonial request, LinkedIn post and trade-press pitch drafts
