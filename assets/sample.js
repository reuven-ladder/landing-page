/* Hebrew BOQ sample: a row opens its evidence card in the side pane (desktop) or a bottom sheet (phones).
   Without JS the cards stay in the list below the table and the row links jump to them. */
(function () {
  var pane = document.getElementById('pane');
  var scrim = document.getElementById('scrim');
  if (!pane) return;
  var rows = document.querySelectorAll('.hboq tr[data-ev], .boq tr[data-ev]');
  var small = window.matchMedia('(max-width:1080px)');
  var current = null;

  function show(id, open) {
    var src = document.getElementById('ev-' + id);
    if (!src) return;
    var old = pane.querySelector('.ev');
    if (old) old.remove();
    var card = src.cloneNode(true);
    card.removeAttribute('id');
    pane.appendChild(card);
    pane.classList.add('has');
    rows.forEach(function (r) {
      var on = r.getAttribute('data-ev') === id;
      r.classList.toggle('on', on);
      var b = r.querySelector('.row-btn'); if (b) b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    current = id;
    if (open && small.matches) { pane.classList.add('open'); scrim.classList.add('open'); pane.scrollTop = 0; var c = pane.querySelector('.pane-close'); if (c) c.focus(); }
    if (window.gtag && open) window.gtag('event', 'sample_row_open', { row: id });
  }
  function close() { pane.classList.remove('open'); scrim.classList.remove('open'); }

  rows.forEach(function (r) {
    r.addEventListener('click', function (e) {
      e.preventDefault();
      show(r.getAttribute('data-ev'), true);
      if (history.replaceState) history.replaceState(null, '', '#ev-' + r.getAttribute('data-ev'));
    });
  });
  pane.querySelector('.pane-close').addEventListener('click', close);
  scrim.addEventListener('click', close);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') close();
    if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && current && document.activeElement && document.activeElement.classList.contains('row-btn')) {
      var list = Array.prototype.slice.call(rows), i = list.findIndex(function (r) { return r.getAttribute('data-ev') === current; });
      var n = list[i + (e.key === 'ArrowDown' ? 1 : -1)];
      if (n) { e.preventDefault(); show(n.getAttribute('data-ev'), true); n.querySelector('.row-btn').focus(); }
    }
  });

  var m = location.hash.match(/^#ev-(r\d+)$/);
  show(m ? m[1] : 'r4', !!m);

  var ev = document.getElementById('evidence');
  if (ev) ev.hidden = true; // the cards live in the pane once JS runs
})();
