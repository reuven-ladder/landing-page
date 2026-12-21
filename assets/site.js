// FAQ accordion: runs on its own so an error elsewhere can't stop it
(function () {
  function run() {
    var groups = [];
    document.querySelectorAll('details').forEach(function (d) {
      if (groups.indexOf(d.parentNode) < 0) groups.push(d.parentNode);
    });
    groups.forEach(function (g) {
      var items = Array.prototype.filter.call(g.children, function (c) { return c.tagName === 'DETAILS'; });
      if (items.length < 2) return;
      var open = items.filter(function (d) { return d.open; });
      if (!open.length) items[0].open = true;
      else open.slice(1).forEach(function (d) { d.open = false; });
      items.forEach(function (d) {
        d.addEventListener('toggle', function () {
          if (d.open) items.forEach(function (o) { if (o !== d) o.open = false; });
        });
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
(function () {
  // Sticky header state
  var header = document.querySelector('.site-header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile nav
  var burger = document.getElementById('burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    var setOpen = function (open) {
      nav.classList.toggle('open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
    burger.addEventListener('click', function () {
      var open = !nav.classList.contains('open');
      setOpen(open);
      if (open) { var first = nav.querySelector('a'); if (first) first.focus(); }
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); burger.focus(); }
    });
  }

  // Reveal on scroll
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add('in'); });
  }

  // Logo marquee: duplicate track for a seamless loop
  document.querySelectorAll('.marquee-track').forEach(function (t) {
    Array.prototype.slice.call(t.children).forEach(function (c) {
      var d = c.cloneNode(true); d.setAttribute('aria-hidden', 'true'); t.appendChild(d);
    });
  });

  // Forms -> Formspree
  document.querySelectorAll('form[data-formspree]').forEach(function (form) {
    var box = form.closest('.form');
    var submit = form.querySelector('button[type="submit"]');
    function sync() { if (submit) submit.disabled = false; }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var btn = form.querySelector('button[type="submit"]');
      var label = btn ? btn.innerHTML : '';
      if (btn) { btn.disabled = true; btn.textContent = document.documentElement.lang === 'he' ? 'בשליחה…' : 'Sending…'; }
      if (box) box.classList.remove('failed');
      fetch(form.getAttribute('data-formspree'), {
        method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' }
      }).then(function (r) {
        if (!r.ok) throw new Error('bad status');
        if (box) { box.classList.add('sent'); var h = box.querySelector('.ok .ok-title'); if (h) h.focus(); }
        if (window.gtag) {
          var g = function (n) { var el = form.querySelector('[name="' + n + '"]'); return el ? el.value : ''; };
          window.gtag('event', 'generate_lead', { form_id: form.id || 'form', need: g('need'), role: g('role'), project_type: g('project_type'), has_plans_link: g('plans_link') ? 'yes' : 'no', page_path: location.pathname });
        }
      }).catch(function () {
        if (box) box.classList.add('failed');
      }).then(function () {
        if (btn) { btn.innerHTML = label; sync(); }
      });
    });
  });

  document.querySelectorAll('.svt').forEach(function (t) {
    var hl = document.createElement('i'); hl.className = 'svt-hl'; hl.setAttribute('aria-hidden', 'true'); t.prepend(hl);
    var notes = t.querySelectorAll('.svt-notes li'), ph = t.querySelectorAll('.svt-ph span');
    var rtl = getComputedStyle(t).direction === 'rtl', cur = -1;
    function set(p) {
      if (p === cur) return; cur = p;
      t.classList.toggle('hov', p >= 0);
      if (p >= 0) t.style.setProperty('--c', p);
      var d = p < 0 ? -1 : (rtl ? 5 - p : p);
      notes.forEach(function (n, i) { n.classList.toggle('on', i === d); });
      ph.forEach(function (n, i) { n.classList.toggle('on', i === d); });
    }
    t.addEventListener('mousemove', function (e) {
      var r = t.getBoundingClientRect();
      set(Math.max(0, Math.min(5, Math.floor((e.clientX - r.left) / r.width * 6))));
    });
    t.addEventListener('mouseleave', function () { set(-1); });
  });

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

})();
