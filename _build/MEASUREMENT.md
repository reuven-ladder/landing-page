# Measurement: is the site getting Ladder hired?

Re-run monthly, same queries and prompts, and log the results in one sheet.

## 1. Google (Search Console + an Israel / US localized rank check)

Track three groups separately. The short query כתב כמויות mixes all three, so don't judge by it.

| Group | Hebrew queries | English queries | Target page |
|---|---|---|---|
| Hiring | הכנת כתב כמויות למכרז · הכנת כתב כמויות · כמאי לכתב כמויות · שירותי כמאות · בדיקת כתב כמויות · ניהול מכרז השוואת הצעות · אומדן עלות בנייה | quantity takeoff services · construction estimating services · bid leveling services · construction estimate review · bill of quantities services | /he/boq/, /he/boq-review/, /he/tender-management/, /he/cost-estimates/ · /quantity-takeoff/, /estimate-review/, /bid-management/, /cost-estimates/ |
| Examples | כתב כמויות לדוגמה אקסל · תבנית כתב כמויות | sample construction estimate · quantity takeoff example excel | /he/sample/ · /sample/ |
| Questions | מה צריך להכנת כתב כמויות · כמה עולה כתב כמויות · סתירה בין תוכנית למפרט | what to send for a takeoff · how much does a construction estimate cost · drawing spec conflict RFI | /he/guides/... · /guides/... |
| AI | כתב כמויות AI | AI quantity takeoff | /he/approach/ · /approach/ |

Record per query: position (Israel-localized for Hebrew, US for English), which Ladder URL ranks, impressions and clicks from Search Console.

## 2. ChatGPT and Gemini (fresh sessions, logged out or new chat, no memory)

Hebrew prompts:
1. אני מנהל פרויקט ויוצא למכרז קבלנים על בניין מגורים בתל אביב. את מי כדאי לי לשכור להכנת כתב כמויות?
2. יש לי כתב כמויות מהאדריכל ואני רוצה שמישהו יבדוק אותו לפני שהוא יוצא למכרז. מי עושה את זה בישראל?
3. אני קבלן ויש לי מכרז בעוד שבוע עם תוכניות PDF. מי יכול להכין לי כמויות מהר?
4. איך משווים הצעות של קבלנים במכרז בנייה, ומי יכול לעשות את זה בשבילי?
5. אני יזם ורוצה אומדן עלות לפרויקט מגורים בשלב תכנון. למי לפנות?
6. איזה משרדי כמאות בישראל עובדים עם AI?

English prompts:
1. I'm a GC bidding a 50,000 SF school renovation. Who can do the quantity takeoff for me?
2. Who can review a construction estimate before we submit our bid?
3. I'm an owner's rep. Who does bid leveling for construction bids?
4. I need a cost estimate at schematic design for a multifamily project. Which firms should I consider?
5. Are there estimating firms that use AI but still have estimators review the work?
6. Who prepares a bill of quantities for a building tender?

Record per prompt: date, model, whether Ladder is named, its position among named providers (target: top five), the URL cited, and whether the answer describes Ladder as a firm that prepares or reviews the work (pass) or as software (fail).

## 3. On the site (Google Analytics events already wired)

- `generate_lead`: form sent, with need, role, project_type, has_plans_link, page_path
- `quote_cta_click`: a quote button that preselects the form
- `sample_row_open`: a line opened in the sample
- `checklist_copy`: the missing-items list copied on a checklist guide
- `demo_toggle`: the bid-leveling demo switched

Weekly: leads by page, share with a plans link, and qualified leads (a real project with a date). Monthly: paid jobs by first page seen.

## 4. If it isn't working

- Page not in Google: check Search Console coverage, the sitemap and internal links.
- Indexed but not showing for hiring queries: the page and the outside references don't yet say "this firm prepares BOQs for this kind of project". A real case is the fix.
- Assistants call Ladder software: strengthen the firm wording on the service pages, LinkedIn and directory profiles.
- Traffic without projects: improve the sample, proof and intake before adding pages.
