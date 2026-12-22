(function () {
  var DATA = [{"b": "Apple", "s": "apple", "m": [["iPhone Duo", "USB-C"], ["iPhone 18 Pro Max", "USB-C"], ["iPhone 18 Pro", "USB-C"], ["iPhone 17e", "USB-C"], ["iPhone 17 Pro Max", "USB-C"], ["iPhone 17 Pro", "USB-C"], ["iPhone 17", "USB-C"], ["iPhone Air", "USB-C"], ["iPhone 16e", "USB-C"], ["iPhone 16 Pro Max", "USB-C"], ["iPhone 16 Pro", "USB-C"], ["iPhone 16 Plus", "USB-C"], ["iPhone 16", "USB-C"], ["iPhone 15 Pro Max", "USB-C"], ["iPhone 15 Pro", "USB-C"], ["iPhone 15 Plus", "USB-C"], ["iPhone 15", "USB-C"], ["iPhone 14 Pro Max", "Lightning"], ["iPhone 14 Pro", "Lightning"], ["iPhone 14 Plus", "Lightning"], ["iPhone 14", "Lightning"], ["iPhone SE (3rd Gen)", "Lightning"], ["iPhone 13 Pro Max", "Lightning"], ["iPhone 13 Pro", "Lightning"], ["iPhone 13", "Lightning"], ["iPhone 13 mini", "Lightning"], ["iPhone 12 Pro Max", "Lightning"], ["iPhone 12 Pro", "Lightning"], ["iPhone 12", "Lightning"], ["iPhone 12 mini", "Lightning"], ["iPhone SE (2nd Gen)", "Lightning"], ["iPhone 11 Pro", "Lightning"], ["iPhone 11 Pro Max", "Lightning"], ["iPhone 11", "Lightning"], ["iPhone XS", "Lightning"], ["iPhone XS Max", "Lightning"], ["iPhone XR", "Lightning"], ["iPhone X", "Lightning"], ["iPhone 8", "Lightning"], ["iPhone 8 Plus", "Lightning"], ["iPhone 7", "Lightning"], ["iPhone 7 Plus", "Lightning"], ["iPhone SE (1st Gen)", "Lightning"], ["iPhone 6S", "Lightning"], ["iPhone 6S Plus", "Lightning"], ["iPhone 6", "Lightning"], ["iPhone 6 Plus", "Lightning"], ["iPhone 5S", "Lightning"], ["iPhone 5c", "Lightning"], ["iPhone 5", "Lightning"], ["iPhone 4S", "30-pin"], ["iPhone 4", "30-pin"], ["iPhone 3GS", "30-pin"], ["iPhone 3G", "30-pin"], ["iPhone", "30-pin"]]}, {"b": "Samsung", "s": "samsung", "m": [["Galaxy S25 Ultra", "USB-C"], ["Galaxy S25", "USB-C"], ["Galaxy S24", "USB-C"], ["Galaxy A56 5G", "USB-C"], ["Galaxy A36 5G", "USB-C"], ["Galaxy A35 5G", "USB-C"], ["Galaxy A16", "USB-C"], ["Galaxy M35", "USB-C"]]}, {"b": "Vivo", "s": "vivo", "m": [["V50", "USB-C"], ["T4 5G", "USB-C"], ["Y39 5G", "USB-C"], ["Y21 5G", "USB-C"], ["Y11 5G", "USB-C"], ["Y05 4G", "USB-C"]]}, {"b": "OPPO", "s": "oppo", "m": [["Reno 14", "USB-C"], ["F29", "USB-C"], ["K14X 5G", "USB-C"], ["A6 5G", "USB-C"], ["A6S 5G", "USB-C"], ["A6X 5G", "USB-C"], ["A6C 4G", "USB-C"]]}, {"b": "Realme", "s": "realme", "m": [["14 Pro", "USB-C"], ["P3 5G", "USB-C"], ["Narzo 80", "USB-C"], ["C83 5G", "USB-C"], ["C75", "USB-C"]]}, {"b": "Redmi", "s": "redmi", "m": [["Note 14 Pro", "USB-C"], ["Note 14 5G", "USB-C"], ["14C", "USB-C"], ["13C", "USB-C"], ["A7", "USB-C"]]}, {"b": "POCO", "s": "poco", "m": [["X7 Pro", "USB-C"], ["M7", "USB-C"], ["C85 5G", "USB-C"], ["C85X 5G", "USB-C"], ["C81 4G", "USB-C"]]}, {"b": "Motorola", "s": "motorola", "m": [["Edge 60 Fusion", "USB-C"], ["G77 Power 5G", "USB-C"], ["G37 Power 5G", "USB-C"], ["G37 5G", "USB-C"], ["G06 Power 4G", "USB-C"]]}, {"b": "Nothing", "s": "nothing", "m": [["Phone (4a)", "USB-C"], ["Phone (4b) 5G", "USB-C"], ["Phone (3a)", "USB-C"], ["CMF Phone 2", "USB-C"]]}, {"b": "OnePlus", "s": "oneplus", "m": [["13", "USB-C"], ["13R", "USB-C"], ["Nord 5", "USB-C"], ["Nord CE5", "USB-C"]]}, {"b": "Google", "s": "google", "m": [["Pixel 10a", "USB-C"], ["Pixel 10", "USB-C"], ["Pixel 9a", "USB-C"], ["Pixel 9 Pro", "USB-C"]]}, {"b": "Infinix", "s": "infinix", "m": [["GT 30", "USB-C"], ["Note 50x", "USB-C"], ["Hot 70 Pro 5G", "USB-C"], ["Smart 20", "USB-C"]]}, {"b": "Tecno", "s": "tecno", "m": [["Pova 7", "USB-C"], ["Spark 40", "USB-C"], ["Spark Go 3", "USB-C"]]}], FIT = [{"id": "glass", "i": "glass", "n": "Tempered glass (plain)", "d": ["Clear screen protection for your model.", "உங்கள் மாடலுக்கான தெளிவான திரை பாதுகாப்பு."]}, {"id": "case", "i": "case", "n": "Transparent case", "d": ["Clear back case for your model.", "உங்கள் மாடலுக்கான தெளிவான பின் கேஸ்."]}, {"id": "smoke", "i": "smoke", "n": "Smoke case", "d": ["A darker, smoky clear case.", "அடர் புகை நிறத்தில் தெளிவான கேஸ்."]}, {"id": "carp", "i": "carprint", "n": "Printed case, Car theme", "d": ["Printed case with a sports car design.", "ஸ்போர்ட்ஸ் கார் டிசைனுடன் பிரிண்டட் கேஸ்."]}, {"id": "skin", "i": "skin", "n": "Printed mobile skin", "d": ["Printed designs cut for your model.", "உங்கள் மாடலுக்கு வெட்டப்பட்ட அச்சிடப்பட்ட டிசைன்கள்."]}, {"id": "lens", "i": "lens", "n": "Camera protector", "d": ["Protects the camera lens from scratches.", "கேமரா லென்ஸை கீறல்களிலிருந்து காக்கும்."]}, {"id": "zg", "img": "img/zx-glass.jpg", "n": "ZenX Armor Glass", "d": ["Screen glass from our own ZenX range.", "எங்கள் ZenX தொகுப்பிலிருந்து திரை கிளாஸ்."]}, {"id": "zc", "img": "img/zx-case.jpg", "n": "ZenX Shield Case", "d": ["Phone case from our own ZenX range.", "எங்கள் ZenX தொகுப்பிலிருந்து போன் கேஸ்."]}], ANYP = [{"id": "charger", "i": "charger", "n": "100W charger", "d": ["Fast charging for phones and laptops.", "போன் மற்றும் லேப்டாப்புக்கு வேகமான சார்ஜிங்."]}, {"id": "cable", "i": "cable", "n": "Charging cable, C to C", "d": ["Type-C to Type-C charging cable.", "Type-C to Type-C சார்ஜிங் கேபிள்."]}, {"id": "car", "i": "car", "n": "Car charger", "d": ["Charge your phone on the road.", "பயணத்தில் போனை சார்ஜ் செய்யுங்கள்."]}, {"id": "holder", "i": "holder", "n": "Mobile holder for car", "d": ["Holds your phone safely in the car.", "காரில் போனை பாதுகாப்பாக பிடித்துக்கொள்ளும்."]}, {"id": "stand", "i": "stand", "n": "Wooden mobile stand", "d": ["A desk stand made of wood.", "மரத்தாலான மேசை ஸ்டாண்ட்."]}, {"id": "tripod", "i": "tripod", "n": "Tripod", "d": ["A steady stand for photos and videos.", "புகைப்படம், வீடியோவுக்கான நிலையான ஸ்டாண்ட்."]}, {"id": "ring", "i": "ring", "n": "Ring light", "d": ["Even light for reels and video calls.", "ரீல்ஸ், வீடியோ அழைப்புகளுக்கு சீரான வெளிச்சம்."]}], ICON = {"glass": "<rect x=\"22\" y=\"8\" width=\"36\" height=\"64\" rx=\"8\"/><rect x=\"27\" y=\"13\" width=\"26\" height=\"54\" rx=\"5\" stroke-dasharray=\"4 4\"/><rect class=\"rf\" x=\"30\" y=\"17\" width=\"14\" height=\"14\" rx=\"4\"/>", "case": "<rect x=\"22\" y=\"8\" width=\"36\" height=\"64\" rx=\"8\"/><rect class=\"r\" x=\"28\" y=\"14\" width=\"16\" height=\"16\" rx=\"5\"/><circle cx=\"36\" cy=\"22\" r=\"3.5\"/>", "skin": "<rect x=\"22\" y=\"8\" width=\"36\" height=\"64\" rx=\"8\"/><path class=\"r\" d=\"M30 24 L50 44 M30 40 L50 60 M30 56 L40 66\"/>", "lens": "<circle cx=\"40\" cy=\"40\" r=\"26\"/><circle class=\"r\" cx=\"40\" cy=\"40\" r=\"15\"/><circle cx=\"40\" cy=\"40\" r=\"5\" fill=\"currentColor\"/>", "charger": "<rect x=\"20\" y=\"24\" width=\"40\" height=\"42\" rx=\"7\"/><path d=\"M32 24 V12 M48 24 V12\"/><path class=\"r\" d=\"M44 36 L35 48 H45 L38 60\"/>", "cable": "<path d=\"M16 22 C14 56 66 26 64 58\" stroke-width=\"3\"/><rect class=\"rf\" x=\"9\" y=\"9\" width=\"14\" height=\"14\" rx=\"2\"/><rect class=\"rf\" x=\"57\" y=\"57\" width=\"14\" height=\"14\" rx=\"2\"/>", "car": "<rect x=\"26\" y=\"12\" width=\"28\" height=\"42\" rx=\"7\"/><circle class=\"r\" cx=\"40\" cy=\"30\" r=\"7\"/><path d=\"M34 54 V70 M46 54 V70\"/>", "tripod": "<rect class=\"rf\" x=\"30\" y=\"8\" width=\"20\" height=\"11\" rx=\"2\"/><path d=\"M40 19 V38 M40 38 L20 72 M40 38 V72 M40 38 L60 72\"/>", "ring": "<circle class=\"r\" cx=\"40\" cy=\"30\" r=\"21\" stroke-width=\"7\"/><circle cx=\"40\" cy=\"30\" r=\"8\"/><path d=\"M40 51 V72 M27 72 H53\"/>", "stand": "<path d=\"M14 66 H66 L60 54 H20 Z\"/><rect x=\"30\" y=\"12\" width=\"22\" height=\"42\" rx=\"3\" transform=\"rotate(10 41 33)\"/><path class=\"r\" d=\"M24 60 H56\"/>", "holder": "<rect x=\"28\" y=\"10\" width=\"24\" height=\"40\" rx=\"4\"/><path class=\"r\" d=\"M40 50 V66 M26 66 H54\"/><path d=\"M20 28 H28 M52 28 H60\"/>", "repair": "<rect x=\"24\" y=\"8\" width=\"32\" height=\"64\" rx=\"5\"/><path class=\"r\" d=\"M44 8 L38 26 L48 36 L36 54 L42 72\"/>", "pickup": "<path d=\"M14 62 H66 M22 62 V34 H46 V62 M46 44 H58 L66 54 V62\"/><circle class=\"r\" cx=\"28\" cy=\"64\" r=\"5\"/><circle class=\"r\" cx=\"56\" cy=\"64\" r=\"5\"/>", "mic": "<rect x=\"32\" y=\"10\" width=\"16\" height=\"32\" rx=\"8\"/><path d=\"M22 34 C22 50 32 56 40 56 C48 56 58 50 58 34 M40 56 V70 M30 70 H50\"/><path class=\"r\" d=\"M32 24 H48\"/>", "lav": "<rect class=\"rf\" x=\"30\" y=\"10\" width=\"20\" height=\"14\" rx=\"4\"/><path d=\"M40 24 C40 42 24 40 24 56 C24 66 40 68 40 68\"/><circle class=\"r\" cx=\"40\" cy=\"68\" r=\"5\"/>", "gimbal": "<rect x=\"28\" y=\"10\" width=\"24\" height=\"40\" rx=\"5\"/><circle class=\"r\" cx=\"40\" cy=\"30\" r=\"6\"/><path d=\"M40 50 V72 M30 72 H50 M18 20 C14 30 14 40 18 50 M62 20 C66 30 66 40 62 50\"/>", "led": "<rect x=\"12\" y=\"14\" width=\"56\" height=\"34\" rx=\"5\"/><path class=\"r\" d=\"M22 24 H58 M22 31 H58 M22 38 H58\"/><path d=\"M40 48 V72 M28 72 H52\"/>", "selfie": "<rect x=\"28\" y=\"8\" width=\"24\" height=\"36\" rx=\"4\"/><path class=\"r\" d=\"M40 44 V56\"/><rect x=\"35\" y=\"56\" width=\"10\" height=\"16\" rx=\"4\"/>", "clip": "<rect x=\"18\" y=\"28\" width=\"44\" height=\"30\" rx=\"4\"/><path class=\"r\" d=\"M30 28 V14 H50 V28\"/><path d=\"M40 58 V70\"/>", "sd": "<path d=\"M22 10 H48 L60 22 V70 H22 Z\"/><path class=\"r\" d=\"M30 20 V30 M37 20 V30 M44 20 V30\"/>", "action": "<rect x=\"14\" y=\"22\" width=\"52\" height=\"38\" rx=\"7\"/><circle class=\"r\" cx=\"40\" cy=\"41\" r=\"11\"/><circle cx=\"40\" cy=\"41\" r=\"4\" fill=\"currentColor\"/><path d=\"M20 22 V16 H34 V22\"/>", "phones": "<path d=\"M18 46 V38 C18 18 62 18 62 38 V46\"/><rect class=\"rf\" x=\"12\" y=\"44\" width=\"12\" height=\"20\" rx=\"5\"/><rect class=\"rf\" x=\"56\" y=\"44\" width=\"12\" height=\"20\" rx=\"5\"/>", "smoke": "<rect x=\"22\" y=\"8\" width=\"36\" height=\"64\" rx=\"8\"/><rect class=\"rf\" x=\"26\" y=\"12\" width=\"28\" height=\"56\" rx=\"5\" opacity=\".35\"/><rect class=\"r\" x=\"28\" y=\"14\" width=\"16\" height=\"16\" rx=\"5\"/>", "carprint": "<rect x=\"22\" y=\"8\" width=\"36\" height=\"64\" rx=\"8\"/><path class=\"r\" d=\"M27 54 Q28 49 34 48 L38 45 H44 L48 48 Q53 49 54 54 Z\"/><circle cx=\"33\" cy=\"55\" r=\"2.5\"/><circle cx=\"48\" cy=\"55\" r=\"2.5\"/>", "earbuds": "<circle cx=\"26\" cy=\"22\" r=\"9\"/><circle class=\"r\" cx=\"54\" cy=\"22\" r=\"9\"/><path d=\"M26 31 C26 50 40 52 40 70 M54 31 C54 50 40 52 40 70\"/>", "headset": "<path d=\"M18 46 V38 C18 18 62 18 62 38 V46\"/><rect class=\"rf\" x=\"12\" y=\"44\" width=\"12\" height=\"20\" rx=\"5\"/><rect class=\"rf\" x=\"56\" y=\"44\" width=\"12\" height=\"20\" rx=\"5\"/>", "laptop": "<rect x=\"16\" y=\"18\" width=\"48\" height=\"32\" rx=\"3\"/><path class=\"r\" d=\"M8 58 H72 L66 50 H14 Z\"/>", "mouse": "<rect x=\"26\" y=\"10\" width=\"28\" height=\"52\" rx=\"14\"/><path class=\"r\" d=\"M40 10 V30 M26 30 H54\"/>", "watch": "<rect x=\"26\" y=\"24\" width=\"28\" height=\"32\" rx=\"8\"/><path d=\"M32 24 L34 8 H46 L48 24 M32 56 L34 72 H46 L48 56\"/><path class=\"r\" d=\"M40 34 V40 L45 43\"/>"}, POP = [["Apple", "iPhone 15"], ["Samsung", "Galaxy A35 5G"], ["Redmi", "Note 14 5G"], ["Vivo", "Y21 5G"], ["OPPO", "A6 5G"], ["Realme", "C83 5G"], ["Motorola", "G37 5G"], ["Nothing", "Phone (4a)"]], WA = '918098844448';
  var d = document;
  var BASE = document.documentElement.getAttribute('data-base') || '';
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }
  function slug(s) { return s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function at(s) { return String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); }
  function tx(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function T(en, ta) { return '<span data-en="' + at(en) + '" data-ta="' + at(ta) + '">' + tx(en) + '</span>'; }
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WAI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20 L5.5 15.5 A8.5 8.5 0 1 1 8.5 18.5 Z"/><path d="M9 9.5 C9 12 12 15 14.5 15 L15.5 13.8 L13.8 12.8 L13 13.4 C12 13 11.2 12.2 10.8 11.2 L11.4 10.4 L10.4 8.8 Z"/></svg>';
  var st = { b: null, m: null };
  var brandBox = $('#brands'), modelBox = $('#models'), modelList = $('#modelList'), res = $('#result');
  var mq = $('#mq'), hits = $('#hits'), pop = $('#pop');
  function findBrand(s) { for (var i = 0; i < DATA.length; i++) if (DATA[i].s === s) return DATA[i]; return null; }
  function wa(msg) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg); }
  function refresh() { if (window.AXESS) window.AXESS.refresh(); }
  function setHash(h) { try { if (location.hash !== '#' + h) location.hash = h; } catch (e) {} }

  function mchip(brand, model, pressed, label) {
    return '<button type="button" class="mchip" data-b="' + at(brand.s) + '" data-m="' + at(model[0]) + '" aria-pressed="' + (pressed ? 'true' : 'false') + '">' + tx(label || model[0]) + '</button>';
  }
  var ta = d.documentElement.getAttribute('lang') === 'ta';
  var msel = $('#msel'), mgo = $('#mgo');
  function fillSelect() {
    if (!msel) return;
    if (!st.b) { msel.innerHTML = '<option value="">' + (ta ? 'முதலில் பிராண்டைத் தேர்ந்தெடுங்கள்' : 'Choose a brand first') + '</option>'; msel.disabled = true; return; }
    msel.disabled = false;
    msel.innerHTML = '<option value="">' + (ta ? 'உங்கள் போன் மாடலைத் தேர்ந்தெடுங்கள்' : 'Choose your phone model') + '</option>' +
      st.b.m.map(function (m) { return '<option value="' + at(m[0]) + '"' + (st.m && st.m[0] === m[0] ? ' selected' : '') + '>' + tx(m[0]) + '</option>'; }).join('');
  }
  function draw() {
    $$('.btile', brandBox).forEach(function (b) { b.setAttribute('aria-pressed', String(!!st.b && b.getAttribute('data-b') === st.b.s)); });
    fillSelect();
    modelBox.hidden = true;
    if (st.b && st.m) renderResult(); else { res.hidden = true; res.innerHTML = ''; }
    refresh();
  }
  function card(a, label, port) {
    var name = a.n, dd = a.d;
    if (a.id === 'cable' && port !== 'USB-C') { name = port + ' cable'; dd = ['Your phone uses a ' + port + ' port. Ask us for a ' + port + ' cable.', 'உங்கள் போனில் ' + port + ' போர்ட் உள்ளது. ' + port + ' கேபிள் பற்றி கேளுங்கள்.']; }
    var msg = 'Hi AXESS, I need ' + name + ' for ' + label + '. Please share price and stock.';
    var pic = a.img ? '<div class="pic"><img src="' + BASE + a.img + '" alt="" width="640" height="640" loading="lazy"></div>'
      : '<div class="pic"><svg class="ico" viewBox="0 0 80 80" aria-hidden="true">' + ICON[a.i] + '</svg></div>';
    return '<article class="card' + (a.img ? ' zx' : '') + '">' + pic + '<div class="bd"><h3>' + tx(name) + '</h3><p>' + T(dd[0], dd[1]) + '</p>' +
      '<a class="btn wa sm" href="' + wa(msg) + '" target="_blank" rel="noopener">' + WAI + T('Check price and stock', 'விலை, ஸ்டாக் பார்க்க') + '</a></div></article>';
  }
  function renderResult() {
    var label = st.b.b + ' ' + st.m[0], port = st.m[1];
    var h = '<div class="top2"><div><h2>' + T('Accessories for ', '') + tx(label) + T('', ' க்கான ஆக்சசரீஸ்') + '</h2>' +
      '<div class="badges"><span class="badge">' + T('Charging port: ', 'சார்ஜிங் போர்ட்: ') + tx(port) + '</span></div></div>' +
      '<a class="btn wa" href="' + wa('Hi AXESS, I have a ' + label + '. What accessories do you have for it?') + '" target="_blank" rel="noopener">' + WAI + T('Ask about this model', 'இந்த மாடல் பற்றி கேளுங்கள்') + '</a></div>';
    h += '<h3 class="g">' + T('Made for your model', 'உங்கள் மாடலுக்காக') + '</h3><div class="grid">' + FIT.map(function (a) { return card(a, label, port); }).join('') + '</div>';
    h += '<p class="hint">' + T('We confirm the exact fit on WhatsApp.', 'பொருத்தம் சரியாக உள்ளதா என்று வாட்ஸ்அப்பில் உறுதி செய்வோம்.') + '</p>';
    h += '<h3 class="g">' + T('Works with any phone', 'எந்த போனுக்கும் பொருந்தும்') + '</h3><div class="grid">' + ANYP.map(function (a) { return card(a, label, port); }).join('') + '</div>';
    res.innerHTML = h; res.hidden = false;
  }
  function pick(bs, model, scroll) {
    var b = findBrand(bs); if (!b) return;
    st.b = b; st.m = null;
    if (model) for (var i = 0; i < b.m.length; i++) if (b.m[i][0] === model) st.m = b.m[i];
    setHash(st.m ? b.s + '-' + slug(st.m[0]) : b.s);
    draw();
    var tgt = st.m ? res : (msel || modelBox);
    if (scroll) tgt.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }
  function fromHash() {
    var h = (location.hash || '').replace('#', '').toLowerCase();
    if (!h) { st.b = null; st.m = null; draw(); return; }
    for (var i = 0; i < DATA.length; i++) {
      var b = DATA[i];
      if (h === b.s) { st.b = b; st.m = null; draw(); return; }
      if (h.indexOf(b.s + '-') === 0) for (var j = 0; j < b.m.length; j++) if (b.s + '-' + slug(b.m[j][0]) === h) { st.b = b; st.m = b.m[j]; draw(); return; }
    }
  }
  brandBox.addEventListener('click', function (e) { var t = e.target.closest('.btile'); if (t) pick(t.getAttribute('data-b'), null, true); });
  d.addEventListener('click', function (e) { var t = e.target.closest('.mchip'); if (t) pick(t.getAttribute('data-b'), t.getAttribute('data-m'), true); });
  var PHONE = '<svg viewBox="0 0 40 64" aria-hidden="true"><rect x="6" y="3" width="28" height="58" rx="6"/><rect x="11" y="8" width="11" height="11" rx="3"/><circle class="f" cx="16.5" cy="13.5" r="2.4"/></svg>';
  pop.innerHTML = POP.map(function (p) {
    var b = null; DATA.forEach(function (x) { if (x.b === p[0]) b = x; });
    var m = b.m.filter(function (z) { return z[0] === p[1]; })[0];
    return '<button type="button" class="mchip pm" data-b="' + at(b.s) + '" data-m="' + at(m[0]) + '" aria-pressed="false">' + PHONE + '<b>' + tx(p[0] + ' ' + m[0]) + '</b><small>' + (ta ? 'ஆக்சசரீஸ் பார்க்க' : 'See accessories') + '</small></button>';
  }).join('');
  if (mgo) mgo.addEventListener('click', function () {
    if (!st.b) { var f = $('.btile', brandBox); if (f) f.focus(); return; }
    if (msel && msel.value) pick(st.b.s, msel.value, true); else if (msel) msel.focus();
  });
  if (msel) msel.addEventListener('change', function () { if (st.b && msel.value) pick(st.b.s, msel.value, false); });
  function search() {
    var q = (mq.value || '').toLowerCase().trim();
    if (q.length < 2) { hits.innerHTML = ''; return; }
    var toks = q.split(/\s+/), out = [];
    DATA.forEach(function (b) { b.m.forEach(function (m) {
      var s = (b.b + ' ' + m[0]).toLowerCase();
      if (toks.every(function (t) { return s.indexOf(t) > -1; })) out.push(mchip(b, m, false, b.b + ' ' + m[0]));
    }); });
    hits.innerHTML = out.length ? '<div class="mchips">' + out.slice(0, 14).join('') + '</div>' :
      '<div class="nomodel">' + T('Not in our list yet. Tell us your model on WhatsApp and we will check.', 'எங்கள் பட்டியலில் இன்னும் இல்லை. உங்கள் மாடலை வாட்ஸ்அப்பில் சொல்லுங்கள், பார்த்துச் சொல்கிறோம்.') +
      '<div class="cta"><a class="btn wa sm" href="' + wa('Hi AXESS, my phone model is ' + mq.value + '. What accessories do you have?') + '" target="_blank" rel="noopener">' + WAI + T('WhatsApp us your model', 'மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள்') + '</a></div></div>';
    refresh();
  }
  mq.addEventListener('input', search);
  window.addEventListener('hashchange', fromHash);
  fromHash();
})();
