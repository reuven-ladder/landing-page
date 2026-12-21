// Home "How we work": AI agents as coloured cursors on one drawing sheet, the estimator's cursor
// approving or changing each line in the side panel. Plays on its own while on screen, loops.
(function () {
  var crew = document.querySelector('.crew');
  if (!crew) return;
  var svg = crew.querySelector('.cr-sheet svg');
  var cur = {};
  crew.querySelectorAll('.cr-cur').forEach(function (c) { cur[c.dataset.who] = c; });
  var rows = {};
  crew.querySelectorAll('.cr-row').forEach(function (r) { rows[r.dataset.row] = r; });
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var inView = false, running = false, gen = 0;

  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function box() { return crew.getBoundingClientRect(); }
  function sp(x, y) { // drawing coordinates -> px inside .crew
    var p = svg.createSVGPoint(); p.x = x; p.y = y;
    var q = p.matrixTransform(svg.getScreenCTM()), b = box();
    return [q.x - b.left, q.y - b.top];
  }
  function el(e) { var r = e.getBoundingClientRect(), b = box(); return [r.left - b.left + r.width / 2, r.top - b.top + r.height / 2]; }
  function place(c, xy, ms) {
    c.style.transition = 'transform ' + (ms || 0) + 'ms cubic-bezier(.45,.05,.3,1), opacity .4s';
    c.style.transform = 'translate(' + xy[0] + 'px,' + xy[1] + 'px)';
    return wait(ms || 0);
  }
  function state(r, s) { rows[r].dataset.state = s; }
  function on(cls) { crew.classList.add(cls); }

  function reset() {
    crew.className = 'crew';
    rows[1].dataset.state = ''; rows[2].dataset.state = '';
    var b = box();
    place(cur.t, sp(60, 340)); place(cur.n, sp(130, 340)); place(cur.q, sp(200, 340));
    place(cur.e, [b.width - 70, b.height - 70]);
  }

  function finalState() {
    ['measured', 'dims', 'noted', 'chk1', 'chk2', 'ok'].forEach(on);
    state(1, 'approved'); state(2, 'changed');
  }

  async function play(g) {
    var alive = function () { return g === gen && inView; };
    reset(); await wait(600); if (!alive()) return;
    // takeoff agent measures the exterior walls
    await place(cur.t, sp(40, 40), 800); if (!alive()) return;
    state(1, 'measuring'); on('measuring');
    await place(cur.t, sp(480, 40), 1300); on('m1');
    await place(cur.t, sp(480, 330), 1000); on('measured'); on('dims'); if (!alive()) return;
    // notes agent flags the door while the QA agent re-measures
    await Promise.all([
      (async function () { await place(cur.n, sp(140, 300), 1100); on('noted'); state(2, 'noted'); })(),
      (async function () { await wait(300); place(cur.t, sp(330, 160), 900);
        await place(cur.q, sp(190, 40), 1200); on('chk1');
        await place(cur.q, sp(480, 210), 900); on('chk2'); state(1, 'checked'); })()
    ]);
    if (!alive()) return;
    place(cur.n, sp(330, 300), 900); place(cur.q, sp(420, 120), 900);
    // estimator approves the walls and changes the door to an allowance
    await place(cur.e, el(rows[1].querySelector('button')), 1000); if (!alive()) return;
    cur.e.classList.add('click'); await wait(250); cur.e.classList.remove('click');
    state(1, 'approved'); on('ok'); await wait(700);
    await place(cur.e, el(rows[2].querySelector('button')), 700); if (!alive()) return;
    cur.e.classList.add('click'); await wait(250); cur.e.classList.remove('click');
    state(2, 'changed'); on('changed');
    await wait(3200); if (!alive()) return;
    on('fade'); await wait(600);
  }

  async function loop() {
    if (running) return; running = true;
    var g = ++gen;
    while (g === gen && inView) await play(g);
    running = false;
  }

  if (reduce || !('IntersectionObserver' in window)) { reset(); finalState(); return; }
  reset();
  new IntersectionObserver(function (en) {
    inView = en[0].isIntersecting;
    if (inView) loop(); else gen++;
  }, { threshold: 0.4 }).observe(crew);
  addEventListener('resize', function () { if (!inView) reset(); });
})();
