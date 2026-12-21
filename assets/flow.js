// Animated drawing (rebar page and every service page): drawing -> takeoff -> estimate / BOQ -> bids.
// Plays on its own while on screen, one stage every few seconds; the buttons jump to a stage.
// data-stages="0,1" on the figure limits it to those stages and hides the other buttons.
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.flow-art').forEach((panel) => {
    const buttons = Array.from(panel.querySelectorAll('[data-show]'));
    const stages = (panel.dataset.stages || buttons.map((b) => b.dataset.show).join(',')).split(',').map(Number);
    buttons.forEach((b) => { if (!stages.includes(Number(b.dataset.show))) b.hidden = true; });
    let cur = stages.indexOf(Number(panel.dataset.step));
    if (cur < 0) cur = 0;
    function show(i) {
      cur = i;
      const st = stages[i];
      panel.dataset.step = String(st);
      buttons.forEach((b) => b.setAttribute('aria-pressed', String(Number(b.dataset.show) === st)));
    }
    show(cur);
    let timer = null, inView = false;
    function run() {
      clearInterval(timer); timer = null;
      if (!reduce && inView && stages.length > 1) timer = setInterval(() => show((cur + 1) % stages.length), 3400);
    }
    buttons.forEach((b) => b.addEventListener('click', () => { show(stages.indexOf(Number(b.dataset.show))); run(); }));
    if ('IntersectionObserver' in window) {
      new IntersectionObserver((en) => { inView = en[0].isIntersecting; run(); }, { threshold: 0.4 }).observe(panel);
    }
  });
})();
