(function () {
  var d = document, root = d.documentElement;
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };
  var WA = '918098844448';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* language */
  var cur = root.getAttribute('lang') === 'ta' ? 'ta' : 'en';
  function apply() {
    var l = cur;
    root.setAttribute('lang', l === 'ta' ? 'ta' : 'en');
    $$('[data-ta]').forEach(function (el) { el.textContent = el.getAttribute(l === 'ta' ? 'data-ta' : 'data-en'); });
    $$('[data-ta-ph]').forEach(function (el) { el.setAttribute('placeholder', el.getAttribute(l === 'ta' ? 'data-ta-ph' : 'data-en-ph')); });
    $$('[data-ta-aria]').forEach(function (el) { el.setAttribute('aria-label', el.getAttribute(l === 'ta' ? 'data-ta-aria' : 'data-en-aria')); });
    $$('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === l)); });
  }
  function setLang(l) { cur = l; apply(); store.set('axess-lang', l); }
  window.AXESS = { refresh: apply, lang: function () { return cur; } };
  $$('.lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.getAttribute('data-lang')); }); });

  /* offer strip: scroll right to left */
  var ob = $('.offerbar .wrap');
  if (ob && !reduce && !ob.querySelector('.ob-track')) {
    var obt = d.createElement('div'), obs = d.createElement('div');
    obt.className = 'ob-track'; obs.className = 'ob-set';
    while (ob.firstChild) obs.appendChild(ob.firstChild);
    obt.appendChild(obs);
    for (var oi = 0; oi < 2; oi++) {
      var oc = obs.cloneNode(true);
      oc.setAttribute('aria-hidden', 'true');
      $$('a', oc).forEach(function (a) { a.tabIndex = -1; });
      obt.appendChild(oc);
    }
    ob.appendChild(obt);
    ob.classList.add('run');
  }

  /* theme */
  var tb = $('#themeBtn');
  if (tb) tb.addEventListener('click', function () {
    var n = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', n);
    store.set('axess-theme', n);
  });

  /* menu */
  var mb = $('#menuBtn'), nav = $('#nav');
  if (mb && nav) {
    mb.addEventListener('click', function () {
      var o = nav.classList.toggle('open');
      mb.setAttribute('aria-expanded', String(o));
    });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); }); });
  }

  /* slider */
  var sl = $('.slider');
  if (sl) {
    var track = $('.sl-track', sl), slides = $$('.slide', sl), dots = $$('.dots button', sl);
    var idx = 0, timer = null, userPaused = reduce, hover = false, pb = $('#slPause');
    function width() { return track.clientWidth || 1; }
    function mark(i) {
      idx = i;
      slides.forEach(function (s, k) {
        s.classList.toggle('on', k === i);
        s.setAttribute('aria-hidden', k === i ? 'false' : 'true');
        $$('a,button', s).forEach(function (el) { el.tabIndex = k === i ? 0 : -1; });
      });
      dots.forEach(function (b, k) { b.setAttribute('aria-current', k === i ? 'true' : 'false'); });
    }
    function go(i) {
      i = (i + slides.length) % slides.length;
      track.scrollTo({ left: i * width(), behavior: reduce ? 'auto' : 'smooth' });
      mark(i);
    }
    function stop() { clearInterval(timer); timer = null; }
    function play() { stop(); if (userPaused || hover) return; timer = setInterval(function () { go(idx + 1); }, 6000); }
    var st;
    track.addEventListener('scroll', function () {
      clearTimeout(st);
      st = setTimeout(function () { var i = Math.round(track.scrollLeft / width()); if (i !== idx) mark(i); }, 80);
    }, { passive: true });
    $('#slPrev').addEventListener('click', function () { go(idx - 1); play(); });
    $('#slNext').addEventListener('click', function () { go(idx + 1); play(); });
    dots.forEach(function (b, k) { b.addEventListener('click', function () { go(k); play(); }); });
    if (pb) {
      pb.setAttribute('aria-pressed', String(userPaused));
      pb.addEventListener('click', function () {
        userPaused = !userPaused;
        pb.setAttribute('aria-pressed', String(userPaused));
        pb.setAttribute('aria-label', userPaused ? 'Play slideshow' : 'Pause slideshow');
        play();
      });
    }
    sl.addEventListener('mouseenter', function () { hover = true; stop(); });
    sl.addEventListener('mouseleave', function () { hover = false; play(); });
    sl.addEventListener('focusin', function () { hover = true; stop(); });
    sl.addEventListener('focusout', function () { hover = false; play(); });
    sl.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { go(idx + 1); play(); }
      if (e.key === 'ArrowLeft') { go(idx - 1); play(); }
    });
    window.addEventListener('resize', function () { track.scrollTo({ left: idx * width(), behavior: 'auto' }); });
    mark(0);
    play();
  }

  /* hero slideshow */
  var hs = $('.hslider');
  if (hs) {
    var hsl = $$('.hslide', hs), hd = $$('.hdots button', hs), hp = $('.hs-pause', hs);
    var hi = 0, ht = null, hUser = reduce, hHold = false;
    function hgo(i) {
      hi = (i + hsl.length) % hsl.length;
      hsl.forEach(function (s, k) { var on = k === hi; s.classList.toggle('on', on); if (on) s.removeAttribute('aria-hidden'); else s.setAttribute('aria-hidden', 'true'); });
      hd.forEach(function (b, k) { b.setAttribute('aria-current', k === hi ? 'true' : 'false'); });
    }
    function hstop() { if (ht) { clearInterval(ht); ht = null; } }
    function hplay() { hstop(); if (!hUser && !hHold && !document.hidden) ht = setInterval(function () { hgo(hi + 1); }, 6500); }
    $('.hs-prev', hs).addEventListener('click', function () { hgo(hi - 1); hplay(); });
    $('.hs-next', hs).addEventListener('click', function () { hgo(hi + 1); hplay(); });
    hd.forEach(function (b, k) { b.addEventListener('click', function () { hgo(k); hplay(); }); });
    function hmark() { hs.classList.toggle('hs-paused', hUser); hp.setAttribute('aria-pressed', String(hUser)); hp.setAttribute('aria-label', hUser ? 'Play slideshow' : 'Pause slideshow'); }
    hp.addEventListener('click', function () { hUser = !hUser; hmark(); hplay(); });
    hs.addEventListener('mouseenter', function () { hHold = true; hstop(); });
    hs.addEventListener('mouseleave', function () { hHold = false; hplay(); });
    hs.addEventListener('focusin', function () { hHold = true; hstop(); });
    hs.addEventListener('focusout', function () { hHold = false; hplay(); });
    document.addEventListener('visibilitychange', function () { if (document.hidden) hstop(); else hplay(); });
    var hx = null;
    hs.addEventListener('touchstart', function (e) { hx = e.touches[0].clientX; }, { passive: true });
    hs.addEventListener('touchend', function (e) { if (hx === null) return; var dx = e.changedTouches[0].clientX - hx; if (Math.abs(dx) > 50) { hgo(hi + (dx < 0 ? 1 : -1)); hplay(); } hx = null; });
    hmark(); hgo(0); hplay();
  }

  /* shop filter */
  var grid = $('#grid');
  if (grid) {
    var cards = $$('.card', grid), chips = $$('#chips .chip'), q = $('#q'), empty = $('#empty'), cat = 'all';
    function filter() {
      var s = (q.value || '').toLowerCase().trim(), n = 0;
      cards.forEach(function (c) {
        var ok = (cat === 'all' || c.getAttribute('data-c') === cat) && (!s || c.getAttribute('data-s').indexOf(s) > -1);
        c.hidden = !ok; if (ok) n++;
      });
      empty.hidden = n > 0;
    }
    chips.forEach(function (b) {
      b.addEventListener('click', function () {
        cat = b.getAttribute('data-c');
        chips.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        filter();
      });
    });
    q.addEventListener('input', filter);
    $$('.cat-tile[data-cat]').forEach(function (a) {
      a.addEventListener('click', function () {
        var b = $('#chips .chip[data-c="' + a.getAttribute('data-cat') + '"]');
        if (b) b.click();
      });
    });
    function fromHash() {
      var h = (location.hash || '').replace('#', ''), hb = h ? $('#chips .chip[data-c="' + h + '"]') : null;
      if (hb) hb.click();
    }
    window.addEventListener('hashchange', fromHash);
    filter();
    fromHash();
  }

  /* WhatsApp forms */
  $$('form[data-wa]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (f.checkValidity && !f.checkValidity()) { if (f.reportValidity) f.reportValidity(); return; }
      var lines = [f.getAttribute('data-intro') || 'Hi AXESS,'];
      $$('[data-label]', f).forEach(function (el) {
        var v = el.type === 'checkbox' ? (el.checked ? 'Yes' : '') : (el.value || '').trim();
        if (v) lines.push(el.getAttribute('data-label') + ': ' + v);
      });
      var msg = lines.join('\n');
      var url = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg);
      var box = $('.sent', f);
      $('pre', box).textContent = msg;
      $('a.go', box).setAttribute('href', url);
      box.hidden = false;
      var cp = $('button.copy', box);
      if (cp) cp.onclick = function () {
        try { navigator.clipboard.writeText(msg).then(function () { cp.textContent = 'Copied'; }, function () {}); } catch (x) {}
      };
      try { window.open(url, '_blank'); } catch (x) {}
      box.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });
    });
  });
  /* back to top */
  var tt = $('#toTop');
  if (tt) {
    var onScroll = function () { tt.hidden = (window.pageYOffset || root.scrollTop) < 400; };
    window.addEventListener('scroll', onScroll, { passive: true });
    tt.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
    onScroll();
  }
})();
