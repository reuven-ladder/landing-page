# -*- coding: utf-8 -*-
"""/he/approach/: Hebrew version of /approach/ (how Ladder's quantity surveyors work with its AI agents).
Built from the English page so the sketches and layout stay in step."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_gen import header, footer, REPO, SITE

src = (REPO / "approach/index.html").read_text()
P = "he/approach/"

T = [
    # head
    ('<html lang="en">', '<html lang="he" dir="rtl">'),
    ('<title>Why Ladder — Ladder</title>', '<title>איך אנחנו עובדים עם AI | Ladder, משרד כמאות</title>'),
    ('<meta name="description" content="An estimating department that reads to the last page: cost professionals working with AI agents we built, delivering reviewed takeoffs and estimates." />',
     '<meta name="description" content="משרד כמאות שקורא עד העמוד האחרון: כמאים שעובדים עם סוכני AI שפיתחנו, ומוסרים כתבי כמויות ואומדנים שנבדקו. כל כמות עם מקור, כל החלטה של איש מקצוע." />'),
    ('<link rel="canonical" href="https://getladder.ai/approach/" />',
     '<link rel="canonical" href="https://getladder.ai/he/approach/" />\n  <link rel="alternate" hreflang="en" href="https://getladder.ai/approach/" />\n  <link rel="alternate" hreflang="he" href="https://getladder.ai/he/approach/" />\n  <link rel="alternate" hreflang="x-default" href="https://getladder.ai/approach/" />'),
    ('<meta property="og:title" content="Why Ladder — Ladder" />', '<meta property="og:title" content="איך אנחנו עובדים עם AI | Ladder" />\n  <meta property="og:locale" content="he_IL" />'),
    ('<meta property="og:description" content="An estimating department that reads to the last page: cost professionals working with AI agents we built, delivering reviewed takeoffs and estimates." />',
     '<meta property="og:description" content="כמאים שעובדים עם סוכני AI שפיתחנו: כל גיליון נקרא, כל כמות עם מקור, כל החלטה של איש מקצוע." />'),
    ('<meta property="og:url" content="https://getladder.ai/approach/" />', '<meta property="og:url" content="https://getladder.ai/he/approach/" />'),
    ('href="../assets/', 'href="../../assets/'), ('src="../assets/', 'src="../../assets/'),
    ('family=Wix+Madefor+Text:wght@400;500;600;700&', 'family=Wix+Madefor+Text:wght@400;500;600;700&family=Heebo:wght@400;500;600;700&'),
    ('<link rel="stylesheet" href="../../assets/sketch.css?v=6" />',
     '<link rel="stylesheet" href="../../assets/sketch.css?v=6" />\n  <link rel="stylesheet" href="../../assets/rtl.css?v=8" />\n  <link rel="stylesheet" href="../../assets/sketch-rtl.css?v=1" />'),
    # hero
    ('<p class="sk-kick">Why Ladder</p>\n      <h1>An estimating department<br><span class="accent">that reads to the last page.</span></h1>',
     '<p class="sk-kick">איך אנחנו עובדים</p>\n      <h1>משרד כמאות<br><span class="accent">שקורא עד העמוד האחרון.</span></h1>'),
    ('Cost professionals working with AI agents we built, delivering reviewed takeoffs and estimates.', 'כמאים שעובדים עם סוכני AI שפיתחנו, ומוסרים כתבי כמויות ואומדנים שנבדקו לפני המסירה.'),
    ('Meet the department <span aria-hidden="true">↓</span>', 'הכירו את הצוות <span aria-hidden="true">↓</span>'),
    ('aria-label="A sketched cost professional at a desk, reviewing a specification and an estimate"', 'aria-label="סקיצה של כמאית ליד שולחן, בודקת מפרט וכתב כמויות"'),
    ('Every sheet read.<br>Every number checked.', 'כל גיליון נקרא.<br>כל מספר נבדק.'),
    # problem
    ('<p class="sk-kick">Bid week</p>\n      <h2>1,186 pages. Four addenda.<br><span class="accent">One estimator.</span></h2>',
     '<p class="sk-kick">שבוע לפני מכרז</p>\n      <h2>1,186 עמודים. ארבעה תיקונים.<br><span class="accent">כמאי אחד.</span></h2>'),
    ('<p>Bid day is Friday. The RFI cutoff was Tuesday. Addendum 4 just arrived.</p>', '<p>ההגשה ביום שישי. המועד לשאלות הבהרה עבר ביום שלישי. תיקון מספר 4 הגיע עכשיו.</p>'),
    ('<p>Nobody reads all of it in time. So assumptions go into the bid, and the low number often wins because something was missed.</p>',
     '<p>אף אחד לא מספיק לקרוא הכול. אז נכנסות הנחות לכתב, וההצעה הזולה זוכה לא פעם רק כי משהו לא נכנס.</p>'),
    ('aria-label="Drawings and a 1,186-page specification that refer to each other, and addendum 4 arriving after the RFI cutoff"', 'aria-label="תוכניות ומפרט של 1,186 עמודים שמפנים זה לזה, ותיקון 4 שמגיע אחרי המועד לשאלות"'),
    ('“You’re low by 14%.”<br><span class="unresolved">Good news, or a missed scope?</span>', '״אתם נמוכים ב-14%.״<br><span class="unresolved">חדשות טובות, או סעיף שנשכח?</span>'),
    # compare
    ('<p class="sk-kick">What you actually get</p>\n      <h2>A tool helps you measure.<br><span class="accent">We deliver the estimate.</span></h2>',
     '<p class="sk-kick">מה מקבלים בפועל</p>\n      <h2>תוכנה עוזרת למדוד.<br><span class="accent">אנחנו מוסרים את הכתב.</span></h2>'),
    ('<p class="sk-opt-k">Takeoff software</p><p class="sk-opt-b">Faster measuring. Your team still reads the set, prices the work and checks it.</p><p class="hand">You run it.</p>',
     '<p class="sk-opt-k">תוכנת מדידה</p><p class="sk-opt-b">מודדים מהר יותר. הצוות שלכם עדיין קורא את הסט, מתמחר ובודק.</p><p class="hand">אתם מפעילים.</p>'),
    ('<p class="sk-opt-k">Takeoff service</p><p class="sk-opt-b">Quantities delivered. Pricing, open questions and review usually stay with you.</p><p class="hand">You check it.</p>',
     '<p class="sk-opt-k">שירות חישוב כמויות</p><p class="sk-opt-b">מקבלים כמויות. תמחור, שאלות פתוחות ובדיקה נשארים בדרך כלל אצלכם.</p><p class="hand">אתם בודקים.</p>'),
    ('<p class="sk-opt-k">Ladder</p><p class="sk-opt-b">Quantities, pricing, open questions for your RFIs and a reviewed estimate. Plus people who answer when you call.</p><p class="hand">We deliver it.</p>',
     '<p class="sk-opt-k">Ladder</p><p class="sk-opt-b">כמויות, תמחור, שאלות הבהרה מוכנות וכתב שנבדק. ואנשים שעונים כשמתקשרים.</p><p class="hand">אנחנו מוסרים.</p>'),
    # team
    ('<p class="sk-kick">Meet the department</p>\n      <h2>Dozens of agents. Every sheet.<br><span class="accent">People make the calls.</span></h2>',
     '<p class="sk-kick">הכירו את הצוות</p>\n      <h2>עשרות סוכנים. כל גיליון.<br><span class="accent">אנשים מחליטים.</span></h2>'),
    ('<p>We run dozens of specialist agents. Each one reads its part of the set, all of it, and shows where every finding came from. Our cost professionals direct them, price the work and decide what goes into your estimate. Meet five of them.</p>',
     '<p>אנחנו מפעילים עשרות סוכני AI מתמחים. כל אחד קורא את החלק שלו בסט, את כולו, ומראה מאיפה הגיע כל ממצא. הכמאים שלנו מכוונים אותם, מתמחרים ומחליטים מה נכנס לכתב שלכם. הנה חמישה מהם.</p>'),
    ('<h3>Omri Admon</h3><p class="sk-role">CEO</p><p>Runs your project with you: scope, schedule and delivery.</p>', '<h3>עומרי אדמון</h3><p class="sk-role">מנכ״ל</p><p>מנהל איתכם את הפרויקט: היקף, לוח זמנים ומסירה.</p>'),
    ('<h3>Your cost professional</h3><p class="sk-role">Leads the estimate</p><p>Directs the agents, challenges what they find, prices the work and makes every call. Reviews the estimate before it reaches you.</p><p class="hand">Named in your proposal.</p>',
     '<h3>הכמאי/ת שלכם</h3><p class="sk-role">מוביל/ה את הכתב</p><p>מכוון/ת את הסוכנים, מאתגר/ת את מה שהם מוצאים, מתמחר/ת ומכריע/ה בכל שאלה. בודק/ת את הכתב לפני שהוא מגיע אליכם.</p><p class="hand">השם מופיע בהצעה.</p>'),
    ('<h3>Reuven Amar</h3><p class="sk-role">CTO</p><p>Leads the team that builds and trains the agents.</p>', '<h3>ראובן עמר</h3><p class="sk-role">CTO</p><p>מוביל את הצוות שבונה ומאמן את הסוכנים.</p>'),
    ('<h3 class="hand">Dora</h3><p class="sk-role">Openings agent</p><p>Reads Division 08 and every door schedule. Counts hardware sets and checks them against the plans and fire ratings.</p><p class="sk-trait">Flags every mismatch, with both sources.</p>',
     '<h3 class="hand">דורה</h3><p class="sk-role">סוכנת פתחים</p><p>קוראת את רשימות הדלתות, החלונות והאלומיניום. סופרת פרזול ובודקת מול התוכניות ודרישות האש.</p><p class="sk-trait">מסמנת כל אי-התאמה, עם שני המקורות.</p>'),
    ('<h3 class="hand">Stella</h3><p class="sk-role">Structure agent</p><p>Reads the structural set: foundations, frames, slabs and their schedules, cross-checked with the general notes.</p><p class="sk-trait">Shows the math, sheet by sheet.</p>',
     '<h3 class="hand">סטלה</h3><p class="sk-role">סוכנת שלד</p><p>קוראת את תוכניות הקונסטרוקציה: יסודות, עמודים, קירות ותקרות, ומצליבה עם ההערות הכלליות.</p><p class="sk-trait">מראה את החישוב, גיליון אחרי גיליון.</p>'),
    ('<h3 class="hand">Pipa</h3><p class="sk-role">MEP agent</p><p>Reads mechanical, electrical and plumbing drawings and schedules. Counts equipment and fixtures, measures runs.</p><p class="sk-trait">Notices when RTU-3 changes size.</p>',
     '<h3 class="hand">פיפה</h3><p class="sk-role">סוכנת מערכות</p><p>קוראת תוכניות אינסטלציה, חשמל ומיזוג. סופרת ציוד וכלים סניטריים, ומודדת קווים.</p><p class="sk-trait">שמה לב כשיחידת מיזוג משנה גודל.</p>'),
    ('<h3 class="hand">Addie</h3><p class="sk-role">Addenda agent</p><p>Compares every addendum and revision with the set before it, and tells the others what changed.</p><p class="sk-trait">Reads addendum 4 as carefully as addendum 1.</p>',
     '<h3 class="hand">אדי</h3><p class="sk-role">סוכן מהדורות</p><p>משווה כל מהדורה ותיקון לסט שלפניו, ומעדכן את כולם מה השתנה.</p><p class="sk-trait">קורא את תיקון 4 בדיוק כמו את תיקון 1.</p>'),
    ('<h3 class="hand">Page</h3><p class="sk-role">Coverage agent</p><p>Keeps the list: every sheet and spec section read, used, or set aside with a reason.</p><p class="sk-trait">Unread: 0.</p>',
     '<h3 class="hand">פייג׳</h3><p class="sk-role">סוכן כיסוי</p><p>מחזיק את הרשימה: כל גיליון וכל פרק מפרט שנקרא, נוצל או הוצא, עם סיבה.</p><p class="sk-trait">לא נקראו: 0.</p>'),
    ('+ dozens more, from concrete and roofing to finishes and sitework.', '+ עוד עשרות, מבטון ואיטום ועד גמר ופיתוח.'),
    ('<b>All of them:</b> don’t get tired on page 900. Don’t reuse last job’s rate without asking. Never make the final call.', '<b>כולם:</b> לא מתעייפים בעמוד 900. לא לוקחים מחיר מהפרויקט הקודם בלי לשאול. אף פעם לא מחליטים לבד.'),
    ('The agents report to people. Never the other way round.', 'הסוכנים עובדים בשביל האנשים. אף פעם לא להפך.'),
    # finding
    ('<p class="sk-kick">One Tuesday in bid week</p>\n      <h2>What reading to the last page<br><span class="accent">looks like.</span></h2>',
     '<p class="sk-kick">יום שלישי אחד לפני מכרז</p>\n      <h2>ככה נראית קריאה<br><span class="accent">עד העמוד האחרון.</span></h2>'),
    ('<p><b>1</b> The spec, page 412: hardware set 4 includes a closer.</p>', '<p><b>1</b> המפרט, עמוד 412: סט פרזול 4 כולל מחזיר שמן.</p>'),
    ('<p><b>2</b> The door schedule leaves it out. Dora flags it, with both sources.</p>', '<p><b>2</b> ברשימת הדלתות הוא חסר. דורה מסמנת, עם שני המקורות.</p>'),
    ('<p><b>3</b> The cost professional asks the question that settles it.</p>', '<p><b>3</b> הכמאית שואלת את השאלה שמכריעה.</p>'),
    ('<p><b>4</b> 8 rated doors: closers priced. 4 unclear: RFI #9 goes out.</p>', '<p><b>4</b> 8 דלתות אש: מחזירי שמן נכנסים לכתב. 4 לא ברורות: יוצאת שאלת הבהרה 9.</p>'),
    ('aria-label="Specification section 08 71 00 lists a closer in hardware set 4"', 'aria-label="סעיף במפרט שמפרט מחזיר שמן בסט פרזול 4"'),
    ('aria-label="The door schedule shows no closer for set 4, and Dora flags the conflict"', 'aria-label="ברשימת הדלתות אין מחזיר שמן לסט 4, ודורה מסמנת את הסתירה"'),
    ('aria-label="The cost professional asks which set 4 doors are fire-rated"', 'aria-label="הכמאית שואלת אילו דלתות בסט 4 הן דלתות אש"'),
    ('aria-label="Closers on set 4 go from 0 to 8 in the estimate, and RFI 9 covers the other 4 doors"', 'aria-label="מחזירי השמן בסט 4 עולים מ-0 ל-8 בכתב, ושאלת הבהרה 9 מכסה את 4 הדלתות האחרות"'),
    ('<p class="sk-strip-note">Illustrative example.</p>', '<p class="sk-strip-note">דוגמה להמחשה.</p>'),
    # check
    ('<p class="sk-kick">Every number, traceable</p>\n      <h2>Don’t trust us.<br><span class="accent">Check us.</span></h2>',
     '<p class="sk-kick">כל מספר, עם מקור</p>\n      <h2>אל תסמכו עלינו.<br><span class="accent">תבדקו אותנו.</span></h2>'),
    ('<p>Accuracy is the first thing contractors ask about AI, and it should be.</p>', '<p>דיוק הוא הדבר הראשון ששואלים על AI, וזה בצדק.</p>'),
    ('<p>So every quantity points to the sheet it came from, every assumption is written down, and a cost professional reviews the estimate before it reaches you.</p>',
     '<p>לכן כל כמות מפנה לגיליון שממנו הגיעה, כל הנחה כתובה, וכמאי/ת בודק/ת את הכתב לפני שהוא מגיע אליכם.</p>'),
    ('<p class="sk-sheet-k">Estimate · Rev 2 <span class="hand">tap a line ↓</span></p>', '<p class="sk-sheet-k">כתב כמויות · מהדורה 2 <span class="hand">לחצו על שורה ↓</span></p>'),
    ('<span class="c">08 71 00</span><span class="d">Door hardware sets</span><span class="q">146 EA</span></summary><dl><dt>Basis</dt><dd>Counted from the door schedule; set rate by hardware type.</dd><dt>Source</dt><dd>A-601 · Spec 08 71 00 §2.4</dd><dt>Reviewed</dt><dd>Cost professional, Ladder</dd>',
     '<span class="c">06.03.0010</span><span class="d">סטים לפרזול דלתות</span><span class="q">146 יח׳</span></summary><dl><dt>בסיס</dt><dd>נספר מרשימת הדלתות; מחיר לסט לפי סוג.</dd><dt>מקור</dt><dd>A-601 · מפרט 06</dd><dt>נבדק</dt><dd>כמאי/ת, Ladder</dd>'),
    ('<span class="c">08 71 00</span><span class="d">Closers · set 4</span><span class="q">8 EA</span></summary><dl><dt>Basis</dt><dd>Closers on the 8 fire-rated set 4 doors, per spec and life-safety plan.</dd><dt>Source</dt><dd>Spec 08 71 00 · A-601 · G-101</dd><dt>Open</dt><dd class="rfi">RFI #9 · closers on the other 4 set 4 doors</dd>',
     '<span class="c">06.03.0020</span><span class="d">מחזירי שמן · סט 4</span><span class="q">8 יח׳</span></summary><dl><dt>בסיס</dt><dd>מחזירי שמן ב-8 דלתות האש של סט 4, לפי המפרט ותוכנית הבטיחות.</dd><dt>מקור</dt><dd>מפרט 06 · A-601 · G-101</dd><dt>פתוח</dt><dd class="rfi">שאלת הבהרה 9 · 4 הדלתות האחרות בסט 4</dd>'),
    ('<span class="c">07 54 23</span><span class="d">TPO roofing</span><span class="q">18,400 SF</span></summary><dl><dt>Basis</dt><dd>Roof plan area plus parapet turn-ups.</dd><dt>Source</dt><dd>A-501, reissued in addendum 4 · re-measured after Addie’s compare</dd><dt>Reviewed</dt><dd>Cost professional, Ladder</dd>',
     '<span class="c">05.04.0010</span><span class="d">איטום גג</span><span class="q">1,710 מ״ר</span></summary><dl><dt>בסיס</dt><dd>שטח הגג לפי התוכנית, כולל הגבהות במעקות.</dd><dt>מקור</dt><dd>A-501, שהוחלף בתיקון 4 · נמדד מחדש אחרי ההשוואה של אדי</dd><dt>נבדק</dt><dd>כמאי/ת, Ladder</dd>'),
    ('<span class="c">22 14 26</span><span class="d">Roof drains</span><span class="q">Allowance</span></summary><dl><dt>Basis</dt><dd>Drain count unclear on the plumbing roof plan.</dd><dt>Source</dt><dd>P-501</dd><dt>Open</dt><dd class="rfi">Allowance, listed in the assumption log</dd>',
     '<span class="c">07.05.0030</span><span class="d">מרזבים בגג</span><span class="q">קומפלט</span></summary><dl><dt>בסיס</dt><dd>מספר המרזבים לא ברור בתוכנית הניקוז של הגג.</dd><dt>מקור</dt><dd>P-501</dd><dt>פתוח</dt><dd class="rfi">סעיף קומפלט, רשום ברשימת ההנחות</dd>'),
    ('<p class="sk-sheet-note">Illustrative lines.</p>', '<p class="sk-sheet-note">שורות להמחשה.</p>'),
    # memory
    ('<p class="sk-kick">What carries forward</p>\n      <h2>Your best estimator’s memory,<br><span class="accent">written down.</span></h2>',
     '<p class="sk-kick">מה נשאר לפרויקט הבא</p>\n      <h2>הזיכרון של הכמאי הכי טוב שלכם,<br><span class="accent">כתוב.</span></h2>'),
    ('<p>Every question, decision and assumption is logged with its source. And every project leaves a new check behind for the next one.</p>', '<p>כל שאלה, החלטה והנחה נרשמות עם המקור שלהן. וכל פרויקט משאיר בדיקה חדשה לפרויקט הבא.</p>'),
    ('<p class="sk-em">When someone retires, the checks stay.</p>', '<p class="sk-em">כשמישהו פורש, הבדיקות נשארות.</p>'),
    ('aria-label="A checklist of cross-checks run on every new set, with one check added from the last project"', 'aria-label="רשימת בדיקות שרצות על כל סט חדש, עם בדיקה אחת שנוספה מהפרויקט הקודם"'),
    ('Last project’s lesson,<br>this project’s check.', 'הלקח מהפרויקט הקודם,<br>הבדיקה בפרויקט הזה.'),
    # example
    ('<p class="sk-kick">After bid day</p>\n      <h2>“What if we<br><span class="accent">change this?”</span></h2>', '<p class="sk-kick">אחרי המכרז</p>\n      <h2>״ומה אם<br><span class="accent">נשנה את זה?״</span></h2>'),
    ('<p>The layout changes. We revisit the affected quantities and pricing, explain the cost impact and flag what still needs a decision.</p>', '<p>התכנון משתנה. אנחנו חוזרים לכמויות ולמחירים שהושפעו, מסבירים מה זה עושה לעלות, ומסמנים מה עוד מחכה להחלטה.</p>'),
    ('<p class="sk-note">The scope and delivery date of each update are agreed with you.</p>', '<p class="sk-note">ההיקף ומועד המסירה של כל עדכון מסוכמים איתכם.</p>'),
    ('aria-label="The same sketched building with the revised area highlighted, showing the scope that is checked again"', 'aria-label="אותו בניין, עם האזור שהשתנה מסומן, וההיקף שנבדק מחדש"'),
    ('<span class="hand">What changed?</span> <span class="hand unresolved">What does it mean for cost?</span>', '<span class="hand">מה השתנה?</span> <span class="hand unresolved">מה זה עושה לעלות?</span>'),
    # close
    ('<p class="sk-kick">Why Ladder</p>\n    <h2>Send us your next bid.<br><span class="accent">We’ll read every page of it.</span></h2>', '<p class="sk-kick">למה Ladder</p>\n    <h2>שלחו לנו את המכרז הבא.<br><span class="accent">נקרא כל עמוד בו.</span></h2>'),
    ('<p>Bring the set, the deadline and the questions. Our cost professionals and their agents will do the rest, and show you the work.</p>', '<p>תביאו את הסט, את מועד ההגשה ואת השאלות. הכמאים שלנו והסוכנים שלהם יעשו את השאר, ויראו לכם את העבודה.</p>'),
    ('<a class="btn btn-dark btn-lg" href="../#start">Get a quote <span class="arr">→</span></a>\n      <a class="btn btn-outline btn-lg" href="../sample/">See a sample estimate</a>',
     '<a class="btn btn-dark btn-lg" href="../boq/#start">לקבלת הצעת מחיר <span class="arr">←</span></a>\n      <a class="btn btn-outline btn-lg" href="../sample/">כתב כמויות לדוגמה</a>'),
    ('<p class="sk-contact">You can also email <a href="mailto:office@getladder.ai">office@getladder.ai</a> or call <a href="tel:+18455700597" dir="ltr">+1 (845) 570-0597</a>.</p>',
     '<p class="sk-contact">אפשר גם לכתוב ל-<a href="mailto:office@getladder.ai">office@getladder.ai</a> או להתקשר ל-<a href="tel:+972524732842" dir="ltr">+972-52-473-2842</a>.</p>'),
    ('src="../../assets/sketch/rough.js"', 'src="../../assets/sketch/rough.js"'),
    ('<script src="../../assets/site.js?v=2"></script>', '<script src="../../assets/site.js?v=3"></script>'),
]
s = src
for en, he in T:
    if en not in s:
        raise SystemExit("missing: " + en[:80])
    s = s.replace(en, he)
s = re.sub(r'<div class="sk-used">.*?</div></div>', '', s, flags=re.S)  # US client logos stay on the English page
s = re.sub(r'<header class="site-header">.*?</header>', lambda m: header(P, "../boq/#start"), s, flags=re.S)
if '<footer class="site-footer">' in s:
    s = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer(P), s, flags=re.S)
else:
    s = s.replace("</main>\n", "</main>\n\n" + footer(P) + "\n", 1)
out = REPO / P / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(s)
print("wrote", out)
