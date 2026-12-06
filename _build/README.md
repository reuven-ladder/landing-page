# Hebrew pages build

Source for the generated Hebrew pages. Jekyll skips this folder, so it is not published.

Run from inside `_build/`.

- `python3 pages_services.py` → /he/boq-review/, /he/cost-estimates/, /he/tender-management/
- `python3 pages_guides.py` → /he/guides/ and the three guides
- `python3 build_sample.py` → /he/sample/ (rows in `sample_data.py`, drawings in `drawings.py`)
- `python3 build_xlsx.py` / `build_template.py` → sample Excel and blank template
- `site_gen.py` holds the shared header, footer, intake form and schema helpers.

/he/ and /he/boq/ are hand-edited HTML.
To publish a real case: replace the rows in `sample_data.py` with cleared rows (e.g. Baret 12) and rebuild,
and fill the commented case block in /he/boq/index.html.
