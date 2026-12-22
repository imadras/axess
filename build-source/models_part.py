# ---------------------------------------------------------------- phone model finder (mockup)
# exec'd from build.py, so it shares its globals (T, e, wa, head, header, footer, phero, write, I80, WAI ...)
import re


def slug(x):
    return re.sub(r'[^a-z0-9]+', '-', x.lower()).strip('-')


def mk(names, lightning=(), pin30=()):
    return [[n, 'Lightning' if n in lightning else '30-pin' if n in pin30 else 'USB-C'] for n in names]


# iPhone list matches the device list on imadras.com/service (Dec 21, 2026), newest first
IPHONES = ['iPhone Duo', 'iPhone 18 Pro Max', 'iPhone 18 Pro', 'iPhone 17e', 'iPhone 17 Pro Max', 'iPhone 17 Pro', 'iPhone 17',
           'iPhone Air', 'iPhone 16e', 'iPhone 16 Pro Max', 'iPhone 16 Pro', 'iPhone 16 Plus', 'iPhone 16',
           'iPhone 15 Pro Max', 'iPhone 15 Pro', 'iPhone 15 Plus', 'iPhone 15',
           'iPhone 14 Pro Max', 'iPhone 14 Pro', 'iPhone 14 Plus', 'iPhone 14', 'iPhone SE (3rd Gen)',
           'iPhone 13 Pro Max', 'iPhone 13 Pro', 'iPhone 13', 'iPhone 13 mini',
           'iPhone 12 Pro Max', 'iPhone 12 Pro', 'iPhone 12', 'iPhone 12 mini', 'iPhone SE (2nd Gen)',
           'iPhone 11 Pro', 'iPhone 11 Pro Max', 'iPhone 11', 'iPhone XS', 'iPhone XS Max', 'iPhone XR', 'iPhone X',
           'iPhone 8', 'iPhone 8 Plus', 'iPhone 7', 'iPhone 7 Plus', 'iPhone SE (1st Gen)', 'iPhone 6S', 'iPhone 6S Plus',
           'iPhone 6', 'iPhone 6 Plus', 'iPhone 5S', 'iPhone 5c', 'iPhone 5', 'iPhone 4S', 'iPhone 4', 'iPhone 3GS', 'iPhone 3G', 'iPhone']
IPHONE_PIN30 = ('iPhone 4S', 'iPhone 4', 'iPhone 3GS', 'iPhone 3G', 'iPhone')
IPHONE_LIGHTNING = tuple(IPHONES[IPHONES.index('iPhone 14 Pro Max'):IPHONES.index('iPhone 4S')])


BRANDS = [
    ('Apple', mk(IPHONES, IPHONE_LIGHTNING, IPHONE_PIN30)),
    ('Samsung', mk(['Galaxy S25 Ultra', 'Galaxy S25', 'Galaxy S24', 'Galaxy A56 5G', 'Galaxy A36 5G', 'Galaxy A35 5G', 'Galaxy A16', 'Galaxy M35'])),
    ('Vivo', mk(['V50', 'T4 5G', 'Y39 5G', 'Y21 5G', 'Y11 5G', 'Y05 4G'])),
    ('OPPO', mk(['Reno 14', 'F29', 'K14X 5G', 'A6 5G', 'A6S 5G', 'A6X 5G', 'A6C 4G'])),
    ('Realme', mk(['14 Pro', 'P3 5G', 'Narzo 80', 'C83 5G', 'C75'])),
    ('Redmi', mk(['Note 14 Pro', 'Note 14 5G', '14C', '13C', 'A7'])),
    ('POCO', mk(['X7 Pro', 'M7', 'C85 5G', 'C85X 5G', 'C81 4G'])),
    ('Motorola', mk(['Edge 60 Fusion', 'G77 Power 5G', 'G37 Power 5G', 'G37 5G', 'G06 Power 4G'])),
    ('Nothing', mk(['Phone (4a)', 'Phone (4b) 5G', 'Phone (3a)', 'CMF Phone 2'])),
    ('OnePlus', mk(['13', '13R', 'Nord 5', 'Nord CE5'])),
    ('Google', mk(['Pixel 10a', 'Pixel 10', 'Pixel 9a', 'Pixel 9 Pro'])),
    ('Infinix', mk(['GT 30', 'Note 50x', 'Hot 70 Pro 5G', 'Smart 20'])),
    ('Tecno', mk(['Pova 7', 'Spark 40', 'Spark Go 3'])),
]
POPULAR = [('Apple', 'iPhone 15'), ('Samsung', 'Galaxy A35 5G'), ('Redmi', 'Note 14 5G'), ('Vivo', 'Y21 5G'),
           ('OPPO', 'A6 5G'), ('Realme', 'C83 5G'), ('Motorola', 'G37 5G'), ('Nothing', 'Phone (4a)')]
FIT = [
    {'id': 'glass', 'i': 'glass', 'n': 'Tempered glass (plain)', 'd': ['Clear screen protection for your model.', 'உங்கள் மாடலுக்கான தெளிவான திரை பாதுகாப்பு.']},
    {'id': 'case', 'i': 'case', 'n': 'Transparent case', 'd': ['Clear back case for your model.', 'உங்கள் மாடலுக்கான தெளிவான பின் கேஸ்.']},
    {'id': 'smoke', 'i': 'smoke', 'n': 'Smoke case', 'd': ['A darker, smoky clear case.', 'அடர் புகை நிறத்தில் தெளிவான கேஸ்.']},
    {'id': 'carp', 'i': 'carprint', 'n': 'Printed case, Car theme', 'd': ['Printed case with a sports car design.', 'ஸ்போர்ட்ஸ் கார் டிசைனுடன் பிரிண்டட் கேஸ்.']},
    {'id': 'skin', 'i': 'skin', 'n': 'Printed mobile skin', 'd': ['Printed designs cut for your model.', 'உங்கள் மாடலுக்கு வெட்டப்பட்ட அச்சிடப்பட்ட டிசைன்கள்.']},
    {'id': 'lens', 'i': 'lens', 'n': 'Camera protector', 'd': ['Protects the camera lens from scratches.', 'கேமரா லென்ஸை கீறல்களிலிருந்து காக்கும்.']},
    {'id': 'zg', 'img': 'img/zx-glass.jpg', 'n': 'ZenX Armor Glass', 'd': ['Screen glass from our own ZenX range.', 'எங்கள் ZenX தொகுப்பிலிருந்து திரை கிளாஸ்.']},
    {'id': 'zc', 'img': 'img/zx-case.jpg', 'n': 'ZenX Shield Case', 'd': ['Phone case from our own ZenX range.', 'எங்கள் ZenX தொகுப்பிலிருந்து போன் கேஸ்.']},
]
ANYP = [
    {'id': 'charger', 'i': 'charger', 'n': '100W charger', 'd': ['Fast charging for phones and laptops.', 'போன் மற்றும் லேப்டாப்புக்கு வேகமான சார்ஜிங்.']},
    {'id': 'cable', 'i': 'cable', 'n': 'Charging cable, C to C', 'd': ['Type-C to Type-C charging cable.', 'Type-C to Type-C சார்ஜிங் கேபிள்.']},
    {'id': 'car', 'i': 'car', 'n': 'Car charger', 'd': ['Charge your phone on the road.', 'பயணத்தில் போனை சார்ஜ் செய்யுங்கள்.']},
    {'id': 'holder', 'i': 'holder', 'n': 'Mobile holder for car', 'd': ['Holds your phone safely in the car.', 'காரில் போனை பாதுகாப்பாக பிடித்துக்கொள்ளும்.']},
    {'id': 'stand', 'i': 'stand', 'n': 'Wooden mobile stand', 'd': ['A desk stand made of wood.', 'மரத்தாலான மேசை ஸ்டாண்ட்.']},
    {'id': 'tripod', 'i': 'tripod', 'n': 'Tripod', 'd': ['A steady stand for photos and videos.', 'புகைப்படம், வீடியோவுக்கான நிலையான ஸ்டாண்ட்.']},
    {'id': 'ring', 'i': 'ring', 'n': 'Ring light', 'd': ['Even light for reels and video calls.', 'ரீல்ஸ், வீடியோ அழைப்புகளுக்கு சீரான வெளிச்சம்.']},
]

MODELS_JS = r"""(function () {
  var DATA = __DATA__, FIT = __FIT__, ANYP = __ANYP__, ICON = __ICON__, POP = __POP__, WA = '__WA__';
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
"""


# tile label when it should differ from the brand name (you asked for iPhone text, no Apple logo)
BRAND_LABEL = {'apple': 'iPhone'}
BRAND_LOGO = {'samsung': 'samsung', 'vivo': 'vivo', 'oppo': 'oppo', 'realme': 'realme', 'poco': 'poco',
              'motorola': 'motorola', 'nothing': 'nothing', 'oneplus': 'oneplus', 'google': 'google', 'tecno': 'tecno'}


def finder_block():
    tiles = ''
    for b, mm in BRANDS:
        s = slug(b)
        nm = BRAND_LABEL.get(s, b)
        lg = (f'<span class="lg"><img src="img/brands/color/{BRAND_LOGO[s]}.png" alt="" loading="lazy"></span>' if s in BRAND_LOGO
              else f'<span class="lg txt">{e(nm)}</span>')
        tiles += f'<button type="button" class="btile" data-b="{s}" aria-pressed="false" aria-label="{e(nm)}">{lg}<span class="bn">{e(nm)}</span></button>'
    return f'''<section class="sec fx"><div class="wrap"><div class="selbox">
<h2 class="s" id="selH">{T('Select your phone', 'உங்கள் போனைத் தேர்ந்தெடுங்கள்')}</h2>
<p class="hint" style="margin:14px 0 8px">{T('1. Choose your brand', '1. பிராண்டைத் தேர்ந்தெடுங்கள்')}</p>
<div class="brandgrid" id="brands">{tiles}</div>
<p class="hint" style="margin:22px 0 8px">{T('2. Choose your model', '2. மாடலைத் தேர்ந்தெடுங்கள்')}</p>
<div class="selrow"><select id="msel" aria-label="Choose your phone model" disabled><option value="">Choose a brand first</option></select>
<button type="button" class="btn fill" id="mgo">{T('Find accessories', 'ஆக்சசரீஸ் தேட')}</button></div>
<p class="hint" style="margin:22px 0 8px">{T('Or type your model', 'அல்லது மாடலை டைப் செய்யுங்கள்')}</p>
<div class="msearch"><input class="search" id="mq" type="search" placeholder="For example A35 or iPhone 15" data-en-ph="For example A35 or iPhone 15" data-ta-ph="உதாரணம்: A35 அல்லது iPhone 15" aria-label="Search your phone model" autocomplete="off"></div>
<div class="hits" id="hits" aria-live="polite"></div></div>

<h2 class="s pmh" id="pmH">{T('Popular models', 'பிரபலமான மாடல்கள்')}</h2>
<div class="pmgrid" id="pop"></div>

<div class="block" id="models" hidden><h2 class="s">{T('Choose your model', 'உங்கள் மாடலைத் தேர்ந்தெடுங்கள்')}: <span id="brandName"></span></h2>
<div class="mchips" id="modelList"></div></div>
<div class="block" id="result" hidden></div>
<div class="panel" style="margin-top:34px"><h3>{T('Cannot find your model?', 'உங்கள் மாடல் கிடைக்கவில்லையா?')}</h3><p>{T('Send the brand and model on WhatsApp. We check what we have and reply with price and stock.', 'பிராண்ட், மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள். எங்களிடம் உள்ளதை பார்த்து விலை, ஸ்டாக்குடன் பதிலளிப்போம்.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, my phone model is: ')}" target="_blank" rel="noopener">{WAI}{T('WhatsApp us your model', 'மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள்')}</a></div></div>
</div></section>
'''


def build_models():
    data = [{'b': b, 's': slug(b), 'm': m} for b, m in BRANDS]
    js = (MODELS_JS.replace('__DATA__', json.dumps(data, ensure_ascii=False))
          .replace('__FIT__', json.dumps(FIT, ensure_ascii=False))
          .replace('__ANYP__', json.dumps(ANYP, ensure_ascii=False))
          .replace('__ICON__', json.dumps(I80))
          .replace('__POP__', json.dumps(POPULAR))
          .replace('__WA__', WA))
    write('models.js', js)
    b = head('Find Accessories for Your Phone Model | AXESS Perambalur',
             'Choose your phone brand and model to see the tempered glass, cases, skins, chargers and other accessories available at AXESS Perambalur. Check price and stock on WhatsApp.',
             'models.html',
             'Mockup of a phone model finder for a mobile accessories shop. A visitor picks a brand, then a model, or types a model name, and sees the accessories that fit that model plus accessories that work with any phone, each with a WhatsApp button. Uses sample brands and models. Dark copper design, English and Tamil.')
    b += header('models.html')
    b += phero('Phone models', 'போன் மாடல்', 'Find accessories for your phone', 'உங்கள் போனுக்கான ஆக்சசரீஸ்',
               'Choose your brand and model. We show what fits, then you check price and stock on WhatsApp.',
               'பிராண்ட், மாடலைத் தேர்ந்தெடுங்கள். எது பொருந்தும் என்று காட்டுவோம், பிறகு விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் பாருங்கள்.')

    b += finder_block() + f'<script src="models.js?v={ASSET_V}"></script>\n'
    b += footer(True)
    write('models.html', b)
