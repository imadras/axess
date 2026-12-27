/* AXESS phone finder: the customer picks their phone, then sees every accessory AXESS has for it.
   All phones and accessories come from phones.js (window.AXESS_DATA). This file only draws them. */
(function () {
  var D = window.AXESS_DATA, root = document.getElementById('pf');
  if (!D || !root) return;
  var doc = document.documentElement;
  var TA = doc.getAttribute('lang') === 'ta';
  var BASE = doc.getAttribute('data-base') || '';
  var WA = root.getAttribute('data-wa') || '918098844448';
  var PAGE = 24;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function L(pair) { return pair ? (TA && pair[1] ? pair[1] : pair[0]) : ''; }
  function tx(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function at(s) { return tx(s).replace(/"/g, '&quot;'); }
  function $(s, c) { return (c || root).querySelector(s); }
  function wa(msg) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg); }
  function num(n) { return Number(n).toLocaleString('en-IN'); }
  function squash(s) { return String(s).toLowerCase().replace(/[^a-z0-9]+/g, ''); }

  /* ---------- data ---------- */
  var BR = {}, BORDER = {};
  D.BRANDS.forEach(function (b, i) { BR[b[0]] = b[1]; BORDER[b[0]] = i; });
  var byId = {}, list = [];
  var nPh = D.PHONES.length;
  D.PHONES.concat(D.MORE || []).forEach(function (r, i) {
    var img = r[7] || '';
    /* tm: Tamil Mobiles has a spec page for it (not for the hand-kept MORE list) */
    var p = { b: r[0], n: r[1], y: r[2], id: r[3], p: r[4], w: r[5], f: r[6] || '', cr: r[8] || '', tm: i < nPh };
    p.img = img === 'own' ? 'img/phones/own/' + p.id + '.webp' : img === '-' ? '' : img || 'img/phones/' + p.id + '.webp';
    byId[p.id] = p;
  });
  (D.ADD || []).forEach(function (a) {
    var p = { b: a.b, n: a.n, y: a.y || 0, id: a.id, p: a.p || 'C', w: a.w || 0, f: a.f || '', cr: a.cr || '', on: a.on || '',
      x: a.x || [], no: a.no || [], tm: !!byId[a.id] && !/u/.test(a.f || '') };
    p.img = a.img === '-' ? '' : a.img || (byId[a.id] && byId[a.id].img) || 'img/phones/' + a.id + '.webp';
    byId[a.id] = p;
  });
  for (var k in byId) list.push(byId[k]);
  list.forEach(function (p) {
    p.label = (p.b === 'apple' || p.n.toLowerCase().indexOf(BR[p.b].split(' ')[0].toLowerCase()) === 0 ? '' : BR[p.b] + ' ') + p.n;
    if (p.b === 'samsung' && p.n.indexOf('Samsung') !== 0) p.label = 'Samsung ' + p.n;
    p.soon = /u/.test(p.f);
    p.hay = (BR[p.b] + ' ' + p.n + ' ' + p.id).toLowerCase();
    p.sq = squash(p.hay);
  });
  list.sort(function (a, b) {
    return (b.soon - a.soon) || (b.y - a.y) || (/n/.test(b.f) - /n/.test(a.f)) || (BORDER[a.b] - BORDER[b.b]);
  });
  var count = {}; list.forEach(function (p) { count[p.b] = (count[p.b] || 0) + 1; });
  var soonCount = list.filter(function (p) { return p.soon; }).length;

  var PORT = { C: 'USB-C', L: 'Lightning', M: 'Micro-USB', '?': 'USB' };
  var CABLE = { C: 'USB-C to USB-C', L: 'USB-C to Lightning', M: 'Micro-USB', '?': 'Charging' };

  function has(p, tok) {
    var neg = tok.charAt(0) === '!'; if (neg) tok = tok.slice(1);
    var ok = tok.split('|').some(function (t) {
      if (t === 'C' || t === 'L' || t === 'M') return p.p === t;
      if (t === 'fold') return /[FV]/.test(p.f);
      return p.f.indexOf(t) > -1;
    });
    return neg ? !ok : ok;
  }
  var NOCASE = D.NOCASE || [];
  function fits(p, a) {
    if (p.no && p.no.indexOf(a.id) > -1) return false;
    if (a.g === 'case' && NOCASE.indexOf(p.b) > -1) return false;
    if (p.x && p.x.indexOf(a.id) > -1) return true;
    return (a.fit || '').split(/\s+/).filter(Boolean).every(function (t) { return has(p, t); });
  }
  function fill(s, p) {
    return s.replace(/\{W\}/g, p.w).replace(/\{PORT\}/g, PORT[p.p]).replace(/\{CABLE\}/g, CABLE[p.p]);
  }
  function accName(a, p) {
    var n = (/[FV]/.test(p.f) && a.nf) ? a.nf : (!p.w && a.n0) ? a.n0 : a.n;
    if (a.id === 'charger' && p.b === 'apple') n = ['USB-C power adapter (20W or more)', 'USB-C பவர் அடாப்டர் (20W அல்லது அதிகம்)'];
    return fill(L(n), p);
  }
  function accNameEn(a, p) {
    var n = (/[FV]/.test(p.f) && a.nf) ? a.nf : (!p.w && a.n0) ? a.n0 : a.n;
    if (a.id === 'charger' && p.b === 'apple') n = ['USB-C power adapter (20W or more)'];
    return fill(n[0], p);
  }
  function accLine(a, p) {
    var d = (!p.w && a.d0) ? a.d0 : a.d;
    if (a.id === 'charger' && p.b === 'apple') d = ['Fast charges your iPhone. Apple and good PD chargers.', 'உங்கள் iPhone-ஐ வேகமாக சார்ஜ் செய்யும். Apple, நல்ல PD சார்ஜர்கள்.'];
    else if (a.id === 'charger' && p.w > 45) d = ['Your phone charges at up to {W}W with its own brand charger. We have the original and good PD chargers.',
      'உங்கள் போன் அதன் சொந்த சார்ஜரில் {W}W வரை சார்ஜ் ஆகும். ஒரிஜினல், நல்ல PD சார்ஜர்கள் உண்டு.'];
    return fill(L(d), p);
  }
  function stock(p, a) {
    if (p.soon) return 'pre';
    return (D.STOCK || {})[p.id + ' ' + a.id] || (D.STOCK || {})[a.id] || '';
  }

  /* ---------- pictures ---------- */
  var IC = {
    glass: '<rect x="22" y="8" width="36" height="64" rx="8"/><rect x="27" y="13" width="26" height="54" rx="5" stroke-dasharray="4 4"/><path class="r" d="M31 26 L43 18 M31 36 L49 24"/>',
    matte: '<rect x="22" y="8" width="36" height="64" rx="8"/><rect class="rf" x="27" y="13" width="26" height="54" rx="5" opacity=".25"/><path class="r" d="M32 30 H48 M32 38 H48 M32 46 H48"/>',
    privacy: '<rect x="22" y="8" width="36" height="64" rx="8"/><path class="r" d="M28 40 C32 33 48 33 52 40 C48 47 32 47 28 40 Z"/><circle class="rf" cx="40" cy="40" r="3.5"/><path class="r" d="M28 52 L52 28"/>',
    lens: '<circle cx="40" cy="40" r="26"/><circle class="r" cx="40" cy="40" r="15"/><circle cx="40" cy="40" r="5" fill="currentColor"/>',
    case: '<rect x="22" y="8" width="36" height="64" rx="8"/><rect class="r" x="28" y="14" width="16" height="16" rx="5"/><circle cx="36" cy="22" r="3.5"/>',
    crystal: '<rect x="22" y="8" width="36" height="64" rx="8"/><rect class="r" x="28" y="14" width="16" height="16" rx="5"/><path class="r" d="M34 50 L40 44 L46 50 L40 56 Z"/>',
    smoke: '<rect x="22" y="8" width="36" height="64" rx="8"/><rect class="rf" x="23" y="9" width="34" height="62" rx="7" opacity=".3"/><rect x="28" y="14" width="16" height="16" rx="5"/>',
    magsafe: '<rect x="22" y="8" width="36" height="64" rx="8"/><circle class="r" cx="40" cy="44" r="12"/><path class="r" d="M40 56 V62"/><rect x="28" y="14" width="12" height="12" rx="4"/>',
    flip: '<rect x="26" y="8" width="34" height="64" rx="6"/><path d="M26 14 C16 14 16 66 26 66"/><path class="r" d="M32 18 H52 M32 26 H46"/>',
    fancy: '<rect x="22" y="8" width="36" height="64" rx="8"/><path class="r" d="M32 46 C26 40 30 32 36 36 C38 30 48 32 44 40 C42 44 38 48 32 46 Z"/><circle class="rf" cx="46" cy="58" r="3"/><circle class="rf" cx="32" cy="60" r="2"/>',
    charger: '<rect x="20" y="24" width="40" height="42" rx="7"/><path d="M32 24 V12 M48 24 V12"/><path class="r" d="M44 36 L35 48 H45 L38 60"/>',
    cable: '<path d="M16 22 C14 56 66 26 64 58" stroke-width="3"/><rect class="rf" x="9" y="9" width="14" height="14" rx="2"/><rect class="rf" x="57" y="57" width="14" height="14" rx="2"/>',
    carcharger: '<rect x="26" y="12" width="28" height="42" rx="7"/><circle class="r" cx="40" cy="30" r="7"/><path d="M34 54 V70 M46 54 V70"/>',
    powerbank: '<rect x="18" y="14" width="44" height="54" rx="8"/><path class="r" d="M44 28 L35 40 H45 L38 52"/><path d="M30 8 V14 M50 8 V14"/>',
    wireless: '<ellipse cx="40" cy="58" rx="26" ry="8"/><path class="r" d="M28 40 C34 34 46 34 52 40 M32 30 C37 26 43 26 48 30"/><circle class="rf" cx="40" cy="47" r="3"/>',
    earphone: '<circle cx="24" cy="22" r="8"/><circle cx="56" cy="22" r="8"/><path d="M24 30 C24 46 40 46 40 54 M56 30 C56 46 40 46 40 54"/><rect class="rf" x="35" y="54" width="10" height="16" rx="2"/>',
    adapter: '<rect class="rf" x="10" y="34" width="14" height="12" rx="2"/><path d="M24 40 H44"/><rect x="44" y="30" width="18" height="20" rx="4"/><circle class="r" cx="53" cy="40" r="4"/>',
    tws: '<path d="M22 20 C12 20 12 40 22 40 L26 40 L26 62"/><path d="M58 20 C68 20 68 40 58 40 L54 40 L54 62"/><circle class="r" cx="24" cy="30" r="4"/><circle class="r" cx="56" cy="30" r="4"/>',
    holder: '<rect x="28" y="10" width="24" height="40" rx="4"/><path class="r" d="M40 50 V66 M26 66 H54"/><path d="M20 28 H28 M52 28 H60"/>',
    stand: '<path d="M14 66 H66 L60 54 H20 Z"/><rect x="30" y="12" width="22" height="42" rx="3" transform="rotate(10 41 33)"/><path class="r" d="M24 60 H56"/>',
    tripod: '<rect class="rf" x="30" y="8" width="20" height="11" rx="2"/><path d="M40 19 V38 M40 38 L20 72 M40 38 V72 M40 38 L60 72"/>',
    finger: '<path d="M30 70 V26 C30 18 40 14 44 20 C46 23 46 26 46 30 V70"/><path class="r" d="M30 40 H46 M30 50 H46 M30 60 H46"/>',
    sd: '<path d="M26 10 H50 L58 18 V70 H26 Z"/><path class="r" d="M34 12 V22 M40 12 V22 M46 12 V22"/><rect class="rf" x="32" y="40" width="20" height="18" rx="2" opacity=".35"/>',
    otg: '<rect x="28" y="22" width="24" height="44" rx="5"/><rect class="rf" x="34" y="10" width="12" height="12" rx="2"/><path class="r" d="M34 40 H46 M34 48 H46"/>'
  };
  function ico(k) { return '<svg class="ico" viewBox="0 0 80 80" aria-hidden="true">' + (IC[k] || IC.case) + '</svg>'; }
  var PH = '<svg class="noimg" viewBox="0 0 40 64" aria-hidden="true"><rect x="6" y="3" width="28" height="58" rx="6"/><rect x="11" y="8" width="11" height="11" rx="3"/></svg>';
  var WAI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20 L5.5 15.5 A8.5 8.5 0 1 1 8.5 18.5 Z"/><path d="M9 9.5 C9 12 12 15 14.5 15 L15.5 13.8 L13.8 12.8 L13 13.4 C12 13 11.2 12.2 10.8 11.2 L11.4 10.4 L10.4 8.8 Z"/></svg>';
  /* window.AXESS_IMG is only set by the private preview, which cannot load photo files one by one */
  function src(p) { var pk = window.AXESS_IMG; if (pk && pk[p.img]) return pk[p.img]; return /^https?:/.test(p.img) ? p.img : BASE + p.img; }
  function photo(p, big) {
    if (!p.img) return '<span class="pfi">' + PH + '</span>';
    return '<span class="pfi"><img src="' + at(src(p)) + '" alt="' + at(p.label) + '" width="280" height="280"' + (big ? '' : ' loading="lazy"') +
      ' referrerpolicy="no-referrer" onerror="this.parentNode.classList.add(\'gone\');this.remove()">' + PH + '</span>';
  }
  function when(on) {
    if (!on) return '';
    var d = new Date(on + 'T00:00:00');
    return d.toLocaleDateString(TA ? 'ta-IN' : 'en-IN', { day: 'numeric', month: 'short' });
  }

  /* ---------- state ---------- */
  var st = { brand: 'all', q: '', shown: PAGE, phone: null, pick: {} };
  var els = {
    q: $('#pfq'), chips: $('#pfb'), grid: $('#pfg'), more: $('#pfm'), info: $('#pfn'), none: $('#pfx'),
    pick: $('#pfp'), res: $('#pfr'), bar: $('#pfs')
  };

  function matches() {
    var toks = st.q.toLowerCase().trim().split(/\s+/).filter(Boolean);
    return list.filter(function (p) {
      if (st.brand === 'soon' ? !p.soon : st.brand !== 'all' && p.b !== st.brand) return false;
      return toks.every(function (t) { return p.hay.indexOf(t) > -1 || p.sq.indexOf(squash(t)) > -1; });
    });
  }
  /* brand logos: own files in img/brands/logo (from XMOBILES and AXESS), the rest are Wikimedia Commons files,
     the same ones tamilmobiles.com shows, and Simple Icons (SI) for Nokia, Honor, Asus and Jio. [src, extra word shown after the logo] */
  var SI = 'https://cdn.simpleicons.org/';
  var WM = 'https://upload.wikimedia.org/wikipedia/commons/', WT = 'https://upload.wikimedia.org/wikipedia/commons/thumb/';
  var LOGO = {
    apple: ['img/brands/logo/apple.svg', 'iPhone'], samsung: ['img/brands/logo/samsung.svg'], vivo: ['img/brands/logo/vivo.svg'],
    iqoo: [WM + 'a/aa/IQOO_logo.svg'], oppo: ['img/brands/logo/oppo.svg'], realme: ['img/brands/logo/realme.svg'],
    redmi: ['img/brands/logo/redmi.svg'], xiaomi: [WM + 'a/ae/Xiaomi_logo_%282021-%29.svg'], poco: ['img/brands/logo/poco.svg'],
    oneplus: ['img/brands/logo/oneplus.webp'], motorola: ['img/brands/logo/motorola.svg'], nothing: ['img/brands/logo/nothing.svg'],
    google: ['img/brands/logo/google.webp'], infinix: ['img/brands/logo/infinix.svg'], tecno: ['img/brands/logo/tecno.svg'],
    lava: [WT + 'c/c7/LAVAMOBILE.jpg/500px-LAVAMOBILE.jpg'], itel: [WM + '0/0e/Itel_Mobile_logo_2023.svg'],
    hmd: [WM + '4/4a/HMD_Global_logo.svg'], aiplus: ['img/brands/logo/aiplus.webp'], lenovo: ['img/brands/logo/lenovo.svg'], micromax: ['img/brands/logo/micromax.webp'], sony: ['img/brands/logo/sony.webp'],
    nokia: [SI + 'nokia'], honor: [SI + 'honor'], asus: [SI + 'asus'], jio: [SI + 'jio']
  };
  function chip(id, label, n, on) {
    var lg = LOGO[id], inner = tx(label);
    if (lg) inner = '<img class="pflg pflg-' + at(id) + '" src="' + at(/^https?:/.test(lg[0]) ? lg[0] : BASE + lg[0]) + '" alt="' + at(label) + '" loading="lazy" decoding="async">' +
      (lg[1] ? '<span>' + tx(lg[1]) + '</span>' : '');
    return '<button type="button" class="pfc' + (lg ? ' lg' : '') + '" data-b="' + at(id) + '" aria-pressed="' + on + '" title="' + at(label) + '">' + inner +
      (n ? '<small>' + num(n) + '</small>' : '') + '</button>';
  }
  function drawChips() {
    var h = chip('all', TA ? 'எல்லாம்' : 'All', list.length, st.brand === 'all');
    if (soonCount) h += chip('soon', TA ? 'விரைவில் வருபவை' : 'Coming soon', soonCount, st.brand === 'soon');
    D.BRANDS.forEach(function (b) { if (count[b[0]]) h += chip(b[0], b[1], count[b[0]], st.brand === b[0]); });
    els.chips.innerHTML = h;
  }
  function card(p) {
    var sub = p.soon ? '<em class="pre">' + (TA ? 'முன்பதிவு' : 'Pre-order') + (p.on ? ' · ' + when(p.on) : '') + '</em>' : '<small>' + p.y + '</small>';
    return '<button type="button" class="pfcard" data-id="' + at(p.id) + '">' + photo(p) + '<b>' + tx(p.label) + '</b>' + sub + '</button>';
  }
  function drawGrid() {
    var m = matches(), show = m.slice(0, st.shown);
    els.grid.innerHTML = show.map(card).join('');
    els.more.hidden = m.length <= st.shown;
    els.more.textContent = TA ? 'மேலும் ' + num(Math.min(PAGE, m.length - st.shown)) + ' மாடல்கள்' : 'Show ' + num(Math.min(PAGE, m.length - st.shown)) + ' more';
    els.info.textContent = m.length
      ? (TA ? num(m.length) + ' மாடல்களில் ' + num(show.length) + ' காட்டப்படுகிறது' : 'Showing ' + num(show.length) + ' of ' + num(m.length) + ' phones')
      : '';
    els.none.hidden = m.length > 0;
    if (!m.length) {
      var a = $('a', els.none);
      if (a) a.href = wa('Hi AXESS, my phone model is ' + (st.q || '') + '. What accessories do you have for it?');
    }
  }

  /* small "Want this phone?" link to XMOBILES (settings in phones.js) */
  function buy(p) {
    var X = D.XMOBILES; if (!X) return '';
    var pg = X.pages && X.pages[p.id], href;
    if (pg && (X.live || []).indexOf(p.id) > -1) href = X.site + pg;
    else if (p.soon || /n/.test(p.f)) href = 'https://wa.me/' + X.wa + '?text=' + encodeURIComponent('Hi XMOBILES, I want to buy the ' + p.label + '. Is it available? Please share the price.');
    else return '';
    return '<a class="pfbuy" href="' + at(href) + '" target="_blank" rel="noopener">' + (TA ? 'இந்த போன் வேண்டுமா? XMOBILES-இல் வாங்கலாம்' : 'Want this phone? Buy it at XMOBILES') + ' ↗</a>';
  }
  function fact(t) { return '<span class="badge">' + tx(t) + '</span>'; }
  function drawResult() {
    var p = st.phone;
    var accs = D.ACC.filter(function (a) { return fits(p, a); });
    var facts = [fact((TA ? 'சார்ஜிங் போர்ட்: ' : 'Charging port: ') + PORT[p.p])];
    if (p.w) facts.push(fact((TA ? 'சார்ஜிங்: ' : 'Charging up to ') + p.w + 'W'));
    if (/j/.test(p.f)) facts.push(fact(TA ? '3.5mm ஜாக் உண்டு' : '3.5mm jack'));
    if (/m/.test(p.f)) facts.push(fact('MagSafe')); else if (/q/.test(p.f)) facts.push(fact(TA ? 'வயர்லெஸ் சார்ஜிங்' : 'Wireless charging'));
    if (/s/.test(p.f)) facts.push(fact(TA ? 'மெமரி கார்டு போடலாம்' : 'Memory card slot'));
    if (/F/.test(p.f)) facts.push(fact(TA ? 'மடிக்கும் போன்' : 'Folding phone')); else if (/V/.test(p.f)) facts.push(fact(TA ? 'ஃபிளிப் போன்' : 'Flip phone'));
    var specs = p.tm ? '<a class="pfspec" href="https://tamilmobiles.com/' + (TA ? '' : 'en/') + encodeURIComponent(p.id) + '" target="_blank" rel="noopener">' +
      (TA ? 'முழு விவரம்: Tamil Mobiles' : 'Full specs on Tamil Mobiles') + ' ↗</a>' : '';
    var allMsg = p.soon ? 'Hi AXESS, I want to pre-order accessories for the ' + p.label + '. Please tell me what you will have.'
      : 'Hi AXESS, my phone is the ' + p.label + '. Please share all the accessories you have for it, with prices.';
    var h = '<div class="pfhead"><div class="pfph">' + photo(p, true) + (p.cr ? '<small class="pfcr">' + (TA ? 'படம்: ' : 'Photo: ') + tx(p.cr) + '</small>' : '') + '</div>' +
      '<div class="pfmeta"><button type="button" class="pfback" id="pfback">← ' + (TA ? 'வேறு போன்' : 'Change phone') + '</button>' +
      '<h2 class="s" id="pfrh" tabindex="-1">' + (TA ? tx(p.label) + ' க்கான ஆக்சசரீஸ்' : 'Accessories for ' + tx(p.label)) + '</h2>' +
      (p.soon ? '<p class="pfsoon">' + (TA ? 'விரைவில் வருகிறது' + (p.on ? ' (' + when(p.on) + ')' : '') + '. இப்போதே முன்பதிவு செய்யுங்கள்; ஸ்டாக் வந்ததும் சொல்கிறோம்.'
        : 'Coming soon' + (p.on ? ' (' + when(p.on) + ')' : '') + '. Pre-order now and we tell you when the stock arrives.') + '</p>' : '') +
      '<div class="badges">' + facts.join('') + '</div>' + specs + buy(p) +
      '<div class="cta"><a class="btn wa" href="' + at(wa(allMsg)) + '" target="_blank" rel="noopener">' + WAI +
      (p.soon ? (TA ? 'முன்பதிவு செய்ய' : 'Pre-order on WhatsApp') : (TA ? 'எல்லாவற்றின் விலையும் கேட்க' : 'Ask prices for all')) + '</a></div></div></div>';
    h += '<p class="hint">' + (TA ? 'உங்களுக்கு வேண்டியவற்றை "பட்டியலில் சேர்" அழுத்தி, ஒரே வாட்ஸ்அப் மெசேஜில் அனுப்புங்கள். பொருத்தம், விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் உறுதி செய்வோம்.'
      : 'Tap "Add to list" on what you need and send it in one WhatsApp message. We confirm fit, price and stock on WhatsApp.') + '</p>';
    D.GROUPS.forEach(function (g) {
      var items = accs.filter(function (a) { return a.g === g[0]; });
      if (!items.length) return;
      h += '<h3 class="g">' + tx(L([g[1], g[2]])) + '</h3><div class="pfacc">' + items.map(function (a) {
        var s = stock(p, a), on = !!st.pick[a.id];
        var badge = s === 'in' ? '<span class="st in">' + (TA ? 'ஸ்டாக் உண்டு' : 'In stock') + '</span>'
          : s === 'out' ? '<span class="st out">' + (TA ? 'ஸ்டாக் இல்லை, ஆர்டர் செய்வோம்' : 'Out of stock, we can order') + '</span>'
          : s === 'pre' ? '<span class="st pre">' + (TA ? 'முன்பதிவு' : 'Pre-order') + '</span>'
          : '<span class="st">' + (TA ? 'ஸ்டாக் கேளுங்கள்' : 'Ask for stock') + '</span>';
        var one = (p.soon ? 'Hi AXESS, I want to pre-order ' : 'Hi AXESS, I need ') + accNameEn(a, p) + ' for my ' + p.label + '. Please share price and stock.';
        return '<article class="pfa">' + ico(a.i) + '<div><h4>' + tx(accName(a, p)) + '</h4><p>' + tx(accLine(a, p)) + '</p>' + badge +
          '<div class="pfab"><button type="button" class="pfadd" data-a="' + at(a.id) + '" aria-pressed="' + on + '">' +
          (on ? (TA ? '✓ பட்டியலில்' : '✓ In your list') : (TA ? '+ பட்டியலில் சேர்' : '+ Add to list')) + '</button>' +
          '<a class="pfask" href="' + at(wa(one)) + '" target="_blank" rel="noopener">' + WAI + (TA ? 'கேட்க' : 'Ask') + '</a></div></div></article>';
      }).join('') + '</div>';
    });
    els.res.innerHTML = h;
    drawBar();
  }
  function drawBar() {
    var p = st.phone, ids = Object.keys(st.pick);
    if (!p || !ids.length) { els.bar.hidden = true; return; }
    var names = D.ACC.filter(function (a) { return st.pick[a.id]; }).map(function (a) { return '- ' + accNameEn(a, p); });
    var msg = (p.soon ? 'Hi AXESS, I want to pre-order these for the ' : 'Hi AXESS, my phone is the ') + p.label + (p.soon ? ':' : '. Please share price and stock for:') + '\n' + names.join('\n');
    els.bar.innerHTML = '<span>' + (TA ? num(ids.length) + ' பொருட்கள் பட்டியலில்' : num(ids.length) + (ids.length > 1 ? ' items' : ' item') + ' in your list') + '</span>' +
      '<button type="button" class="pfclear" id="pfclear">' + (TA ? 'அழி' : 'Clear') + '</button>' +
      '<a class="btn wa sm" href="' + at(wa(msg)) + '" target="_blank" rel="noopener">' + WAI + (TA ? 'வாட்ஸ்அப்பில் அனுப்ப' : 'Send list on WhatsApp') + '</a>';
    els.bar.hidden = false;
  }

  function choose(id, scroll) {
    var p = byId[id]; if (!p) return;
    if (!st.phone || st.phone.id !== id) st.pick = {};
    st.phone = p;
    els.pick.hidden = true; els.res.hidden = false;
    drawResult();
    try { if (location.hash !== '#phone-' + id) history.replaceState(null, '', '#phone-' + id); } catch (e) {}
    if (scroll) { root.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); var h = $('#pfrh'); if (h) h.focus({ preventScroll: true }); }
  }
  function back() {
    st.phone = null; st.pick = {};
    els.res.hidden = true; els.res.innerHTML = ''; els.bar.hidden = true; els.pick.hidden = false;
    try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    root.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    if (els.q) els.q.focus({ preventScroll: true });
  }
  function fromHash() {
    var h = (location.hash || '').replace('#', '');
    if (h.indexOf('phone-') === 0 && byId[h.slice(6)]) { choose(h.slice(6), true); return; }
    if (h.indexOf('brand-') === 0 && (count[h.slice(6)] || h.slice(6) === 'soon')) { st.brand = h.slice(6); drawChips(); drawGrid(); }
  }

  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    if (t.classList.contains('pfc')) { st.brand = t.getAttribute('data-b'); st.shown = PAGE; drawChips(); drawGrid(); }
    else if (t.classList.contains('pfcard')) choose(t.getAttribute('data-id'), true);
    else if (t.id === 'pfm') { st.shown += PAGE; drawGrid(); }
    else if (t.id === 'pfback') back();
    else if (t.id === 'pfclear') { st.pick = {}; drawResult(); }
    else if (t.classList.contains('pfadd')) {
      var id = t.getAttribute('data-a');
      if (st.pick[id]) delete st.pick[id]; else st.pick[id] = 1;
      var on = !!st.pick[id];
      t.setAttribute('aria-pressed', String(on));
      t.textContent = on ? (TA ? '✓ பட்டியலில்' : '✓ In your list') : (TA ? '+ பட்டியலில் சேர்' : '+ Add to list');
      drawBar();
    }
  });
  var timer;
  els.q.addEventListener('input', function () {
    clearTimeout(timer);
    timer = setTimeout(function () { st.q = els.q.value; st.shown = PAGE; drawGrid(); }, 120);
  });
  els.q.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') { e.preventDefault(); var m = matches(); if (m.length === 1) choose(m[0].id, true); }
  });
  window.addEventListener('hashchange', fromHash);

  drawChips(); drawGrid(); fromHash();
})();
