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
        if (box) { box.classList.add('sent'); var h = box.querySelector('.ok h3'); if (h) h.focus(); }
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

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
