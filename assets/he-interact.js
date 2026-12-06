/* Interactive pieces on the Hebrew service and guide pages. Each one works as plain content without JS. */
(function () {
  document.documentElement.classList.add('js');

  /* 1. Tender-readiness checklist */
  var ck = document.querySelector('[data-ck]');
  if (ck) {
    var boxes = Array.prototype.slice.call(ck.querySelectorAll('input[type="checkbox"]'));
    var meter = ck.querySelector('.meter i');
    var score = ck.querySelector('.ck-score');
    var verdict = ck.querySelector('.ck-verdict');
    var missing = ck.querySelector('.ck-missing');
    var copyBtn = ck.querySelector('[data-copy]');
    var copied = ck.querySelector('.ck-copied');
    var KEY = 'ladder-ck-v1';
    try { var saved = JSON.parse(localStorage.getItem(KEY) || '[]'); boxes.forEach(function (b) { b.checked = saved.indexOf(b.value) > -1; }); } catch (e) {}

    function update() {
      var req = boxes.filter(function (b) { return b.dataset.req === '1'; });
      var reqOn = req.filter(function (b) { return b.checked; }).length;
      var on = boxes.filter(function (b) { return b.checked; }).length;
      var pct = Math.round(on / boxes.length * 100);
      meter.style.width = pct + '%';
      meter.style.background = reqOn === req.length ? 'var(--green)' : 'var(--blue)';
      score.textContent = on + ' מתוך ' + boxes.length + ' פריטים · ' + reqOn + ' מתוך ' + req.length + ' חובה';
      verdict.className = 'ck-verdict ' + (reqOn === req.length ? 'ok' : reqOn >= req.length - 2 ? 'mid' : '');
      verdict.textContent = reqOn === req.length
        ? 'יש מספיק חומר כדי לתמחר את העבודה ולקבוע מועד מסירה. מה שחסר עוד יירשם כהנחה או כשאלת הבהרה.'
        : reqOn >= req.length - 2
          ? 'כמעט שם. אפשר להתחיל, אבל הפריטים החסרים יהפכו להנחות בכתב או ידחו את המסירה.'
          : 'עוד חסרים פריטי חובה. כדאי להשלים אותם לפני שמזמינים כתב כמויות, או לבקש קודם אומדן לפי שלב התכנון.';
      missing.innerHTML = '';
      boxes.filter(function (b) { return !b.checked; }).forEach(function (b) {
        var li = document.createElement('li');
        li.textContent = b.dataset.label + (b.dataset.req === '1' ? ' (חובה)' : '');
        missing.appendChild(li);
      });
      try { localStorage.setItem(KEY, JSON.stringify(boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.value; }))); } catch (e) {}
    }
    boxes.forEach(function (b) { b.addEventListener('change', update); });
    update();

    if (copyBtn) copyBtn.addEventListener('click', function () {
      var lines = ['מה חסר לפני הכנת כתב הכמויות:'];
      boxes.filter(function (b) { return !b.checked; }).forEach(function (b) { lines.push('- ' + b.dataset.label + (b.dataset.req === '1' ? ' (חובה)' : '') + ': ' + b.dataset.why); });
      if (lines.length === 1) lines = ['כל החומר להכנת כתב הכמויות מוכן.'];
      lines.push('', 'הרשימה המלאה: ' + location.href.split('#')[0]);
      var text = lines.join('\n');
      var done = function () { copied.textContent = 'הרשימה הועתקה. אפשר להדביק במייל ליועצים.'; };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () { copied.textContent = 'לא הצלחנו להעתיק.'; });
      if (window.gtag) window.gtag('event', 'checklist_copy', { missing: boxes.filter(function (b) { return !b.checked; }).length });
    });
  }

  /* 2. Segmented toggles: [data-seg="target-id"] buttons with data-val, toggles class on target */
  document.querySelectorAll('[data-seg]').forEach(function (seg) {
    var target = document.getElementById(seg.dataset.seg);
    var btns = seg.querySelectorAll('button');
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        target.classList.toggle(seg.dataset.cls, b.dataset.val === '1');
        target.querySelectorAll('[data-a][data-b]').forEach(function (c) { c.textContent = b.dataset.val === '1' ? c.dataset.b : c.dataset.a; });
        target.querySelectorAll('[data-rank-a][data-rank-b]').forEach(function (c) {
          var r = b.dataset.val === '1' ? c.dataset.rankB : c.dataset.rankA;
          c.textContent = r; c.classList.toggle('first', r === '1');
        });
        if (window.gtag) window.gtag('event', 'demo_toggle', { demo: seg.dataset.seg, val: b.dataset.val });
      });
    });
  });

  /* 3. Tabs: [role=tablist] buttons with aria-controls */
  document.querySelectorAll('[role="tablist"]').forEach(function (tl) {
    var tabs = tl.querySelectorAll('[role="tab"]');
    function sel(t) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', on ? 'true' : 'false');
        x.tabIndex = on ? 0 : -1;
        var p = document.getElementById(x.getAttribute('aria-controls'));
        if (p) p.hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { sel(t); });
      t.addEventListener('keydown', function (e) {
        var n = e.key === 'ArrowLeft' ? i + 1 : e.key === 'ArrowRight' ? i - 1 : null; // RTL
        if (n !== null && tabs[n]) { e.preventDefault(); tabs[n].focus(); sel(tabs[n]); }
      });
    });
    sel(tabs[0]);
  });
})();
