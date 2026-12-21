/* Design-stage drawing: follows the selected stage tab, and steps through the tabs on its own while in view. */
(function () {
  document.querySelectorAll('.dz-show').forEach(function (box) {
    var art = box.querySelector('.dz-art'), cap = box.querySelector('.dz-cap'), tabs = [].slice.call(box.querySelectorAll('[role="tab"]'));
    if (!art || !tabs.length) return;
    function cur() { for (var i = 0; i < tabs.length; i++) if (tabs[i].getAttribute('aria-selected') === 'true') return i; return 0; }
    function sync() { var i = cur(); art.setAttribute('data-step', i); if (cap) cap.textContent = tabs[i].textContent; }
    new MutationObserver(sync).observe(box, { attributes: true, subtree: true, attributeFilter: ['aria-selected'] });
    sync();
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var vis = false, t = null, auto = false;
    function tick() { if (vis) { auto = true; tabs[(cur() + 1) % tabs.length].click(); auto = false; } }
    function start() { clearInterval(t); t = setInterval(tick, 5000); }
    tabs.forEach(function (b) { b.addEventListener('click', function () { if (!auto) start(); }); });
    new IntersectionObserver(function (es) { vis = es[0].isIntersecting; }, { threshold: 0.4 }).observe(box);
    start();
  });
})();
