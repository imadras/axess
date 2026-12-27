"""Refresh the phone list in phones.js from the Tamil Mobiles phone library.

Run from the AXESS site folder:
    python3 build-source/phones_update.py /path/to/tamilmobiles-website [/path/to/xmobiles-website]

What it does:
  1. reads every phone in the Tamil Mobiles library (node build-source/phones_dump.mjs),
  2. keeps Android phones from 2017 and iPhones from 2014 (iPhone 6) onwards,
  3. makes a small photo for each one in img/phones/ (from the Tamil Mobiles site's own pictures),
  4. rewrites only the block between /*PHONES*/ and /*END PHONES*/ in phones.js,
     with flag n on every phone the maker still sells in India (Tamil Mobiles' sale status, checked on the makers' India pages).
  5. reads the XMOBILES site (imadras/xmobiles-website, main branch = what is live on www.xmobiles.in) and writes, between
     /*XM*/ and /*END XM*/, which of the phones in XMOBILES.pages are still listed (linked from its Mobiles page) and
     marked In Stock. A discontinued phone keeps its "Want this phone?" button only while XMOBILES lists it in stock.
Run it again just before each publish (after pulling both repos), so discontinued phones lose the button.
Everything else in phones.js (accessories, stock, phones you added by hand) stays as you wrote it.
A photo you put yourself in img/phones/own/<id>.webp wins over the Tamil Mobiles one.
"""
import json, os, re, subprocess, sys
from PIL import Image

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TM = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(SITE, '..', 'tamilmobiles-website'))
XM = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.join(SITE, '..', 'xmobiles-website'))
FROM_YEAR, FROM_YEAR_IPHONE = 2017, 2014
THUMB = 280

dump = json.loads(subprocess.check_output(['node', os.path.join(SITE, 'build-source', 'phones_dump.mjs'), TM]))

BRAND = {'samsung': 'samsung', 'vivo': 'vivo', 'realme': 'realme', 'oppo': 'oppo', 'oneplus': 'oneplus', 'poco': 'poco',
         'motorola': 'motorola', 'iqoo': 'iqoo', 'infinix': 'infinix', 'lava': 'lava', 'nothing': 'nothing', 'google': 'google',
         'tecno': 'tecno', 'hmd': 'hmd', 'itel': 'itel', 'aiplus': 'aiplus', 'apple': 'apple'}


def brand_of(x):
    if x['key'] == 'xiaomi':
        return 'redmi' if x['name'].lower().startswith('redmi') else 'xiaomi'
    return BRAND[x['key']]


# budget phones from 2017-2018 that the library has no port for; all of these charge over micro-USB
PORT_FIX = {i: 'M' for i in ('redmi-6a redmi-6 redmi-6-pro redmi-note-6-pro moto-c tecno-camon-i tecno-camon-i-air tecno-camon-i-sky '
    'tecno-camon-i-click tecno-camon-i-twin tecno-camon-iace tecno-camon-isky-2 tecno-camon-iair2-plus tecno-camon-i2 tecno-camon-i2x '
    'tecno-camon-iclick2 tecno-i3 tecno-i3-pro tecno-i5 tecno-i5-pro tecno-i7 lava-z50 itel-a44 itel-s42 itel-a45').split()}


def port_of(x):
    if x['id'] in PORT_FIX: return PORT_FIX[x['id']]
    p = x['port'].lower()
    if 'lightning' in p: return 'L'
    if 'micro' in p: return 'M'
    if 'usb-c' in p or 'type-c' in p: return 'C'
    if x['key'] == 'apple': return 'C' if re.search(r'iPhone (1[5-9]|Air|Duo|17e)', x['name']) else 'L'
    return 'C' if x['year'] >= 2021 else '?'


def watts_of(x):
    m = re.search(r'(\d+(?:\.\d+)?)\s*W\b', x['bat'])
    return float(m.group(1)) if m else 0


def flags_of(x):
    f = ''
    if x['jack'].startswith('உண்டு'): f += 'j'
    rom = x['rom']
    if 'microSD' in rom and not re.search(r'microSD\s*இல்லை', rom): f += 's'
    wl = x['wl']
    if 'MagSa' in wl: f += 'qm'
    elif wl.startswith('உண்டு') or re.match(r'^\d+W', wl): f += 'q'
    n = x['name']
    if not wl and x['key'] == 'apple' and re.search(r'iPhone (1[2-9]|Air|Duo)', n) and '16e' not in n: f += 'qm'
    if re.search(r'Fold', n) or re.search(r'OnePlus Open|iPhone Duo', n): f += 'F'
    elif re.search(r'Flip|Razr', n, re.I): f += 'V'
    if x['sold']: f += 'n'
    return f


def thumb(src, dst):
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    im = Image.open(src).convert('RGBA')
    im.thumbnail((THUMB, THUMB), Image.LANCZOS)
    im.save(dst, 'WEBP', quality=72, method=6)


os.makedirs(os.path.join(SITE, 'img', 'phones'), exist_ok=True)
rows, seen = [], set()
for x in dump:
    if x['year'] < (FROM_YEAR_IPHONE if x['key'] == 'apple' else FROM_YEAR):
        continue
    pid = x['id']
    if pid in seen: continue
    seen.add(pid)
    img = ''  # '' = img/phones/<id>.webp
    own = os.path.join(SITE, 'img', 'phones', 'own', pid + '.webp')
    dst = os.path.join(SITE, 'img', 'phones', pid + '.webp')
    src = None
    cands = []
    if x['img'] and x['img'].startswith('/img/'):
        base = x['img'].split('|')[0]
        base = re.sub(r'\.webp$', '', base)
        cands += [TM + '/site' + base + '-s.webp', TM + '/site' + base + '.webp']
    if x['fullImg']:
        cands.append(TM + '/site' + x['fullImg'])
    for c in cands:
        if os.path.exists(c): src = c; break
    if os.path.exists(own):
        img = 'own'
    elif src:
        thumb(src, dst)
    elif x['remote']:
        img = x['remote']
    else:
        img = '-'
    row = [brand_of(x), x['name'], x['year'], pid, port_of(x), watts_of(x), flags_of(x)]
    if img or x['credit']: row.append(img)
    if x['credit']: row.append(x['credit'])
    rows.append(row)

order = {b: i for i, b in enumerate(['apple', 'samsung', 'vivo', 'iqoo', 'oppo', 'realme', 'redmi', 'xiaomi', 'poco', 'oneplus',
                                       'motorola', 'nothing', 'google', 'infinix', 'tecno', 'lava', 'itel', 'hmd', 'aiplus'])}
rows.sort(key=lambda r: (order[r[0]], -r[2]))
for r in rows:
    if isinstance(r[5], float) and r[5].is_integer(): r[5] = int(r[5])
block = '/*PHONES*/\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n/*END PHONES*/'
path = os.path.join(SITE, 'phones.js')
js = open(path, encoding='utf-8').read()
js = re.sub(r'/\*PHONES\*/.*?/\*END PHONES\*/', lambda m: block, js, flags=re.S)
open(path, 'w', encoding='utf-8').write(js)
# XMOBILES: which of its phone pages are still listed and in stock
xm = re.search(r'pages:\s*\{(.*?)\}', js, re.S)
pages = dict(re.findall(r'"([a-z0-9-]+)":\s*"([a-z0-9-]+)"', xm.group(1))) if xm else {}
live, why = [], {}
if os.path.isdir(XM) and pages:
    listing = open(os.path.join(XM, 'mobiles.html'), encoding='utf-8').read()
    for pid, pg in pages.items():
        f = os.path.join(XM, pg + '.html')
        if not os.path.exists(f): why[pid] = 'page removed'; continue
        if not re.search(r'href="/?' + re.escape(pg) + r'(\.html)?"', listing): why[pid] = 'not listed on the Mobiles page'; continue
        pills = re.findall(r'class="stock-pill[^"]*">([^<]*)', open(f, encoding='utf-8').read())
        if not any(re.search(r'in stock', t, re.I) for t in pills): why[pid] = 'not marked In Stock'; continue
        live.append(pid)
    import datetime
    xmblock = '/*XM*/ checked: "%s", live: %s, /*END XM*/' % (datetime.date.today().isoformat(), json.dumps(sorted(live)))
    js = re.sub(r'/\*XM\*/.*?/\*END XM\*/', lambda m: xmblock, js, flags=re.S)
    open(path, 'w', encoding='utf-8').write(js)
    print(len(live), 'of', len(pages), 'XMOBILES phone pages listed and in stock')
    for pid, w in why.items(): print('  XMOBILES', pages[pid] + ':', w)
else:
    print('XMOBILES site not found at', XM, '- XMOBILES stock not checked (button falls back to on-sale phones only)')
onsale = sum(1 for r in rows if 'n' in r[6])
print(onsale, 'still on sale in India,', len(rows) - onsale, 'stopped (no "Want this phone?" button)')
xm = re.search(r'pages:\s*\{(.*?)\}', js, re.S)
if xm:
    ids = re.findall(r'"([a-z0-9-]+)":', xm.group(1))
    byid = {r[3]: r for r in rows}
    for i in ids:
        if i in byid and 'n' not in byid[i][6]:
            print('  note:', byid[i][1], 'is discontinued by the maker; its button shows only while XMOBILES lists it in stock:', 'yes' if i in live else 'no')
        if i not in byid:
            print('  note: XMOBILES page for', i, 'matches no phone in the list')
print(len(rows), 'phones;', sum(1 for r in rows if len(r) > 7 and r[7].startswith('http')), 'photos load from the brand site')
