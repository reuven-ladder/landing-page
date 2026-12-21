# -*- coding: utf-8 -*-
"""Two long-form articles on the same idea, EN and HE: the best results come from AI agents managed and monitored
by professionals. Built on Anthropic's 2026 Agentic Coding Trends Report. URLs target the searches
"ai construction estimating" (EN) and "תוכנה להכנת כתב כמויות" (HE)."""
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import *

HERE_ = pathlib.Path(__file__).parent
SRC = {"en": "Anthropic, <em>2026 Agentic Coding Trends Report</em>", "he": "Anthropic, <em dir=\"ltr\">2026 Agentic Coding Trends Report</em>"}

REFS = {
 "en": [
  ('Anthropic, <em>2026 Agentic Coding Trends Report</em>, January 2026.', "https://resources.anthropic.com/2026-agentic-coding-trends-report"),
  ('Lång K. et al., “Artificial intelligence-supported screen reading versus standard double reading in the Mammography Screening with Artificial Intelligence trial (MASAI)”, <em>The Lancet Oncology</em>, 2023.', "https://pubmed.ncbi.nlm.nih.gov/37541274/"),
  ('<em>Mata v. Avianca, Inc.</em>, No. 22-cv-1461 (S.D.N.Y. June 22, 2023), opinion and sanctions order.', "https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2022cv01461/575368/54"),
  ('RICS, <em>Artificial Intelligence in Construction</em> report, 2025.', "https://rics.org/news-insights/artificial-intelligence-in-construction-report"),
  ('RICS, <em>AI in Commercial Property and Construction Report 2026</em>.', "https://www.rics.org/news-insights/ai-in-commercial-property-and-construction-report-2026"),
 ]}
REFS["he"] = REFS["en"]


def refs(lang):
    h = "מקורות" if lang == "he" else "References"
    li = "".join(f'<li id="ref{i}" dir="ltr">{t} <a href="{u}" rel="noopener" target="_blank">{u.split("//")[1].split("/")[0]}</a></li>' for i, (t, u) in enumerate(REFS[lang], 1))
    return f'<h2 id="refs">{h}</h2>\n<ol class="refs">{li}</ol>'


def r(n):
    return f'<sup class="ref"><a href="#ref{n}">[{n}]</a></sup>'


def crew(lang):
    h = (HERE_ / "home" / f"how_{lang}.html").read_text()
    return h[h.index('<div class="crew"'):h.index('<p class="cr-more"')].rstrip()


def article(p, lang, title_tag, desc, h1, lede, tldr, toc, body, crumbs, nxt, faqs, intake_title, intake_sub):
    c = L[lang]
    toc_html = f'<nav class="toc" aria-label="{c["toc"]}"><b>{c["toc"]}</b><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ol></nav>"
    tl = f'<aside class="tldr"><h2>{c["tldr"]}</h2><ul>' + "".join(f"<li>{x}</li>" for x in tldr) + "</ul></aside>"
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
    main += faq_html(faqs, title=("Common questions" if lang == "en" else 'שאלות <span class="accent">נפוצות</span>'), lang=lang) + "\n"
    main += intake(intake_title, intake_sub, lang=lang)
    page(p, title_tag, desc, main, [article_ld(p, re.sub(r"<[^>]+>", "", h1), desc), crumbs_ld(crumbs), faq_ld(p, faqs)],
         og_title=title_tag, scripts=("intake.js?v=2", "crew.js?v=3"))


def split(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


# ================================================================ EN
P = "ai-construction-estimating/"
body = f'''<h2 id="question">The question behind the search</h2>
<p>Most people who search for “AI construction estimating” are hoping for one thing: a tool that takes a drawing set and returns a number. The technology is real. AI can now read a 200-sheet set, count every door and measure every wall faster than any person. So why do we still put an estimator on every job?</p>
<p>The best answer doesn’t come from construction. It comes from software engineering, the field where AI agents are furthest along, and from the people who build them.</p>

<h2 id="research">What the people building AI agents found</h2>
<p>In its 2026 report on agentic coding, Anthropic, the company behind Claude, looked at how its own engineers work with AI. They use it in roughly <strong>60% of their work</strong>.{r(1)} Yet they say they can <strong>“fully delegate” only 0–20% of their tasks</strong>. The rest is collaboration: the AI does the work, a person sets it up, supervises it, checks it and decides.</p>
<p>The report explains the pattern. Engineers hand off tasks that are <em>easily verifiable</em>, where they “can relatively easily sniff-check on correctness.” They keep for themselves anything that needs design judgment, organizational context or “taste.” One engineer put it this way:</p>
<blockquote>“I’m primarily using AI in cases where I know what the answer should be or should look like. I developed that ability by doing software engineering ‘the hard way.’”{r(1)}</blockquote>
<p>Replace “software engineering” with “estimating” and you have the whole argument. An agent that counts 212 doors is only useful if someone knows what a door schedule for that building should look like, and notices when it doesn’t.</p>


<h2 id="cases">The same pattern, outside software</h2>
<p>This isn’t only a coding story. Two well-documented cases from other professions show both sides of it.</p>
<h3>Where it works: breast cancer screening in Sweden</h3>
<p>In the MASAI trial, more than 80,000 women in Sweden were randomly split between standard screening, where two radiologists read every mammogram, and AI-supported screening. In the AI arm, the AI didn’t make the diagnosis. It scored each exam for risk and marked suspicious areas. Low-risk exams went to one radiologist, high-risk exams to two, and the radiologists made every call.{r(2)}</p>
<p>The result, published in <em>The Lancet Oncology</em>: radiologists’ reading workload fell by <strong>44%</strong>, and the AI-supported arm found <strong>6 cancers per 1,000 women versus 5</strong>, without more false positives.{r(2)} That is “reviewing what matters” in practice: the machine sorts and flags, the experts spend their attention where the risk is.</p>
<h3>Where it fails: the brief nobody checked</h3>
<p>In 2023, two New York lawyers filed a brief in <em>Mata v. Avianca</em> citing six court decisions they had found with ChatGPT. None of them existed. The judge found the lawyers had acted in bad faith, fined them and their firm $5,000, and ordered them to send his ruling to every judge falsely named as an author.{r(3)} One lawyer told the court he hadn’t believed the tool could invent cases.</p>
<p>The tool was the same kind in both stories. The difference was whether a professional who knew what the answer should look like stood between the output and the decision.</p>
<h3>And construction?</h3>
<p>Construction is earlier on this curve. In a 2025 survey of more than 2,200 professionals by RICS, <strong>45%</strong> of organizations reported no AI use at all, and only <strong>1%</strong> had scaled it across projects.{r(4)} By RICS’s 2026 survey, the share of construction firms with no AI use had dropped to <strong>29%</strong>,{r(5)} but most firms are still piloting. That leaves room to adopt AI the way the radiologists did, not the way the lawyers did.</p>

<h2 id="split">What that means for a takeoff</h2>
<p>Split an estimate the way those engineers split their work, and the line falls in a predictable place.</p>
{split(["Easy to verify: agents do it", "Needs judgment: the estimator decides"], [
    ["Counting doors, fixtures and equipment from plans and schedules", "What to carry when the drawings and the spec disagree"],
    ["Measuring walls, slabs, roofing and runs", "Which unit rate and which source fits this job"],
    ["Comparing every addendum with the set before it", "What is excluded, and what becomes an allowance"],
    ["Listing every sheet and spec section read or set aside", "How to word the RFI, and whether it can wait"],
    ["Flagging a mismatch, with both sources", "The final number, and signing off before delivery"]])}
<p>Neither side of the table works alone. Agents without an estimator produce fast numbers nobody can stand behind. An estimator without agents runs out of hours on page 400 of a 1,186-page spec, and the assumptions start.</p>

<h2 id="team">From one assistant to a team of agents</h2>
<p>The same report predicts that in 2026 single agents give way to <strong>coordinated teams</strong>{r(1)}: an orchestrator splits the work among specialist agents, each with its own context, and brings the results together. It also describes the engineer’s new job as orchestrating agents, evaluating their output and making sure the work solves the right problem.</p>
<p>That is how we run an estimate. Specialist agents each read their part of the set in full: openings, structure, MEP, addenda, and one that only tracks what has been read. The estimator directs them, challenges what they find and makes every call. Here is what that looks like on one sheet:</p>
      {crew("en")}

<h2 id="oversight">Oversight that scales</h2>
<p>The report’s most useful prediction is about attention. Good agents learn <strong>when to ask for help</strong>: they flag uncertainty instead of guessing. And human review shifts <strong>from reviewing everything to reviewing what matters</strong>, with routine checks automated and the unusual cases escalated to a person.{r(1)}</p>
<p>On a takeoff, that means three layers:</p>
<ul>
<li><strong>The agent flags.</strong> A door schedule says set 4 has no closer; the spec on page 412 says it does. The agent doesn’t pick one. It flags both, with the sheet and page.</li>
<li><strong>A second agent re-measures.</strong> Quantities are checked against a separate, blind takeoff before anyone prices them.</li>
<li><strong>The estimator decides.</strong> Flagged lines go to the estimator, who prices what is clear and writes an RFI for what isn’t. Every line is reviewed before delivery.</li>
</ul>
<p>The report ends on a line we agree with: the goal isn’t to remove humans from the loop, it’s to make human expertise count where it matters most.</p>

<h2 id="software">So should you buy estimating software?</h2>
<p>Maybe. If you have estimators with time to spare, AI takeoff software makes them faster, and the judgment stays in-house. But the software doesn’t remove the work in the right-hand column of that table. Someone still has to decide what to carry, which rate to use and what to ask before bid day.</p>
<p>We built our own agents, and we deliver the work itself: an Excel bill of quantities, marked drawings and a short report on what to answer before pricing, with an estimator accountable for every line. You get the finished estimate, not a tool to learn.</p>

<h2 id="takeaways">Takeaways</h2>
<ul>
<li><strong>AI is a constant collaborator, not a replacement.</strong> Even the engineers who build it fully delegate only a small share of their work.</li>
<li><strong>Delegate what’s easy to verify.</strong> Counting and measuring go to agents. Judgment stays with an estimator who knows what the answer should look like.</li>
<li><strong>Teams beat single agents.</strong> Specialists that each read their part in full, directed by a person.</li>
<li><strong>Review what matters.</strong> Agents flag, a second pass re-checks, the estimator decides. It worked for radiologists; skipping it failed the lawyers.</li>
</ul>
{refs("en")}'''
FAQ = [
    ("Can AI do a construction takeoff on its own?", "It can count, measure and flag conflicts very fast. It still misreads details, misses scope that isn’t drawn, and can’t decide what to carry when documents disagree. That’s why an estimator checks and decides on every Ladder takeoff."),
    ("How accurate is AI estimating?", "That depends on the set and on who checks the output, so we don’t quote one figure. Every quantity in our workbook links to the sheet and calculation behind it, so you can check any line yourself."),
    ("Is my data used to train AI models?", "No. We don’t train models on client documents or data. Your drawings are used only to deliver your project."),
    ("What does it cost and how long does it take?", "It depends on the trades in scope, project size, how complete the set is and the bid date. Send a link to the set and we come back with scope, fee and delivery date before any work starts."),
]
article(P, "en", "AI construction estimating: why agents need an estimator | Ladder",
        "Why the best AI construction estimates come from AI agents managed and checked by estimators. What Anthropic’s 2026 agentic coding research found about delegating to AI, and what it means for takeoffs and estimates.",
        'AI construction estimating: <span class="accent">why the agents need an estimator</span>',
        "The engineers who build AI agents use them in 60% of their work, but fully hand off only a fifth of it at most. What that tells us about AI takeoffs and estimates, and how we split the work between agents and estimators.",
        ["Anthropic’s engineers use AI in about 60% of their work but fully delegate only 0–20% of tasks.", "They delegate what’s easy to verify and keep what needs judgment.", "In estimating: agents count and measure; an estimator decides what to carry, prices it and reviews every line."],
        [("question", "The question"), ("research", "What the research found"), ("cases", "Outside software"), ("split", "Agents vs estimator"), ("team", "A team of agents"), ("oversight", "Oversight that scales"), ("software", "Buy software?"), ("takeaways", "Takeaways"), ("refs", "References")],
        body, [("", "Ladder"), ("guides/", "Guides"), (P, "AI construction estimating")],
        [("approach/", "How we work", "How we work with AI"), ("quantity-takeoff/", "The service", "Quantity takeoff & BOQ")],
        FAQ, 'Try it on <span class="accent">your next bid.</span>', "Send a link to the drawings, specs and addenda, and the bid date. We’ll come back with scope, fee and delivery date.")

# ================================================================ HE
P = "he/boq-software/"
body = f'''<h2 id="question">מה בעצם מחפשים</h2>
<p>מי שמחפש ״תוכנה להכנת כתב כמויות״ מקווה בדרך כלל לדבר אחד: להכניס סט תוכניות ולקבל כתב כמויות. הטכנולוגיה קיימת. כלי AI יודעים היום לקרוא סט של מאתיים גיליונות, לספור כל דלת ולמדוד כל קיר מהר יותר מכל אדם. אז למה אנחנו עדיין מציבים כמאי על כל פרויקט?</p>
<p>התשובה הטובה ביותר לא מגיעה מעולם הבנייה. היא מגיעה מפיתוח תוכנה, התחום שבו סוכני AI מתקדמים יותר מכל תחום אחר, ומהאנשים שבונים אותם.</p>

<h2 id="research">מה גילו מי שבונים את סוכני ה-AI</h2>
<p>בדוח שפרסמה Anthropic, החברה שמפתחת את Claude, על מגמות בפיתוח בעזרת סוכני AI ב-2026, היא בדקה איך המהנדסים שלה עצמה עובדים עם AI. הם משתמשים בו בכ-<strong>60% מהעבודה</strong>.{r(1)} ובכל זאת, הם מעידים שהם יכולים <strong>להעביר לו לגמרי רק 0–20% מהמשימות</strong>. כל השאר הוא עבודה משותפת: ה-AI עושה את העבודה, ואדם מגדיר אותה, מפקח, בודק ומחליט.</p>
<p>הדוח מסביר את הדפוס. המהנדסים מעבירים ל-AI משימות <em>שקל לבדוק</em>, כאלה שאפשר לוודא במבט אם התוצאה נכונה. הם שומרים לעצמם כל מה שדורש שיקול דעת, הקשר ארגוני או ״טעם״. אחד המהנדסים ניסח את זה כך:</p>
<blockquote>״אני משתמש ב-AI בעיקר במקרים שבהם אני יודע איך התשובה צריכה להיראות. את היכולת הזאת פיתחתי כשעשיתי הנדסת תוכנה ׳בדרך הקשה׳.״{r(1)}</blockquote>
<p>החליפו ״הנדסת תוכנה״ ב״כמאות״ וקיבלתם את כל הטיעון. סוכן שסופר 212 דלתות מועיל רק אם מישהו יודע איך רשימת הדלתות של הבניין הזה צריכה להיראות, ושם לב כשהיא לא נראית כך.</p>


<h2 id="cases">אותו דפוס, מחוץ לתוכנה</h2>
<p>זה לא סיפור של מתכנתים בלבד. שני מקרים מתועדים היטב ממקצועות אחרים מראים את שני הצדדים.</p>
<h3>איפה זה עובד: סקר סרטן שד בשוודיה</h3>
<p>בניסוי MASAI חולקו יותר מ-80,000 נשים בשוודיה באקראי בין סקר רגיל, שבו שני רדיולוגים קוראים כל ממוגרפיה, לבין סקר בעזרת AI. בקבוצת ה-AI, ה-AI לא אבחן. הוא דירג כל בדיקה לפי רמת סיכון וסימן אזורים חשודים. בדיקות בסיכון נמוך עברו לרדיולוג אחד, בדיקות בסיכון גבוה לשניים, והרדיולוגים קיבלו כל החלטה.{r(2)}</p>
<p>התוצאה, שפורסמה ב-<em dir="ltr">The Lancet Oncology</em>: עומס הקריאה של הרדיולוגים ירד ב-<strong>44%</strong>, וקבוצת ה-AI גילתה <strong>6 מקרי סרטן לכל 1,000 נשים לעומת 5</strong>, בלי עלייה בהתראות שווא.{r(2)} זו ״בדיקה של מה שחשוב״ בפועל: המכונה ממיינת ומסמנת, והמומחים משקיעים את תשומת הלב במקום שבו נמצא הסיכון.</p>
<h3>איפה זה נכשל: כתב הטענות שאף אחד לא בדק</h3>
<p>ב-2023 הגישו שני עורכי דין בניו יורק כתב טענות בתיק <span dir="ltr"><em>Mata v. Avianca</em></span> שציטט שישה פסקי דין שמצאו בעזרת ChatGPT. אף אחד מהם לא היה קיים. השופט קבע שעורכי הדין פעלו בחוסר תום לב, קנס אותם ואת המשרד ב-5,000 דולר, והורה להם לשלוח את ההחלטה לכל שופט שהוצג בטעות כמחבר.{r(3)} אחד מהם העיד שלא האמין שהכלי מסוגל להמציא פסקי דין.</p>
<p>הכלי היה מאותו סוג בשני הסיפורים. ההבדל היה אם עמד בין התוצאה להחלטה איש מקצוע שיודע איך התשובה צריכה להיראות.</p>
<h3>ומה בענף הבנייה?</h3>
<p>הבנייה נמצאת מוקדם יותר בעקומה. בסקר של RICS מ-2025 בקרב יותר מ-2,200 אנשי מקצוע, <strong>45%</strong> מהארגונים דיווחו שאינם משתמשים ב-AI כלל, ורק <strong>1%</strong> הטמיעו אותו בכל הפרויקטים.{r(4)} בסקר של 2026 ירד שיעור חברות הבנייה שלא משתמשות ב-AI ל-<strong>29%</strong>,{r(5)} אבל רובן עדיין בשלב הניסוי. זה משאיר מקום לאמץ AI כמו שעשו הרדיולוגים, ולא כמו עורכי הדין.</p>

<h2 id="split">מה זה אומר לכתב כמויות</h2>
<p>אם מחלקים את הכנת כתב הכמויות כמו שהמהנדסים האלה מחלקים את העבודה שלהם, הקו עובר במקום צפוי.</p>
{split(["קל לבדוק: הסוכנים עושים", "דורש שיקול דעת: הכמאי מחליט"], [
    ["ספירת דלתות, כלים סניטריים וציוד מהתוכניות והרשימות", "מה נכנס לסעיף כשהתוכנית והמפרט סותרים"],
    ["מדידת קירות, תקרות, איטום וצנרת", "איך מנסחים את הסעיף לפי פרקי המפרט הכללי"],
    ["השוואת כל מהדורה ותיקון לסט שלפניו", "מה מוחרג, ומה נכנס כסעיף אומדן"],
    ["רישום כל גיליון וכל פרק במפרט שנקרא או נדחה", "איך מנסחים את שאלת ההבהרה, והאם היא יכולה לחכות"],
    ["סימון סתירה, עם שני המקורות", "הכמות הסופית, והאישור לפני המסירה"]])}
<p>אף צד של הטבלה לא עובד לבד. סוכנים בלי כמאי מייצרים מספרים מהירים שאף אחד לא יכול לעמוד מאחוריהם. כמאי בלי סוכנים נגמרות לו השעות בעמוד ה-400 של המפרט, ומשם מתחילות ההנחות.</p>

<h2 id="team">מעוזר אחד לצוות של סוכנים</h2>
<p>אותו דוח צופה שב-2026 סוכן בודד יפנה את מקומו ל<strong>צוות מתואם של סוכנים</strong>{r(1)}: סוכן מנהל מחלק את העבודה בין סוכנים מתמחים, לכל אחד הקשר משלו, ומאחד את התוצאות. הדוח מתאר גם את התפקיד החדש של המהנדס: לנהל סוכנים, להעריך את מה שהם מוציאים ולוודא שהעבודה פותרת את הבעיה הנכונה.</p>
<p>כך אנחנו מכינים כתב כמויות. סוכנים מתמחים קוראים כל אחד את החלק שלו בסט, את כולו: פתחים, קונסטרוקציה, מערכות, מהדורות, וסוכן אחד שרק עוקב אחרי מה שנקרא. הכמאי מכוון אותם, מערער על מה שהם מוצאים ומחליט בכל סעיף. כך זה נראה על גיליון אחד:</p>
      {crew("he")}

<h2 id="oversight">פיקוח שגדל עם העבודה</h2>
<p>התחזית השימושית ביותר בדוח עוסקת בתשומת לב. סוכנים טובים לומדים <strong>מתי לבקש עזרה</strong>: הם מסמנים אי-ודאות במקום לנחש. והבדיקה האנושית עוברת <strong>מבדיקה של הכול לבדיקה של מה שחשוב</strong>: הבדיקות השגרתיות אוטומטיות, והמקרים החריגים עולים לאדם.{r(1)}</p>
<p>בכתב כמויות, זה אומר שלוש שכבות:</p>
<ul>
<li><strong>הסוכן מסמן.</strong> רשימת הדלתות אומרת שלסט 4 אין מחזיר שמן; המפרט בעמוד 412 אומר שיש. הסוכן לא בוחר. הוא מסמן את שניהם, עם הגיליון והעמוד.</li>
<li><strong>סוכן שני מודד שוב.</strong> הכמויות נבדקות מול מדידה נפרדת ועצמאית לפני שמישהו מתמחר אותן.</li>
<li><strong>הכמאי מחליט.</strong> הסעיפים המסומנים עוברים לכמאי, שקובע את מה שברור ומנסח שאלת הבהרה למה שלא. כל סעיף נבדק לפני המסירה.</li>
</ul>
<p>הדוח מסתיים במשפט שאנחנו מסכימים איתו: המטרה היא לא להוציא את האדם מהתהליך, אלא לגרום למומחיות שלו להשפיע במקום שבו היא הכי חשובה.</p>

<h2 id="software">אז לקנות תוכנה?</h2>
<p>אולי. אם יש לכם כמאים עם זמן פנוי, תוכנת מדידה מבוססת AI תאיץ אותם, ושיקול הדעת יישאר אצלכם. אבל התוכנה לא מעלימה את העבודה שבעמודה השמאלית של הטבלה. מישהו עדיין צריך להחליט מה נכנס לכל סעיף, איך הוא מנוסח ומה שואלים לפני המכרז.</p>
<p>אנחנו בנינו סוכנים משלנו, ומוסרים את העבודה עצמה: כתב כמויות באקסל לפי פרקי המפרט הכללי, תוכניות מסומנות ושאלות הבהרה, עם כמאי שאחראי על כל סעיף. אתם מקבלים כתב כמויות מוכן, לא תוכנה שצריך ללמוד.</p>

<h2 id="takeaways">בשורה התחתונה</h2>
<ul>
<li><strong>AI הוא שותף קבוע, לא תחליף.</strong> גם המהנדסים שבונים אותו מעבירים לו לגמרי רק חלק קטן מהעבודה.</li>
<li><strong>מעבירים את מה שקל לבדוק.</strong> ספירה ומדידה עוברות לסוכנים. שיקול הדעת נשאר אצל כמאי שיודע איך התשובה צריכה להיראות.</li>
<li><strong>צוות עדיף על סוכן בודד.</strong> מתמחים שקוראים כל אחד את החלק שלו עד הסוף, בניהול של אדם.</li>
<li><strong>בודקים את מה שחשוב.</strong> הסוכנים מסמנים, מדידה שנייה בודקת, הכמאי מחליט. זה עבד לרדיולוגים; הוויתור על זה הכשיל את עורכי הדין.</li>
</ul>
{refs("he")}'''
FAQ = [
    ("באילו תוכנות מכינים כתב כמויות?", "בדרך כלל משלבים תוכנה למדידה מתוכניות (PDF, CAD או BIM) עם אקסל או תוכנת כמאות לבניית הכתב לפי פרקי המפרט הכללי. התוכנה מודדת, אבל מישהו עדיין צריך להחליט מה נכנס לכל סעיף ולנסח שאלות הבהרה."),
    ("אפשר לסמוך על AI שיכין כתב כמויות לבד?", "הוא סופר, מודד ומסמן סתירות מהר מאוד. הוא עדיין טועה בקריאת פרטים, מפספס עבודות שלא שורטטו ולא יכול להחליט מה נכנס לסעיף כשהמסמכים סותרים. לכן אצלנו כמאי בודק ומחליט בכל כתב."),
    ("האם המסמכים שלנו משמשים לאימון מודלים?", "לא. אנחנו לא מאמנים מודלים על מסמכים או נתונים של לקוחות. התוכניות משמשות רק להכנת העבודה שלכם."),
    ("כמה זמן זה לוקח וכמה זה עולה?", "תלוי בהיקף הפרויקט, בתחומי העבודה, בשלמות התוכניות ובמועד המכרז. שלחו קישור לתוכניות ונחזור עם היקף, שכר טרחה ומועד מסירה לפני שמתחילים."),
]
article(P, "he", "תוכנה להכנת כתב כמויות: למה סוכני AI צריכים כמאי | Ladder",
        "תוכנה להכנת כתב כמויות או סוכני AI בניהול כמאי? מה גילה דוח Anthropic על מגמות AI ב-2026 לגבי העברת עבודה ל-AI, ומה זה אומר להכנת כתב כמויות.",
        'תוכנה להכנת כתב כמויות: <span class="accent">למה סוכני AI צריכים כמאי</span>',
        "המהנדסים שבונים סוכני AI משתמשים בהם ב-60% מהעבודה, אבל מעבירים להם לגמרי לכל היותר חמישית ממנה. מה זה מלמד על תוכנות ו-AI להכנת כתב כמויות, ואיך אנחנו מחלקים את העבודה בין סוכנים לכמאים.",
        ["מהנדסי Anthropic משתמשים ב-AI בכ-60% מהעבודה, אבל מעבירים לו לגמרי רק 0–20% מהמשימות.", "הם מעבירים את מה שקל לבדוק, ושומרים את מה שדורש שיקול דעת.", "בכתב כמויות: הסוכנים סופרים ומודדים; הכמאי מחליט מה נכנס, מנסח ובודק כל סעיף."],
        [("question", "מה מחפשים"), ("research", "מה גילה המחקר"), ("cases", "מחוץ לתוכנה"), ("split", "סוכנים מול כמאי"), ("team", "צוות של סוכנים"), ("oversight", "פיקוח"), ("software", "לקנות תוכנה?"), ("takeaways", "בשורה התחתונה"), ("refs", "מקורות")],
        body, [("he/", "Ladder"), ("he/guides/", "מדריכים"), (P, "תוכנה להכנת כתב כמויות")],
        [("he/approach/", "איך אנחנו עובדים", "איך אנחנו עובדים עם AI"), ("he/boq/", "השירות", "הכנת כתב כמויות למכרז")],
        FAQ, 'נסו את זה <span class="accent">במכרז הבא.</span>', "שלחו קישור לתוכניות, למפרט ולמסמכי העדכון, ואת מועד המכרז. נחזור עם היקף, שכר טרחה ומועד מסירה.")
