/* Hebrew intake: buttons with data-need / data-role preselect the form; the page path is sent with the lead. */
(function () {
  function pick(id, value) {
    var s = document.getElementById(id);
    if (!s || !value) return;
    if (s.tagName === 'INPUT') { s.value = value; return; }
    for (var i = 0; i < s.options.length; i++) {
      if (s.options[i].text === value) { s.selectedIndex = i; return; }
    }
  }
  document.querySelectorAll('[data-need],[data-role]').forEach(function (a) {
    a.addEventListener('click', function () {
      pick('f-need', a.getAttribute('data-need'));
      pick('f-role', a.getAttribute('data-role'));
      if (window.gtag) window.gtag('event', 'quote_cta_click', { need: a.getAttribute('data-need') || '', page_path: location.pathname });
    });
  });
  document.querySelectorAll('.f-page').forEach(function (i) { i.value = location.pathname; });
})();
