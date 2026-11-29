/* NerdWallet-style news carousel (design by Hark). Turns #home-blog .x-grid and #latest .x-grid into a sliding carousel. */
(function () {
  var AVATAR = 'avatar.jpg', AUTHOR = 'Siddharth Khobragade', DELAY = 6000;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function build(grid) {
    var cards = [].slice.call(grid.querySelectorAll('.x-card'));
    if (cards.length < 2) return;
    var items = cards.map(function (c) {
      var img = c.querySelector('img'), a = c.querySelector('h3 a'), tag = c.querySelector('.x-tag'), t = c.querySelector('time');
      return {
        src: img ? (img.getAttribute('src') || '').replace(/([?&])w=\d+/, '$1w=1280') : '',
        href: a ? a.getAttribute('href') : '#', title: a ? a.textContent.trim() : '',
        tag: tag ? tag.textContent.trim() : '', date: t ? t.textContent.trim() : ''
      };
    });
    var n = items.length, cur = 0, timer = null, startX = null, swiped = false;
    var root = document.createElement('div');
    root.className = 'x-car';
    root.setAttribute('role', 'region');
    root.setAttribute('aria-roledescription', 'carousel');
    root.setAttribute('aria-label', 'Latest articles');
    root.innerHTML =
      '<div class="x-car__stage">' + items.map(function (it, i) {
        return '<article class="x-car__slide" data-i="' + i + '" aria-roledescription="slide" aria-label="' + (i + 1) + ' of ' + n + '">' +
          '<a class="x-car__link" href="' + esc(it.href) + '">' +
          (it.src ? '<img class="x-car__img" src="' + esc(it.src) + '" alt="" loading="' + (i < 3 ? 'eager' : 'lazy') + '">' : '') +
          '<span class="x-car__body">' +
          (it.tag ? '<span class="x-car__tag">' + esc(it.tag) + '</span>' : '') +
          '<span class="x-car__title">' + esc(it.title) + '</span>' +
          '<span class="x-car__meta"><img src="' + AVATAR + '" alt="" width="28" height="28">' + AUTHOR +
          (it.date ? '<i aria-hidden="true">·</i>' + esc(it.date) : '') + '</span>' +
          '</span></a></article>';
      }).join('') +
      '<button class="x-car__arrow x-car__arrow--prev" type="button" aria-label="Previous article">&#8249;</button>' +
      '<button class="x-car__arrow x-car__arrow--next" type="button" aria-label="Next article">&#8250;</button>' +
      '</div><div class="x-car__dots">' + items.map(function (it, i) {
        return '<button type="button" aria-label="Go to article ' + (i + 1) + '" data-i="' + i + '"></button>';
      }).join('') + '</div>';
    grid.parentNode.replaceChild(root, grid);

    var stage = root.querySelector('.x-car__stage');
    var slides = [].slice.call(root.querySelectorAll('.x-car__slide'));
    var dots = [].slice.call(root.querySelectorAll('.x-car__dots button'));

    function render() {
      slides.forEach(function (s, i) {
        var d = i - cur;
        if (d > n / 2) d -= n;
        if (d < -n / 2) d += n;
        if (n === 2 && d !== 0) d = 1;
        s.style.setProperty('--d', Math.max(-2, Math.min(2, d)));
        s.className = 'x-car__slide ' + (d === 0 ? 'is-active' : Math.abs(d) === 1 ? 'is-side' : 'is-off');
        s.setAttribute('aria-hidden', d === 0 ? 'false' : 'true');
        s.querySelector('a').tabIndex = d === 0 ? 0 : -1;
      });
      dots.forEach(function (b, i) { b.setAttribute('aria-current', i === cur ? 'true' : 'false'); });
    }
    function go(i) { cur = (i + n) % n; render(); restart(); }
    function restart() {
      clearInterval(timer);
      if (!reduce) timer = setInterval(function () { if (!document.hidden) { cur = (cur + 1) % n; render(); } }, DELAY);
    }
    function stop() { clearInterval(timer); }

    root.querySelector('.x-car__arrow--prev').addEventListener('click', function () { go(cur - 1); });
    root.querySelector('.x-car__arrow--next').addEventListener('click', function () { go(cur + 1); });
    dots.forEach(function (b) { b.addEventListener('click', function () { go(+b.dataset.i); }); });
    slides.forEach(function (s) {
      s.addEventListener('click', function (e) {
        if (swiped || !s.classList.contains('is-active')) { e.preventDefault(); if (!swiped) go(+s.dataset.i); }
      });
    });
    stage.addEventListener('pointerdown', function (e) { startX = e.clientX; swiped = false; });
    stage.addEventListener('pointerup', function (e) {
      if (startX === null) return;
      var dx = e.clientX - startX; startX = null;
      if (Math.abs(dx) > 40) { swiped = true; go(cur + (dx < 0 ? 1 : -1)); setTimeout(function () { swiped = false; }, 50); }
    });
    root.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') go(cur - 1);
      if (e.key === 'ArrowRight') go(cur + 1);
    });
    root.addEventListener('mouseenter', stop);
    root.addEventListener('mouseleave', restart);
    root.addEventListener('focusin', stop);
    root.addEventListener('focusout', restart);
    render(); restart();
  }

  function init() {
    ['#home-blog .x-grid', '#latest .x-grid'].forEach(function (sel) {
      var g = document.querySelector(sel);
      if (g) build(g);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
