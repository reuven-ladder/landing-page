// Workflow: one project, three stages (documents → quantities → reviewed estimate).
// .wf-auto: plays on its own while on screen, one stage every few seconds; no scrolling needed.
// Clicking a step or tab jumps there; hovering pauses. Without .wf-auto it follows the scroll (old behaviour).
(function () {
  var wf = document.querySelector('.wf');
  if (!wf) return;
  var vis = wf.querySelector('.wf-vis');
  var steps = [].slice.call(wf.querySelectorAll('.wf-steps li'));
  var cur = 1;

  function set(n) {
    cur = +n;
    vis.setAttribute('data-stage', cur);
    steps.forEach(function (s) { s.classList.toggle('on', s.getAttribute('data-step') === String(cur)); });
  }
  set(1);

  var auto = wf.classList.contains('wf-auto');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var timer = null, inView = false, paused = false, DELAY = 3800;
  function tick() { set(cur % steps.length + 1); }
  function run() {
    clearInterval(timer); timer = null;
    if (auto && !reduce && inView && !paused) timer = setInterval(tick, DELAY);
  }

  wf.querySelectorAll('[data-go]').forEach(function (b) {
    b.addEventListener('click', function () { set(b.getAttribute('data-go')); run(); });
  });
  if (auto) {
    steps.forEach(function (s) {
      s.style.cursor = 'pointer';
      s.addEventListener('click', function () { set(s.getAttribute('data-step')); run(); });
    });
    wf.addEventListener('mouseenter', function () { paused = true; run(); });
    wf.addEventListener('mouseleave', function () { paused = false; run(); });
  }

  if ('IntersectionObserver' in window) {
    if (!auto) {
      var phone = matchMedia('(max-width:960px)').matches;
      var io = new IntersectionObserver(function (en) {
        en.forEach(function (e) { if (e.isIntersecting) set(e.target.getAttribute('data-step')); });
      }, { rootMargin: phone ? '-25% 0px -60% 0px' : '-45% 0px -45% 0px' });
      steps.forEach(function (s) { io.observe(s); });
    }
    // the scan line is an SVG animation that re-lays out every frame: run it (and the autoplay) only while on screen
    new IntersectionObserver(function (en) {
      inView = en[0].isIntersecting;
      vis.classList.toggle('in-view', inView);
      run();
    }, { threshold: 0.35 }).observe(vis);
  } else { vis.classList.add('in-view'); inView = true; run(); }
})();
