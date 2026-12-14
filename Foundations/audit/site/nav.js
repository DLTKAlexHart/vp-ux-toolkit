/* Highlight the nav item for the section being read: the last section whose top has passed 25% of the window. */
(function () {
  var toc = document.querySelector('.toc'), tick = false, cur = null;
  var items = [].slice.call(toc.querySelectorAll('a[href^="#"]')).map(function (a) {
    return { a: a, el: document.getElementById(a.getAttribute('href').slice(1)) };
  }).filter(function (x) { return x.el; });
  function update() {
    tick = false;
    var line = window.innerHeight * 0.25, pick = items[0];
    items.forEach(function (x) { if (x.el.getBoundingClientRect().top <= line) pick = x; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) pick = items[items.length - 1];
    if (pick === cur) return;
    cur = pick;
    items.forEach(function (x) { if (x === pick) x.a.setAttribute('aria-current', 'location'); else x.a.removeAttribute('aria-current'); });
    var r = pick.a.getBoundingClientRect(), t = toc.getBoundingClientRect();
    if (r.top < t.top || r.bottom > t.bottom) toc.scrollTop += r.top - t.top - 40;
  }
  addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
  addEventListener('resize', update); update();
})();
