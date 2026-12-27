# ---------------------------------------------------------------- one page per phone still on sale (for Google)
# exec'd from build.py after the other parts, so it shares their globals (T, e, wa, head, header, footer, write, WAI, SITE ...).
# The finder on the home page and models.html works inside the page, so Google cannot see its phones.
# These plain pages, <id>-accessories.html in English and ta/<id>-accessories.html in Tamil, give Google one page per phone.
# Which phones get a page: every phone flagged n (the maker still sells it new in India) and every phone XMOBILES still lists in stock.
# The data comes from phones.js and the accessory pictures from finder.js, read with node, so the pages always match the finder.
import subprocess

_NODE = r'''
global.window = {};
require(process.argv[1] + '/phones.js');
const fs = require('fs');
const src = fs.readFileSync(process.argv[1] + '/finder.js', 'utf8');
const m = src.match(/var IC = (\{[\s\S]*?\n  \});/);
const IC = m ? eval('(' + m[1] + ')') : {};
process.stdout.write(JSON.stringify({D: window.AXESS_DATA, IC}));
'''

PORT_N = {'C': 'USB-C', 'L': 'Lightning', 'M': 'Micro-USB', '?': 'USB'}
CABLE_N = {'C': 'USB-C to USB-C', 'L': 'USB-C to Lightning', 'M': 'Micro-USB', '?': 'Charging'}


def _phone_data():
    out = subprocess.run(['node', '-e', _NODE, OUT], capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    return j['D'], j['IC']


def _phones(D):
    BR = {b[0]: b[1] for b in D['BRANDS']}
    by = {}
    for r in D['PHONES']:
        img = r[7] if len(r) > 7 else ''
        p = {'b': r[0], 'n': r[1], 'y': r[2], 'id': r[3], 'p': r[4], 'w': r[5], 'f': r[6] or '', 'cr': (r[8] if len(r) > 8 else '') or '',
             'tm': True, 'x': [], 'no': []}
        p['img'] = f'img/phones/own/{p["id"]}.webp' if img == 'own' else '' if img == '-' else img or f'img/phones/{p["id"]}.webp'
        by[p['id']] = p
    for a in D.get('ADD') or []:
        old = by.get(a['id'])
        p = {'b': a['b'], 'n': a['n'], 'y': a.get('y', 0), 'id': a['id'], 'p': a.get('p', 'C'), 'w': a.get('w', 0), 'f': a.get('f', ''),
             'cr': a.get('cr', ''), 'x': a.get('x', []), 'no': a.get('no', []), 'tm': bool(old) and 'u' not in a.get('f', '')}
        p['img'] = a.get('img') or (old and old['img']) or f'img/phones/{a["id"]}.webp'
        by[a['id']] = p
    for p in by.values():
        first = BR[p['b']].split(' ')[0].lower()
        p['label'] = ('' if p['b'] == 'apple' or p['n'].lower().startswith(first) else BR[p['b']] + ' ') + p['n']
        if p['b'] == 'samsung' and not p['n'].startswith('Samsung'):
            p['label'] = 'Samsung ' + p['n']
        p['soon'] = 'u' in p['f']
    return by, BR


def _has(p, tok):
    neg = tok.startswith('!')
    tok = tok.lstrip('!')
    ok = False
    for t in tok.split('|'):
        if t in ('C', 'L', 'M'):
            ok = ok or p['p'] == t
        elif t == 'fold':
            ok = ok or bool(re.search('[FV]', p['f']))
        else:
            ok = ok or t in p['f']
    return not ok if neg else ok


def _fits(p, a):
    if a['id'] in p['no']:
        return False
    if a['id'] in p['x']:
        return True
    return all(_has(p, t) for t in (a.get('fit') or '').split())


def _fill(s, p):
    return s.replace('{W}', str(p['w'])).replace('{PORT}', PORT_N[p['p']]).replace('{CABLE}', CABLE_N[p['p']])


def _acc_name(a, p):
    n = a['nf'] if re.search('[FV]', p['f']) and a.get('nf') else a['n0'] if not p['w'] and a.get('n0') else a['n']
    if a['id'] == 'charger' and p['b'] == 'apple':
        n = ['USB-C power adapter (20W or more)', 'USB-C பவர் அடாப்டர் (20W அல்லது அதிகம்)']
    return _fill(n[0], p), _fill(n[1] if len(n) > 1 else n[0], p)


def _acc_line(a, p):
    d = a['d0'] if not p['w'] and a.get('d0') else a['d']
    if a['id'] == 'charger' and p['b'] == 'apple':
        d = ['Fast charges your iPhone. Apple and good PD chargers.', 'உங்கள் iPhone-ஐ வேகமாக சார்ஜ் செய்யும். Apple, நல்ல PD சார்ஜர்கள்.']
    elif a['id'] == 'charger' and p['w'] > 45:
        d = ['Your phone charges at up to {W}W with its own brand charger. We have the original and good PD chargers.',
             'உங்கள் போன் அதன் சொந்த சார்ஜரில் {W}W வரை சார்ஜ் ஆகும். ஒரிஜினல், நல்ல PD சார்ஜர்கள் உண்டு.']
    return _fill(d[0], p), _fill(d[1] if len(d) > 1 else d[0], p)


def phone_page_path(pid):
    return f'{pid}-accessories.html'


def _buy(D, p):
    X = D.get('XMOBILES')
    if not X:
        return ''
    pg_ = (X.get('pages') or {}).get(p['id'])
    if pg_ and p['id'] in (X.get('live') or []):
        href = X['site'] + pg_
    elif p['soon'] or 'n' in p['f']:
        href = f'https://wa.me/{X["wa"]}?text=' + urllib.parse.quote(f'Hi XMOBILES, I want to buy the {p["label"]}. Is it available? Please share the price.')
    else:
        return ''
    return f'<a class="pfbuy" href="{e(href)}" target="_blank" rel="noopener">{T("Want this phone? Buy it at XMOBILES ↗", "இந்த போன் வேண்டுமா? XMOBILES-இல் வாங்கலாம் ↗")}</a>'


def _facts(p):
    f = [(f'Charging port: {PORT_N[p["p"]]}', f'சார்ஜிங் போர்ட்: {PORT_N[p["p"]]}')]
    if p['w']:
        f.append((f'Charging up to {p["w"]}W', f'சார்ஜிங்: {p["w"]}W'))
    if 'j' in p['f']:
        f.append(('3.5mm jack', '3.5mm ஜாக் உண்டு'))
    if 'm' in p['f']:
        f.append(('MagSafe', 'MagSafe'))
    elif 'q' in p['f']:
        f.append(('Wireless charging', 'வயர்லெஸ் சார்ஜிங்'))
    if 's' in p['f']:
        f.append(('Memory card slot', 'மெமரி கார்டு போடலாம்'))
    if 'F' in p['f']:
        f.append(('Folding phone', 'மடிக்கும் போன்'))
    elif 'V' in p['f']:
        f.append(('Flip phone', 'ஃபிளிப் போன்'))
    return f


def _faq(p, accs):
    L = p['label']
    port = PORT_N[p['p']]
    ids = {a['id'] for a in accs}
    q = []
    if p['b'] == 'apple':
        q.append((f'Which charger is right for the {L}?', f'{L} க்கு எந்த சார்ஜர் சரி?',
                  f'A USB-C power adapter of 20W or more charges the {L} fast. We have Apple and good PD chargers at AXESS, New Bus Stand, Perambalur.',
                  f'20W அல்லது அதற்கு மேற்பட்ட USB-C பவர் அடாப்டர் {L} ஐ வேகமாக சார்ஜ் செய்யும். பெரம்பலூர் புதிய பேருந்து நிலையம் AXESS-இல் Apple, நல்ல PD சார்ஜர்கள் உண்டு.'))
    elif p['w']:
        q.append((f'Which charger is right for the {L}?', f'{L} க்கு எந்த சார்ஜர் சரி?',
                  f'The {L} charges at up to {p["w"]}W through its {port} port. Bring the phone or send the model on WhatsApp and we match the right charger and cable.',
                  f'{L} அதன் {port} போர்ட் வழியாக {p["w"]}W வரை சார்ஜ் ஆகும். போனைக் கொண்டு வாருங்கள் அல்லது மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள், சரியான சார்ஜர், கேபிளைத் தருவோம்.'))
    else:
        q.append((f'Which charging cable does the {L} use?', f'{L} க்கு எந்த சார்ஜிங் கேபிள்?',
                  f'The {L} has a {port} port, so it takes a {CABLE_N[p["p"]]} cable. We have 1m and 2m cables and matching chargers.',
                  f'{L} இல் {port} போர்ட் உள்ளது, அதனால் {CABLE_N[p["p"]]} கேபிள் தேவை. 1m, 2m கேபிள்களும் பொருத்தமான சார்ஜர்களும் உண்டு.'))
    if 'j' in p['f']:
        q.append((f'Does the {L} have a headphone jack?', f'{L} இல் ஹெட்போன் ஜாக் உண்டா?',
                  f'Yes. The {L} has a 3.5mm jack, so normal wired earphones work. We also have Bluetooth earbuds and neckbands.',
                  f'உண்டு. {L} இல் 3.5mm ஜாக் உள்ளது, சாதாரண வயர் இயர்போன் வேலை செய்யும். புளூடூத் இயர்பட்ஸ், நெக்பேண்டும் உண்டு.'))
    elif p['p'] in ('C', 'L'):
        q.append((f'Does the {L} have a headphone jack?', f'{L} இல் ஹெட்போன் ஜாக் உண்டா?',
                  f'No. Use {port} earphones, a {port} to 3.5mm adapter for your old earphones, or Bluetooth earbuds. We have all three.',
                  f'இல்லை. {port} இயர்போன், பழைய இயர்போனுக்கு {port} to 3.5mm அடாப்டர், அல்லது புளூடூத் இயர்பட்ஸ் பயன்படுத்தலாம். மூன்றும் எங்களிடம் உண்டு.'))
    if 'sd' in ids:
        q.append((f'Can I add a memory card to the {L}?', f'{L} இல் மெமரி கார்டு போடலாமா?',
                  f'Yes. The {L} takes a microSD card. We have memory cards and Type-C pen drives.',
                  f'போடலாம். {L} microSD கார்டை ஏற்கும். மெமரி கார்டு, Type-C பென் டிரைவ் உண்டு.'))
    q.append((f'Where can I buy {L} accessories in Perambalur?', f'பெரம்பலூரில் {L} ஆக்சசரீஸ் எங்கே வாங்கலாம்?',
              f'At AXESS, first floor, New Municipal Building, New Bus Stand, Perambalur. Open daily 9:30 AM to 9:30 PM. Check price and stock on WhatsApp first, and we can deliver locally.',
              f'பெரம்பலூர் புதிய பேருந்து நிலையம், புதிய நகராட்சி கட்டடம் முதல் தளத்தில் உள்ள AXESS-இல். தினமும் காலை 9:30 முதல் இரவு 9:30 வரை. முதலில் வாட்ஸ்அப்பில் விலை, ஸ்டாக் கேளுங்கள்; உள்ளூர் டெலிவரியும் உண்டு.'))
    return q


def build_phone_pages():
    D, IC = _phone_data()
    by, BR = _phones(D)
    live = set((D.get('XMOBILES') or {}).get('live') or [])
    pages = [p for p in by.values() if not p['soon'] and ('n' in p['f'] or p['id'] in live)]
    border = {b[0]: i for i, b in enumerate(D['BRANDS'])}
    pages.sort(key=lambda p: (border[p['b']], -p['y'], p['label']))
    groups = {g[0]: (g[1], g[2]) for g in D['GROUPS']}
    made = []
    for p in pages:
        L = p['label']
        path = phone_page_path(p['id'])
        TA_TITLE[path] = f'{L} கிளாஸ், கேஸ், சார்ஜர் | AXESS பெரம்பலூர்'
        accs = [a for a in D['ACC'] if _fits(p, a)]
        cheap = [n for n, _ in (_acc_name(a, p) for a in accs)]
        w = f', a {p["w"]}W charger' if p['w'] and p['b'] != 'apple' else ''
        title = f'{L} Cases, Glass & Charger | AXESS Perambalur'
        desc = (f'Tempered glass, back cases{w}, {CABLE_N[p["p"]]} cable, earphones and more for the {L} at AXESS, '
                f'New Bus Stand, Perambalur. Check price and stock on WhatsApp.')
        bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Phone models", "item": SITE + "models.html"},
            {"@type": "ListItem", "position": 3, "name": L, "item": SITE + path}]}
        faq = _faq(p, accs)
        fq = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": c}} for a, _, c, _ in faq]}
        ld = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (bc, fq))
        b = head(title, desc, path, f'Accessories page for the {L} at a mobile accessories shop in Perambalur: screen glass, cases, chargers, cables, earphones and stands that fit this phone, each with a WhatsApp button.', ld)
        b += header('models.html')
        img = p['img']
        pic = (f'<span class="pfi"><img src="{e(img)}" alt="{e(L)}" width="280" height="280" referrerpolicy="no-referrer"></span>' if img else '')
        cr = f'<small class="pfcr">{T("Photo: ", "படம்: ")}{e(p["cr"])}</small>' if p['cr'] else ''
        badges = ''.join(f'<span class="badge">{T(a, b2)}</span>' for a, b2 in _facts(p))
        specs = (f'<a class="pfspec" href="https://tamilmobiles.com/en/{e(p["id"])}" target="_blank" rel="noopener">{T("Full specs on Tamil Mobiles ↗", "முழு விவரம்: Tamil Mobiles ↗")}</a>'
                 if p['tm'] else '')
        allmsg = f'Hi AXESS, my phone is the {L}. Please share all the accessories you have for it, with prices.'
        b += f'''<section class="phero lines"><div class="wrap">
<p class="crumb"><a href="index.html">{T('Home', 'முகப்பு')}</a> / <a href="models.html">{T('Phone models', 'போன் மாடல்')}</a> / {e(L)}</p>
<h1>{T(f'{L} accessories in Perambalur', f'பெரம்பலூரில் {L} ஆக்சசரீஸ்')}</h1>
<p>{T(f'Glass, cases, chargers and more that fit the {L}. Check price and stock on WhatsApp, then pick up at the New Bus Stand or get it delivered.', f'{L} க்கு பொருந்தும் கிளாஸ், கேஸ், சார்ஜர் மற்றும் பல. விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் கேளுங்கள்; புதிய பேருந்து நிலையத்தில் வாங்கலாம் அல்லது டெலிவரி பெறலாம்.')}</p>
</div></section>
<section class="sec pp"><div class="wrap">
<div class="pfhead"><div class="pfph">{pic}{cr}</div>
<div class="pfmeta"><h2 class="s">{T(f'What fits the {L}', f'{L} க்கு பொருந்துபவை')}</h2>
<div class="badges">{badges}</div>{specs}{_buy(D, p)}
<div class="cta"><a class="btn wa" href="{e(wa(allmsg))}" target="_blank" rel="noopener">{WAI}{T('Ask prices for all', 'எல்லாவற்றின் விலையும் கேட்க')}</a><a class="btn" href="models.html#phone-{e(p['id'])}">{T('Make a list in the phone finder', 'போன் ஃபைண்டரில் பட்டியல் செய்ய')}</a></div></div></div>
'''
        for gid, (gen, gta) in groups.items():
            items = [a for a in accs if a['g'] == gid]
            if not items:
                continue
            cards = ''
            for a in items:
                nen, nta = _acc_name(a, p)
                den, dta = _acc_line(a, p)
                one = f'Hi AXESS, I need {nen} for my {L}. Please share price and stock.'
                ico = f'<svg class="ico" viewBox="0 0 80 80" aria-hidden="true">{IC.get(a["i"]) or IC.get("case", "")}</svg>'
                cards += (f'<article class="pfa">{ico}<div><h4>{T(nen, nta)}</h4><p>{T(den, dta)}</p>'
                          f'<div class="pfab"><a class="pfask" href="{e(wa(one))}" target="_blank" rel="noopener">{WAI}{T("Ask price and stock", "விலை, ஸ்டாக் கேட்க")}</a></div></div></article>')
            b += f'<h3 class="g">{T(gen, gta)}</h3><div class="pfacc">{cards}</div>\n'
        b += '</div></section>\n'
        qa = ''.join(f'<details><summary>{T(a, a2)}</summary><p>{T(c, c2)}</p></details>' for a, a2, c, c2 in faq)
        b += f'''<section class="sec faq" aria-labelledby="ppq"><div class="wrap"><h2 class="t" id="ppq">{T(f'{L}: questions', f'{L}: கேள்விகள்')}</h2>
<div class="list">{qa}</div></div></section>
'''
        same = [o for o in pages if o['b'] == p['b'] and o['id'] != p['id']][:12]
        if same:
            links = ''.join(f'<a class="chip" href="{phone_page_path(o["id"])}">{e(o["label"])}</a>' for o in same)
            b += f'''<section class="sec pprel"><div class="wrap"><h2 class="t">{T(f'More {BR[p["b"]]} phones', f'மேலும் {BR[p["b"]]} போன்கள்')}</h2>
<div class="chips">{links}</div><p class="more"><a href="models.html#brand-{e(p['b'])}">{T(f'All {BR[p["b"]]} phones in the finder', f'ஃபைண்டரில் எல்லா {BR[p["b"]]} போன்களும்')} &rarr;</a></p></div></section>
'''
        b += footer()
        write(path, b)
        made.append(path)
    PHONE_PAGES[:] = [(p, phone_page_path(p['id'])) for p in pages]
    PAGES.extend(made)
    print(f'phone pages: {len(made)}')


PHONE_PAGES = []


def phone_index_block():
    """Plain list of every phone page, grouped by brand, for models.html (Google follows these links)."""
    if not PHONE_PAGES:
        return ''
    D, _ = _phone_data()
    BR = {b[0]: b[1] for b in D['BRANDS']}
    out, cur = '', None
    for p, path in PHONE_PAGES:
        if p['b'] != cur:
            if cur:
                out += '</div>'
            cur = p['b']
            out += f'<h3 class="g">{e(BR[cur])}</h3><div class="chips">'
        out += f'<a class="chip" href="{path}">{e(p["label"])}</a>'
    out += '</div>'
    return f'''<section class="sec pprel" aria-labelledby="ppl"><div class="wrap"><h2 class="t" id="ppl">{T('Accessories by phone', 'போன் வாரியாக ஆக்சசரீஸ்')}</h2>
<p class="lead">{T('A page for each phone on sale now. Older phones are in the finder above.', 'இப்போது விற்பனையில் உள்ள ஒவ்வொரு போனுக்கும் ஒரு பக்கம். பழைய போன்கள் மேலே உள்ள ஃபைண்டரில் உள்ளன.')}</p>
{out}</div></section>
'''
