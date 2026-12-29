import html, urllib.parse, json, os, hashlib

# version tag for style.css, app.js, phones.js and finder.js, so browsers fetch fresh copies after each change
_SRC = os.path.dirname(os.path.abspath(__file__))
ASSET_V = hashlib.sha1(b''.join(open(os.path.join(_SRC, f), 'rb').read() for f in ('../style.css', '../app.js', '../phones.js', '../finder.js', 'models_part.py'))).hexdigest()[:8]

OUT = '/home/claude/site'
WA = '918098844448'
TEL = '+918098844448'
PH = '+91 80988 44448'
LANDLINE = '+91 4328 258592'
LANDTEL = '+914328258592'
EMAIL = 'info@axess.in'
MAPS = 'https://maps.app.goo.gl/uCY8r1Yg2ozZno1e7'
INSTA = 'https://www.instagram.com/axess.in/'
YT = 'https://youtube.com/@axessmobiles'
SITE = 'https://axess.in/'
RANGE = 'ZenX'          # own accessory range name: change here to rename everywhere
RANGE_SLUG = 'zenx'     # page file name for the range page
LM_EN = 'Opp to Vallalar Hotel'
LM_TA = 'வள்ளலார் ஹோட்டல் எதிரில்'
LOC_EN = 'Opp to Vallalar Hotel, First Floor, New Bus Stand, Perambalur.'
LOC_TA = 'வள்ளலார் ஹோட்டல் எதிரில், முதல் தளம், புதிய பேருந்து நிலையம், பெரம்பலூர்.'
TAG_EN = 'Mobile Accessories | Repair & Service | Gadgets'
TAG_TA = 'மொபைல் ஆக்சசரீஸ் | ரிப்பேர் & சர்வீஸ் | கேஜெட்ஸ்'


def e(s):
    return html.escape(s, quote=True)


def T(en, ta, tag='span', cls=None, extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-en="{e(en)}" data-ta="{e(ta)}"{extra}>{html.escape(en)}</{tag}>'


def wa(msg):
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(msg)


WAI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20 L5.5 15.5 A8.5 8.5 0 1 1 8.5 18.5 Z"/><path d="M9 9.5 C9 12 12 15 14.5 15 L15.5 13.8 L13.8 12.8 L13 13.4 C12 13 11.2 12.2 10.8 11.2 L11.4 10.4 L10.4 8.8 Z"/></svg>'
CALLI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4 H9 L11 9 L8.5 10.5 C9.6 12.8 11.2 14.4 13.5 15.5 L15 13 L20 15 V19 C20 19.6 19.6 20 19 20 C11 20 4 13 4 5 C4 4.4 4.4 4 5 4 Z"/></svg>'
PINI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21 C12 21 5 14 5 9 a7 7 0 0 1 14 0 c0 5 -7 12 -7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>'

I80 = {
    'glass': '<rect x="22" y="8" width="36" height="64" rx="8"/><rect x="27" y="13" width="26" height="54" rx="5" stroke-dasharray="4 4"/><rect class="rf" x="30" y="17" width="14" height="14" rx="4"/>',
    'case': '<rect x="22" y="8" width="36" height="64" rx="8"/><rect class="r" x="28" y="14" width="16" height="16" rx="5"/><circle cx="36" cy="22" r="3.5"/>',
    'skin': '<rect x="22" y="8" width="36" height="64" rx="8"/><path class="r" d="M30 24 L50 44 M30 40 L50 60 M30 56 L40 66"/>',
    'lens': '<circle cx="40" cy="40" r="26"/><circle class="r" cx="40" cy="40" r="15"/><circle cx="40" cy="40" r="5" fill="currentColor"/>',
    'charger': '<rect x="20" y="24" width="40" height="42" rx="7"/><path d="M32 24 V12 M48 24 V12"/><path class="r" d="M44 36 L35 48 H45 L38 60"/>',
    'cable': '<path d="M16 22 C14 56 66 26 64 58" stroke-width="3"/><rect class="rf" x="9" y="9" width="14" height="14" rx="2"/><rect class="rf" x="57" y="57" width="14" height="14" rx="2"/>',
    'car': '<rect x="26" y="12" width="28" height="42" rx="7"/><circle class="r" cx="40" cy="30" r="7"/><path d="M34 54 V70 M46 54 V70"/>',
    'tripod': '<rect class="rf" x="30" y="8" width="20" height="11" rx="2"/><path d="M40 19 V38 M40 38 L20 72 M40 38 V72 M40 38 L60 72"/>',
    'ring': '<circle class="r" cx="40" cy="30" r="21" stroke-width="7"/><circle cx="40" cy="30" r="8"/><path d="M40 51 V72 M27 72 H53"/>',
    'stand': '<path d="M14 66 H66 L60 54 H20 Z"/><rect x="30" y="12" width="22" height="42" rx="3" transform="rotate(10 41 33)"/><path class="r" d="M24 60 H56"/>',
    'holder': '<rect x="28" y="10" width="24" height="40" rx="4"/><path class="r" d="M40 50 V66 M26 66 H54"/><path d="M20 28 H28 M52 28 H60"/>',
    'repair': '<rect x="24" y="8" width="32" height="64" rx="5"/><path class="r" d="M44 8 L38 26 L48 36 L36 54 L42 72"/>',
    'pickup': '<path d="M14 62 H66 M22 62 V34 H46 V62 M46 44 H58 L66 54 V62"/><circle class="r" cx="28" cy="64" r="5"/><circle class="r" cx="56" cy="64" r="5"/>',
}
I24 = {
    'display': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M13 3 L11 9 L14 12 L10 16 L12 21"/>',
    'battery': '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 10 V14 M8 10 V14 M12 10 V14"/>',
    'port': '<rect x="4" y="9" width="16" height="6" rx="3"/><path d="M9 12 H15"/>',
    'speaker': '<path d="M4 9 H8 L13 5 V19 L8 15 H4 Z"/><path d="M16 9 C18 11 18 13 16 15 M19 6 C23 10 23 14 19 18"/>',
    'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11 C5 16 8 18 12 18 C16 18 19 16 19 11 M12 18 V21"/>',
    'buttons': '<rect x="8" y="3" width="8" height="18" rx="2"/><path d="M19 8 V12 M19 14 V16 M5 9 V13"/>',
    'liquid': '<path d="M12 3 C12 3 5 11 5 15 a7 7 0 0 0 14 0 C19 11 12 3 12 3z"/>',
    'camera': '<rect x="3" y="7" width="18" height="12" rx="2"/><circle cx="12" cy="13" r="3.5"/><path d="M8 7 L9.5 4 H14.5 L16 7"/>',
    'esim': '<path d="M6 3 H14 L19 8 V21 H6 Z"/><rect x="9" y="11" width="7" height="6" rx="1"/>',
}


def svg80(name, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 80 80" aria-hidden="true">{I80[name]}</svg>'


# ---------------------------------------------------------------- data
CATS = {
    'protect': ('Cases and protection', 'கேஸ் & பாதுகாப்பு', 'Glass, cases, skins', 'கிளாஸ், கேஸ், ஸ்கின்', 'glass'),
    'charge': ('Chargers and cables', 'சார்ஜர் & கேபிள்', '100W, C to C, car', '100W, C to C, கார்', 'cable'),
    'create': ('Creator gear', 'கிரியேட்டர் கருவிகள்', 'Tripod, ring light', 'டிரைபாட், ரிங் லைட்', 'ring'),
    'hold': ('Stands and holders', 'ஸ்டாண்ட் & ஹோல்டர்', 'Desk and car', 'மேசை & கார்', 'stand'),
}
ITEMS = [
    ('protect', 'glass', 'Tempered glass (plain)', 'Clear screen protection. Tell us your phone model.', 'தெளிவான திரை பாதுகாப்பு. உங்கள் போன் மாடலைச் சொல்லுங்கள்.'),
    ('protect', 'case', 'Transparent case for Android', 'Clear back case for Android phones.', 'ஆண்ட்ராய்டு போன்களுக்கான தெளிவான பின் கேஸ்.'),
    ('protect', 'skin', 'Printed mobile skin', 'Printed designs for the back of your phone.', 'போனின் பின்புறத்திற்கான அச்சிடப்பட்ட டிசைன்கள்.'),
    ('protect', 'lens', 'Camera protector', 'Protects the camera lens from scratches.', 'கேமரா லென்ஸை கீறல்களிலிருந்து காக்கும்.'),
    ('charge', 'charger', '100W charger', 'Fast charging for phones and laptops.', 'போன் மற்றும் லேப்டாப்புக்கு வேகமான சார்ஜிங்.'),
    ('charge', 'cable', 'Charging cable, C to C', 'Type-C to Type-C charging cable.', 'Type-C to Type-C சார்ஜிங் கேபிள்.'),
    ('charge', 'car', 'Car charger', 'Charge your phone on the road.', 'பயணத்தில் போனை சார்ஜ் செய்யுங்கள்.'),
    ('create', 'tripod', 'Tripod', 'A steady stand for photos and videos.', 'புகைப்படம், வீடியோவுக்கான நிலையான ஸ்டாண்ட்.'),
    ('create', 'ring', 'Ring light', 'Even light for reels and video calls.', 'ரீல்ஸ், வீடியோ அழைப்புகளுக்கு சீரான வெளிச்சம்.'),
    ('hold', 'stand', 'Wooden mobile stand', 'A desk stand made of wood.', 'மரத்தாலான மேசை ஸ்டாண்ட்.'),
    ('hold', 'holder', 'Mobile holder for car', 'Holds your phone safely in the car.', 'காரில் போனை பாதுகாப்பாக பிடித்துக்கொள்ளும்.'),
]
REPAIRS = [
    ('display', 'Display', 'டிஸ்ப்ளே'),
    ('battery', 'Battery', 'பேட்டரி'),
    ('port', 'Charging port', 'சார்ஜிங் போர்ட்'),
    ('speaker', 'Speaker', 'ஸ்பீக்கர்'),
    ('mic', 'Microphone', 'மைக்ரோஃபோன்'),
    ('buttons', 'Volume and power button strips', 'வால்யூம் & பவர் பட்டன் ஸ்ட்ரிப்'),
    ('liquid', 'Liquid damage', 'தண்ணீர் பட்ட போன்'),
    ('camera', 'Camera', 'கேமரா'),
    ('esim', 'eSIM support', 'eSIM உதவி'),
]
ZENX = [
    ('zx-glass.jpg', '01', 'Armor Glass', 'ஆர்மர் கிளாஸ்', 'Screen glass in a copper-edged pack.', 'காப்பர் ஓரம் கொண்ட பேக்கில் திரை கிளாஸ்.'),
    ('zx-case.jpg', '02', 'Shield Case', 'ஷீல்ட் கேஸ்', 'Phone case with a slim, grippy back.', 'மெலிதான, பிடிப்பான பின்புறம் கொண்ட போன் கேஸ்.'),
    ('zx-charger.jpg', '03', 'Charger', 'சார்ஜர்', 'Compact wall charger in black and copper.', 'கருப்பு, காப்பர் நிறத்தில் சிறிய சுவர் சார்ஜர்.'),
    ('zx-cable.jpg', '04', 'C-to-C Cable', 'C-to-C கேபிள்', 'Braided charging cable with a strap.', 'பட்டையுடன் கூடிய பின்னப்பட்ட சார்ஜிங் கேபிள்.'),
]
FAQ = [
    ('Where is the AXESS shop in Perambalur?', 'பெரம்பலூரில் AXESS கடை எங்கே உள்ளது?',
     'We are on the first floor of the New Municipal Building at the New Bus Stand, Perambalur 621212. Tap Open in Google Maps for directions.',
     'பெரம்பலூர் புதிய பேருந்து நிலையத்தில் உள்ள புதிய நகராட்சி கட்டிடத்தின் முதல் தளத்தில் (621212) உள்ளோம். வழிக்கு Google Maps-இல் திறக்கவும் என்பதை அழுத்தவும்.'),
    ('What is ZenX?', 'ZenX என்றால் என்ன?',
     'ZenX is our own accessory range, sold only at AXESS.',
     'ZenX எங்கள் சொந்த ஆக்சசரீஸ் தொகுப்பு. AXESS-இல் மட்டும் கிடைக்கும்.'),
    ('Do you deliver mobile accessories in Perambalur?', 'பெரம்பலூரில் ஆக்சசரீஸ் டெலிவரி உண்டா?',
     'Yes. Message the item you want and your area on WhatsApp and we arrange local delivery.',
     'உண்டு. தேவையான பொருள் மற்றும் உங்கள் பகுதியை வாட்ஸ்அப்பில் அனுப்புங்கள், உள்ளூர் டெலிவரி ஏற்பாடு செய்வோம்.'),
    ('Can you pick up my phone for repair?', 'சர்வீஸுக்கு என் போனை பிக்அப் செய்வீர்களா?',
     'Yes. Use the pickup form or WhatsApp us your area, phone model and the problem, and we arrange a pickup in Perambalur.',
     'செய்வோம். பிக்அப் படிவத்தை பயன்படுத்துங்கள் அல்லது பகுதி, போன் மாடல், பிரச்சினையை வாட்ஸ்அப்பில் அனுப்புங்கள்.'),
    ('What are your opening hours?', 'கடை திறந்திருக்கும் நேரம் என்ன?',
     'We are open every day, 9:30 AM to 9:30 PM, all 7 days of the week.',
     'தினமும் காலை 9:30 முதல் இரவு 9:30 வரை, வாரம் 7 நாட்களும் திறந்திருக்கும்.'),
    ('How do I pay?', 'பணம் எப்படி செலுத்துவது?',
     'We send a UPI QR code on WhatsApp, or you can pay at the shop.',
     'வாட்ஸ்அப்பில் UPI QR அனுப்புவோம், அல்லது கடையில் செலுத்தலாம்.'),
    ('Which repairs do you do?', 'என்னென்ன ரிப்பேர் செய்வீர்கள்?',
     'Display, battery, charging port, speaker, microphone, volume and power button strips, liquid damage, camera and eSIM support. Send your model on WhatsApp for an estimate.',
     'டிஸ்ப்ளே, பேட்டரி, சார்ஜிங் போர்ட், ஸ்பீக்கர், மைக்ரோஃபோன், வால்யூம் & பவர் பட்டன் ஸ்ட்ரிப், தண்ணீர் பட்ட போன், கேமரா, eSIM உதவி. மதிப்பீட்டுக்கு உங்கள் மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள்.'),
    ('How do I check the price or stock of an item?', 'பொருளின் விலை, ஸ்டாக்கை எப்படி அறிவது?',
     'Tap Check price and stock on any item. WhatsApp opens with the item name already typed, so you only need to press send.',
     'எந்தப் பொருளிலும் "விலை, ஸ்டாக் பார்க்க" என்பதை அழுத்துங்கள். பொருளின் பெயருடன் வாட்ஸ்அப் திறக்கும், அனுப்பினால் போதும்.'),
]
NAV = [
    ('index.html', 'Home', 'முகப்பு'),
    ('models.html', 'Phone models', 'போன் மாடல்'),
    ('catalogue.html', 'Catalogue', 'கேட்டலாக்'),
    ('zenx.html', 'ZenX', 'ZenX'),
    ('services.html', 'Services', 'சேவைகள்'),
    ('why-axess.html', 'Why AXESS', 'ஏன் AXESS'),
    ('contact-us.html', 'Contact Us', 'தொடர்புக்கு'),
]
PAGES = ['index.html', 'models.html', 'zenx.html', 'services.html', 'why-axess.html', 'contact-us.html', 'get-a-quote.html', 'site-map.html', 'return-policy.html']

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""


# ---------------------------------------------------------------- layout
def head(title, desc, path, search, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{'' if path == 'index.html' else path}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#ffffff">
<meta name="geo.region" content="IN-TN">
<meta name="geo.placename" content="Perambalur">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AXESS Perambalur">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{'' if path == 'index.html' else path}">
<meta property="og:image" content="{SITE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta property="og:locale:alternate" content="ta_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.png" type="image/png" sizes="64x64">
<link rel="icon" href="icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600&display=swap" rel="stylesheet">
<script>try{{var t=localStorage.getItem('axess-theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<link rel="stylesheet" href="style.css?v={ASSET_V}">
{extra}</head>
<body>
'''


XM_URL = 'https://www.xmobiles.in/'


def header(active):
    links = ''
    for href, en, ta in NAV:
        cur = ' aria-current="page"' if href == active else ''
        links += f'<a href="{href}"{cur}>{T(en, ta)}</a>'
    links += f'<a class="navxm" href="{XM_URL}" target="_blank" rel="noopener">{T("Buy phones at XMOBILES ↗", "போன் வாங்க: XMOBILES ↗")}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
{offer_bar()}<header class="top"><div class="wrap bar">
<a class="brand" href="index.html" aria-label="AXESS home"><img src="logo-mark.png" alt="" width="44" height="44"><span><span class="w">axess</span><small class="tag">{T(TAG_EN, TAG_TA)}</small><small class="city">{T('Perambalur', 'பெரம்பலூர்')}</small></span></a>
<nav id="nav" class="nav" aria-label="Main">{links}</nav>
<a class="xmb" href="{XM_URL}" target="_blank" rel="noopener" title="XMOBILES, our phone shop"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5 H13.5"/></svg><span>{T('Buy phones?', 'போன் வேண்டுமா?', cls='xq')}{T('at XMOBILES ↗', 'XMOBILES-இல் ↗', cls='xs')}</span></a>
<a class="btn fill sm call" href="tel:{TEL}">{CALLI}{T('Call', 'அழைக்க')}</a>
<div class="lang" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true">EN</button><button type="button" data-lang="ta" aria-pressed="false">தமிழ்</button></div>
<button type="button" class="theme" id="themeBtn" aria-label="Switch light or dark theme"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 3 V5 M12 19 V21 M3 12 H5 M19 12 H21 M5.6 5.6 L7 7 M17 17 L18.4 18.4 M5.6 18.4 L7 17 M17 7 L18.4 5.6"/></svg></button>
<button type="button" class="menu" id="menuBtn" aria-expanded="false" aria-controls="nav" aria-label="Menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7 H20 M4 12 H20 M4 17 H20"/></svg></button>
</div></header>
<main id="main">
'''


def footer(forms=False):
    fl = ''.join(f'<li><a href="{h}">{T(en, ta)}</a></li>' for h, en, ta in NAV)
    return f'''</main>
<footer class="foot"><div class="wrap">
<div><a class="fb" href="index.html"><img src="logo-mark.png" alt="" width="42" height="42"><span>axess</span></a>
<p>{T(TAG_EN, TAG_TA)}</p>
<p style="color:#8fb3ff;font-weight:600;letter-spacing:.22em;text-transform:uppercase;font-size:12px">{T('Perambalur', 'பெரம்பலூர்')}</p>
<address style="margin-top:8px">Shop No 16-17, First Floor, New Municipal Building,<br>New Bus Stand, Perambalur 621212, Tamil Nadu<br>{T(LM_EN, LM_TA)}</address></div>
<div><h3>{T('EXPLORE', 'பக்கங்கள்')}</h3><ul>{fl}<li><a href="get-a-quote.html">{T('Get a Quote', 'விலைப்புள்ளி கேட்க')}</a></li><li><a href="return-policy.html">{T('Return Policy', 'திருப்பி அளிக்கும் கொள்கை')}</a></li><li><a href="site-map.html">{T('Site Map', 'தள வரைபடம்')}</a></li></ul></div>
<div><h3>{T('CONTACT', 'தொடர்புக்கு')}</h3><ul>
<li><a href="tel:{TEL}">{PH}</a></li>
<li><a href="tel:{LANDTEL}">{LANDLINE}</a> ({T("landline", "லேண்ட்லைன்")})</li>
<li><a href="{wa('Hi AXESS, I have an enquiry.')}" target="_blank" rel="noopener">WhatsApp</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="{INSTA}" target="_blank" rel="noopener">Instagram</a> · <a href="{YT}" target="_blank" rel="noopener">YouTube</a></li>
<li><a href="{MAPS}" target="_blank" rel="noopener">{T('Directions on Google Maps', 'Google Maps-இல் வழி')}</a></li>
<li>{T('Open daily, 9:30 AM to 9:30 PM', 'தினமும் காலை 9:30 முதல் இரவு 9:30 வரை')}</li></ul></div>
{seo_links()}<div class="base"><span>&copy; 2026 AXESS. {T('All rights reserved.', 'அனைத்து உரிமைகளும் பாதுகாக்கப்பட்டவை.')} {T('AXESS is an independent shop, not connected to any phone maker. Brand and phone names belong to their owners.', 'AXESS ஒரு தனி கடை; எந்த போன் நிறுவனத்துடனும் தொடர்பு இல்லை. பிராண்ட், போன் பெயர்கள் அவற்றின் உரிமையாளர்களுக்குச் சொந்தம்.')}</span><span>{T('Also from AXESS: ', 'AXESS-இன் மற்றொரு பிராண்ட்: ')}<a href="https://www.xmobiles.in/" target="_blank" rel="noopener">XMOBILES</a> · Perambalur, Tamil Nadu</span></div>
</div></footer>
<button type="button" class="totop" id="toTop" aria-label="Back to top" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 14 L12 8 L18 14"/></svg></button>
<a class="fab" href="{wa('Hi AXESS, I have a question about an item.')}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WAI}</a>
<div class="mbar"><a href="tel:{TEL}">{CALLI}{T('Call', 'அழைக்க')}</a><a class="w" href="{wa('Hi AXESS, I have a question about an item.')}" target="_blank" rel="noopener">{WAI}WhatsApp</a><a href="{MAPS}" target="_blank" rel="noopener">{PINI}{T('Map', 'வரைபடம்')}</a></div>
<script src="app.js?v={ASSET_V}"></script>
{HOT if forms else ''}
</body>
</html>
'''


def phero(crumb_en, crumb_ta, h1_en, h1_ta, p_en, p_ta):
    return f'''<section class="phero lines"><div class="wrap">
<p class="crumb"><a href="index.html">{T('Home', 'முகப்பு')}</a> / {T(crumb_en, crumb_ta)}</p>
<h1>{T(h1_en, h1_ta)}</h1>
<p>{T(p_en, p_ta)}</p>
</div></section>
'''


def field(fid, en, ta, label, typ='text', req=False, ph=None, opts=None, rows=None):
    r = ' required' if req else ''
    lab = f'<label for="{fid}">{T(en, ta)}</label>'
    if opts:
        o = ''.join(f'<option value="{e(v)}">{e(v)}</option>' if v else '<option value="">-</option>' for v in opts)
        ctl = f'<select id="{fid}" data-label="{e(label)}"{r}>{o}</select>'
    elif typ == 'textarea':
        p = f' placeholder="{e(ph)}"' if ph else ''
        ctl = f'<textarea id="{fid}" data-label="{e(label)}"{p}{r}></textarea>'
    elif typ == 'checkbox':
        return f'<label class="chk"><input type="checkbox" id="{fid}" data-label="{e(label)}"> {T(en, ta)}</label>'
    else:
        p = f' placeholder="{e(ph)}"' if ph else ''
        inp = ' inputmode="tel" autocomplete="tel"' if typ == 'tel' else ''
        ctl = f'<input id="{fid}" type="{typ}" data-label="{e(label)}"{p}{inp}{r}>'
    return f'<div class="fld">{lab}{ctl}</div>'


def form(fid, intro, rows, btn_en, btn_ta):
    body = ''
    for row in rows:
        if isinstance(row, list):
            body += '<div class="row">' + ''.join(row) + '</div>'
        else:
            body += row
    return f'''<form class="frm" id="{fid}" data-wa data-intro="{e(intro)}" novalidate>
{body}
<button type="submit" class="btn wa block">{WAI}{T(btn_en, btn_ta)}</button>
<div class="sent" hidden><b>{T('Your message is ready', 'உங்கள் செய்தி தயார்')}</b><pre></pre><div class="row2"><a class="btn wa sm go" href="#" target="_blank" rel="noopener">{WAI}{T('Open WhatsApp and send', 'வாட்ஸ்அப்பைத் திறந்து அனுப்புங்கள்')}</a><button type="button" class="btn sm copy">{T('Copy message', 'செய்தியை நகலெடு')}</button></div></div>
</form>'''


def write(name, content):
    if 'clip_art' in globals(): content = clip_art(content)
    content = content.replace('ZenX', RANGE).replace('zenx.html', RANGE_SLUG + '.html')
    if name == 'zenx.html':
        name = RANGE_SLUG + '.html'
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(content)


# ---------------------------------------------------------------- home
def jsonld_home():
    store = {
        "@context": "https://schema.org", "@type": "MobilePhoneStore", "@id": SITE + "#store",
        "name": "AXESS", "alternateName": "AXESS Mobile Accessories", "slogan": TAG_EN,
        "description": "Mobile accessories, the ZenX accessory range and phone repair at the New Bus Stand, Perambalur. Local delivery, phone pickup for service, UPI QR payment on WhatsApp.",
        "url": SITE, "logo": SITE + "icon-512.png", "image": SITE + "og.png",
        "telephone": [TEL, LANDTEL], "legalName": "AXESS", "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Shop No 16-17, First Floor, New Municipal Building, New Bus Stand (opposite Vallalar Hotel)",
                    "addressLocality": "Perambalur", "addressRegion": "Tamil Nadu", "postalCode": "621212", "addressCountry": "IN"},
        "areaServed": {"@type": "City", "name": "Perambalur"}, "currenciesAccepted": "INR", "paymentAccepted": "Cash, UPI",
        "hasMap": MAPS, "sameAs": [INSTA, YT, MAPS],
        "geo": {"@type": "GeoCoordinates", "latitude": 11.2353358, "longitude": 78.881587},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                       "opens": "09:30", "closes": "21:30"}],
    }
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, _, a, _ in FAQ]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "AXESS Perambalur", "url": SITE, "inLanguage": ["en", "ta"]}
    return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (store, faq, site))


def shopfig(cls=''):
    return f'<figure class="shopfig {cls}"><img src="img/storefront.jpg" alt="AXESS storefront at the New Bus Stand, Perambalur" width="1600" height="900" loading="lazy"><figcaption>{PINI}<span>{T(LOC_EN, LOC_TA)}</span></figcaption></figure>'


def home_hero():
    return f'''<section class="phero lines hh"><div class="wrap">
<h1>{T('Find the right accessories for your phone', 'உங்கள் போனுக்கு பொருந்தும் ஆக்சசரீஸைக் கண்டுபிடியுங்கள்')}</h1>
<p>{T('Pick your phone brand and model. We show what fits, then you check price and stock on WhatsApp. Perambalur, New Bus Stand.', 'உங்கள் போன் பிராண்ட், மாடலைத் தேர்ந்தெடுங்கள். எது பொருந்தும் என்று காட்டுவோம், பிறகு விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் பாருங்கள். பெரம்பலூர், புதிய பேருந்து நிலையம்.')}</p>
</div></section>
'''


def finder_strip():
    chips = ''.join(f'<a href="models.html#brand-{slug(b)}">{b}</a>' for b, _ in BRANDS[:8])
    return f'''<section class="finder" aria-label="Find by phone model"><div class="wrap"><div><h2>{T('Find accessories for your phone', 'உங்கள் போனுக்கான ஆக்சசரீஸ்')}</h2><p>{T('Pick your brand and model. See what fits.', 'பிராண்ட், மாடலைத் தேர்ந்தெடுங்கள். எது பொருந்தும் என்று பாருங்கள்.')}</p></div><div class="bchips">{chips}<a class="btn fill sm" href="models.html">{T('All brands and search', 'அனைத்து பிராண்டுகள், தேடல்')}</a></div></div></section>
'''


def slider():
    def dot(i):
        return f'<button type="button" aria-label="Slide {i}" aria-current="{"true" if i == 1 else "false"}"></button>'
    tiles = lambda icons: '<div class="tiles" aria-hidden="true">' + ''.join(f'<div class="tile"><svg viewBox="0 0 {v} {v}">{I80[n] if v == 80 else I24[n]}</svg></div>' for n, v in icons) + '</div>'
    s1 = f'''<article class="slide on" role="group" aria-roledescription="slide" aria-label="1 of 4">
<img class="bg" src="img/zenx-copper.jpg" alt="" width="1800" height="1031"><div class="shade"></div>
<div class="wrap"><div class="copy">
<p class="eyebrow">{T('Our own brand', 'எங்கள் சொந்த பிராண்ட்')}</p>
<h2 class="h1">{T('ZenX accessories,', 'ZenX ஆக்சசரீஸ்,')} <em>{T('only at AXESS', 'AXESS-இல் மட்டும்')}</em></h2>
<p class="sub">{T('Glass, cases, chargers and cables in black and copper. Ask the price and stock on WhatsApp.', 'கருப்பு மற்றும் காப்பர் நிறத்தில் கிளாஸ், கேஸ், சார்ஜர், கேபிள். விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் கேளுங்கள்.')}</p>
<div class="cta"><a class="btn fill" href="zenx.html">{T('See the ZenX range', 'ZenX தொகுப்பைப் பாருங்கள்')}</a><a class="btn wa" href="{wa('Hi AXESS, please share the ZenX range with prices.')}" target="_blank" rel="noopener">{WAI}{T('Ask on WhatsApp', 'வாட்ஸ்அப்பில் கேளுங்கள்')}</a></div>
</div><div></div></div></article>'''
    s2 = f'''<article class="slide" role="group" aria-roledescription="slide" aria-label="2 of 4" aria-hidden="true">
<img class="bg" src="img/zenx-graphite.jpg" alt="" width="1800" height="1031" loading="lazy"><div class="shade"></div>
<div class="wrap"><div class="copy">
<p class="eyebrow">{T('Two looks', 'இரண்டு தோற்றங்கள்')}</p>
<h2 class="h1">{T('Graphite and orange,', 'கிராஃபைட் & ஆரஞ்சு,')} <em>{T('the bold ZenX look', 'துணிச்சலான ZenX தோற்றம்')}</em></h2>
<p class="sub">{T('Cases, glass, chargers and cables from the ZenX range.', 'ZenX தொகுப்பிலிருந்து கேஸ், கிளாஸ், சார்ஜர், கேபிள்.')}</p>
<div class="cta"><a class="btn fill" href="zenx.html">{T('See the ZenX range', 'ZenX தொகுப்பைப் பாருங்கள்')}</a></div>
</div><div></div></div></article>'''
    s3 = f'''<article class="slide plain lines" role="group" aria-roledescription="slide" aria-label="3 of 4" aria-hidden="true">
<div class="wrap"><div class="copy">
<p class="eyebrow">{T('Phone repair', 'மொபைல் சர்வீஸ்')}</p>
<h2 class="h1">{T('Cracked screen or weak battery?', 'உடைந்த டிஸ்ப்ளே அல்லது பேட்டரி பிரச்சினையா?')} <em>{T('Get an estimate on WhatsApp', 'வாட்ஸ்அப்பில் மதிப்பீடு பெறுங்கள்')}</em></h2>
<p class="sub">{T('Display, battery, charging port, speaker, microphone, camera, liquid damage and eSIM support.', 'டிஸ்ப்ளே, பேட்டரி, சார்ஜிங் போர்ட், ஸ்பீக்கர், மைக்ரோஃபோன், கேமரா, தண்ணீர் பட்ட போன் மற்றும் eSIM உதவி.')}</p>
<div class="cta"><a class="btn fill" href="services.html">{T('See repairs', 'சர்வீஸ் பாருங்கள்')}</a><a class="btn wa" href="{wa('Hi AXESS, I need a repair estimate. My phone model is: ')}" target="_blank" rel="noopener">{WAI}{T('Get an estimate', 'மதிப்பீடு பெற')}</a></div>
</div>{tiles([('display', 24), ('battery', 24), ('port', 24), ('camera', 24)])}</div></article>'''
    s4 = f'''<article class="slide plain lines" role="group" aria-roledescription="slide" aria-label="4 of 4" aria-hidden="true">
<div class="wrap"><div class="copy">
<p class="eyebrow">{T('Delivery and pickup', 'டெலிவரி & பிக்அப்')}</p>
<h2 class="h1">{T('We bring it to you.', 'நாங்களே வருகிறோம்.')} <em>{T('Delivery and phone pickup', 'டெலிவரி மற்றும் போன் பிக்அப்')}</em></h2>
<p class="sub">{T('Local delivery for accessories and phone pickup for service in Perambalur. Pay by UPI QR on WhatsApp.', 'பெரம்பலூரில் ஆக்சசரீஸ் டெலிவரி மற்றும் சர்வீஸுக்கு போன் பிக்அப். வாட்ஸ்அப்பில் UPI QR மூலம் பணம் செலுத்தலாம்.')}</p>
<div class="cta"><a class="btn fill" href="services.html#pickup">{T('Request pickup', 'பிக்அப் கோருங்கள்')}</a></div>
</div>{tiles([('pickup', 80), ('charger', 80), ('case', 80), ('stand', 80)])}</div></article>'''
    ctrl = f'''<div class="sl-ctrl">
<button type="button" class="sl-btn" id="slPrev" aria-label="Previous slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5 L8 12 L15 19"/></svg></button>
<div class="dots">{''.join(dot(i) for i in (1, 2, 3, 4))}</div>
<button type="button" class="sl-btn" id="slNext" aria-label="Next slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5 L16 12 L9 19"/></svg></button>
<button type="button" class="sl-btn" id="slPause" aria-pressed="false" aria-label="Pause slideshow"><svg class="pa" viewBox="0 0 14 14" aria-hidden="true"><rect x="2" y="1" width="3.5" height="12"/><rect x="8.5" y="1" width="3.5" height="12"/></svg><svg class="pl" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1 L13 7 L3 13 Z"/></svg></button>
</div>'''
    return f'<section class="slider" role="region" aria-roledescription="carousel" aria-label="Highlights" tabindex="0"><div class="sl-track">{s1}{s2}{s3}{s4}</div>{ctrl}</section>\n'


def zgrid():
    out = '<div class="zgrid">'
    for img, no, en, ta, den, dta in ZENX:
        out += f'''<article class="zcard"><img src="img/{img}" alt="ZenX {e(en)}" width="640" height="640" loading="lazy"><div class="bd"><span class="no">ZenX {no}</span><h3>{T(en, ta)}</h3><p>{T(den, dta)}</p><a class="btn wa sm" href="{wa('Hi AXESS, please share the price and stock of ZenX ' + en + '.')}" target="_blank" rel="noopener">{WAI}{T('Check price and stock', 'விலை, ஸ்டாக் பார்க்க')}</a></div></article>'''
    return out + '</div>'


def build_index():
    cats = ''
    for k, (en, ta, d_en, d_ta, ic) in CATS.items():
        cats += f'<a class="cat-tile" href="catalogue.html#{k}"><span class="ci">{svg80(ic)}</span><b>{T(en, ta)}</b><span class="d">{T(d_en, d_ta)}</span></a>'
    cats += f'<a class="cat-tile" href="services.html"><span class="ci">{svg80("repair")}</span><b>{T("Phone repairs", "மொபைல் சர்வீஸ்")}</b><span class="d">{T("Display to eSIM", "டிஸ்ப்ளே முதல் eSIM வரை")}</span></a>'
    rep = ''.join(
        f'<div class="it"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">{I24[i]}</svg></span><span class="nm">{T(en, ta)}</span><a href="{wa("Hi AXESS, I need an estimate for: " + en + ". My phone model is: ")}" target="_blank" rel="noopener">{T("Get estimate", "மதிப்பீடு")}</a></div>'
        for i, en, ta in REPAIRS)
    faq = ''.join(f'<details><summary>{T(q, qt)}</summary><p>{T(a, at)}</p></details>' for q, qt, a, at in FAQ)
    reasons = [
        ('Own ZenX range', 'எங்கள் சொந்த ZenX தொகுப்பு', 'Our own accessory brand, found only at AXESS.', 'எங்கள் சொந்த ஆக்சசரீஸ் பிராண்ட், AXESS-இல் மட்டும்.'),
        ('Repairs under one roof', 'ஒரே இடத்தில் ரிப்பேர்', 'Display, battery, charging port, camera, eSIM and more.', 'டிஸ்ப்ளே, பேட்டரி, சார்ஜிங் போர்ட், கேமரா, eSIM மற்றும் பல.'),
        ('Delivery and pickup', 'டெலிவரி & பிக்அப்', 'Local delivery for accessories. Phone pickup for service.', 'ஆக்சசரீஸுக்கு உள்ளூர் டெலிவரி. சர்வீஸுக்கு போன் பிக்அப்.'),
        ('Easy payment', 'எளிய பணம் செலுத்தல்', 'We send a UPI QR on WhatsApp, or you can pay at the shop.', 'வாட்ஸ்அப்பில் UPI QR அனுப்புவோம், அல்லது கடையில் செலுத்தலாம்.'),
    ]
    rs = ''.join(f'<div class="reason"><h3>{T(a, b)}</h3><p>{T(c, d)}</p></div>' for a, b, c, d in reasons)
    body = head('AXESS Perambalur | Mobile Accessories, ZenX & Phone Repair',
                'Mobile accessories, the ZenX range, tempered glass, cases, chargers and phone repair at the New Bus Stand, Perambalur. Check price and stock on WhatsApp. Local delivery and phone pickup for service.',
                'index.html',
                'Home page of a mobile accessories and phone repair shop. A slideshow at the top, then a phone finder: search or filter about 1,400 phones with photos, pick yours and see every accessory that fits it, with WhatsApp buttons. Below that the shop own ZenX accessory range, category tiles, a catalogue you can search and filter, repair services, questions and answers, visit details and social links. Black and copper design with an English and Tamil switch. A local shop brochure or lead generation site where every button opens WhatsApp or a call.',
                jsonld_home())
    body += header('index.html') + home_hero() + finder_block() + offers_strip() + slider()
    body += f'''<div class="trust"><ul class="wrap"><li>{T('Own ZenX range', 'எங்கள் சொந்த ZenX தொகுப்பு')}</li><li>{T('Local delivery', 'உள்ளூர் டெலிவரி')}</li><li>{T('Phone pickup for repairs', 'சர்வீஸுக்கு போன் பிக்அப்')}</li><li>{T('UPI QR on WhatsApp', 'வாட்ஸ்அப்பில் UPI QR')}</li><li>{T('Open 7 days', 'வாரம் 7 நாட்களும் திறந்திருக்கும்')}</li></ul></div>

<section class="sec" id="zenx" aria-labelledby="zxH"><div class="wrap">
<div class="sechead"><div><h2 class="t" id="zxH">{T('ZenX by AXESS', 'AXESS-இன் ZenX')}</h2>
<p class="lead">{T('Our own accessory range in black and copper. Glass, case, charger and cable.', 'எங்கள் சொந்த ஆக்சசரீஸ் தொகுப்பு, கருப்பு மற்றும் காப்பர் நிறத்தில். கிளாஸ், கேஸ், சார்ஜர், கேபிள்.')}</p></div>
<a class="btn fill" href="zenx.html">{T('See the full ZenX range', 'முழு ZenX தொகுப்பு')}</a></div>
{zgrid()}

</div></section>

<section class="sec alt cats" id="categories" aria-labelledby="catH"><div class="wrap">
<h2 class="t" id="catH">{T('Shop by category', 'வகைகளைப் பாருங்கள்')}</h2>
<div class="catgrid">{cats}</div>
</div></section>

<section class="sec steps" aria-labelledby="stH"><div class="wrap">
<h2 class="t" id="stH">{T('How to order', 'எப்படி ஆர்டர் செய்வது')}</h2>
<p class="lead">{T('No cart and no checkout. Three easy steps on WhatsApp.', 'கார்ட் இல்லை, செக்அவுட் இல்லை. வாட்ஸ்அப்பில் மூன்று எளிய படிகள்.')}</p>
<ol>
<li><b>{T('Pick an item', 'பொருளைத் தேர்ந்தெடுங்கள்')}</b><span>{T('Browse the shop or the ZenX range.', 'கடை அல்லது ZenX தொகுப்பைப் பாருங்கள்.')}</span></li>
<li><b>{T('Tap WhatsApp', 'வாட்ஸ்அப்பை அழுத்துங்கள்')}</b><span>{T('The item name is already typed. We confirm price and stock.', 'பொருளின் பெயர் ஏற்கனவே இருக்கும். விலை, ஸ்டாக்கை உறுதி செய்வோம்.')}</span></li>
<li><b>{T('Pay and receive', 'பணம் செலுத்தி பெறுங்கள்')}</b><span>{T('We send a UPI QR. Collect from the shop or get local delivery.', 'UPI QR அனுப்புவோம். கடையில் வாங்கலாம் அல்லது உள்ளூர் டெலிவரி பெறலாம்.')}</span></li>
</ol></div></section>



{more_strip()}
<section class="sec" id="repairs" aria-labelledby="rpH"><div class="wrap">
<div class="sechead"><div><h2 class="t" id="rpH">{T('Phone repair and service', 'மொபைல் ரிப்பேர் & சர்வீஸ்')}</h2>
<p class="lead">{T('Send your phone model and the problem. We reply with an estimate.', 'உங்கள் போன் மாடல், பிரச்சினையை அனுப்புங்கள். மதிப்பீட்டுடன் பதிலளிப்போம்.')}</p></div>
<a class="btn fill" href="services.html">{T('All services and pickup', 'அனைத்து சேவைகள், பிக்அப்')}</a></div>
<div class="svc">{rep}</div>
</div></section>

<section class="sec alt" aria-labelledby="whyH"><div class="wrap">
<div class="sechead"><h2 class="t" id="whyH">{T('Why AXESS', 'ஏன் AXESS')}</h2><a class="btn" href="why-axess.html">{T('Read more', 'மேலும் படிக்க')}</a></div>
<div class="reasons">{rs}</div></div></section>

<section class="sec faq" id="faq" aria-labelledby="fqH"><div class="wrap">
<h2 class="t" id="fqH">{T('Common questions', 'அடிக்கடி கேட்கப்படும் கேள்விகள்')}</h2>
<div class="list">{faq}</div></div></section>

<section class="sec alt visit" id="visit" aria-labelledby="viH"><div class="wrap">
<h2 class="t" id="viH">{T('Visit AXESS', 'AXESS-க்கு வாருங்கள்')}</h2>
<div class="box"><div><dl>
<div><dt>{T('Address', 'முகவரி')}</dt><dd>Shop No 16-17, First Floor, New Municipal Building, New Bus Stand, Perambalur 621212<div class="landmark">{T(LM_EN, LM_TA)}</div></dd></div>
<div><dt>{T('Open', 'நேரம்')}</dt><dd>{T('Every day, 9:30 AM to 9:30 PM', 'தினமும் காலை 9:30 முதல் இரவு 9:30 வரை')}</dd></div>
<div><dt>{T('Call or WhatsApp', 'அழைக்க அல்லது வாட்ஸ்அப்')}</dt><dd class="big"><a href="tel:{TEL}">{PH}</a></dd><dd><a href="tel:{LANDTEL}">{LANDLINE}</a> ({T("landline", "லேண்ட்லைன்")})</dd></div>
<div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div></dl>
<div class="acts"><a class="btn fill" href="{MAPS}" target="_blank" rel="noopener">{PINI}{T('Open in Google Maps', 'Google Maps-இல் திறக்க')}</a><a class="btn wa" href="{wa('Hi AXESS, I am coming to the shop. ')}" target="_blank" rel="noopener">{WAI}WhatsApp</a></div></div>
<div class="photo">{shopfig()}</div></div>
</div></section>

{review_block()}
<section class="social" id="connect" aria-labelledby="soH"><div class="wrap">
<h2 class="t" id="soH" style="font-size:clamp(28px,3.6vw,42px)">{T('Stay connected', 'எங்களுடன் இணைந்திருங்கள்')}</h2>
<p class="lead">{T('Message us, get directions and hear about new arrivals first.', 'எங்களுக்கு செய்தி அனுப்புங்கள், வழி பாருங்கள், புதிய வரவுகளை முதலில் அறியுங்கள்.')}</p>
<div class="sgrid">
<a class="stile main" href="{wa('Hi AXESS, please add me to your new arrivals and offers list on WhatsApp.')}" target="_blank" rel="noopener"><span class="si">{WAI}</span><span><b>{T('New arrivals on WhatsApp', 'புதிய வரவுகள் வாட்ஸ்அப்பில்')}</b><small>{T('Offers and new stock, sent to you', 'ஆஃபர்கள், புதிய ஸ்டாக் உங்களுக்கு வரும்')}</small></span></a>
<a class="stile" href="{wa('Hi AXESS, I saw your website. I need help with: ')}" target="_blank" rel="noopener"><span class="si"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5 H20 V16 H11 L6 20 V16 H4 Z"/></svg></span><span><b>{T('Chat on WhatsApp', 'வாட்ஸ்அப்பில் அரட்டை')}</b><small>{PH}</small></span></a>
<a class="stile" href="{MAPS}" target="_blank" rel="noopener"><span class="si">{PINI}</span><span><b>{T('Find us on Google Maps', 'Google Maps-இல் கண்டறியுங்கள்')}</b><small>{T('New Bus Stand, Perambalur', 'புதிய பேருந்து நிலையம், பெரம்பலூர்')}</small></span></a>
<!-- Facebook: add the real page link and remove the hidden attribute to show it. -->
<a class="stile" href="{INSTA}" target="_blank" rel="noopener"><span class="si"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><circle cx="16.8" cy="7.2" r=".6"/></svg></span><span><b>Instagram</b><small>@axess.in</small></span></a>
<a class="stile" href="#" target="_blank" rel="noopener" hidden><span class="si"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 21 V13 H17 L17.5 10 H14 V8.5 C14 7.5 14.4 7 15.6 7 H17.6 V4.2 C17 4.1 16 4 15 4 C12.6 4 11 5.4 11 8 V10 H8 V13 H11 V21"/></svg></span><span><b>Facebook</b><small>AXESS Perambalur</small></span></a>
<a class="stile" href="{YT}" target="_blank" rel="noopener"><span class="si"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="4"/><path d="M10 9.5 L15 12 L10 14.5 Z"/></svg></span><span><b>YouTube</b><small>@axessmobiles</small></span></a>
</div></div></section>
'''
    body += finder_scripts()
    body += footer(True)
    write('index.html', body)


# ---------------------------------------------------------------- inner pages
def build_zenx():
    b = head('ZenX | Our own accessory range at AXESS Perambalur',
             'ZenX is the AXESS own accessory range: screen glass, cases, chargers and cables in black and copper. Ask price and stock on WhatsApp. Perambalur.',
             'zenx.html',
             'Brand page for ZenX, the own accessory range of a mobile shop. Shows four products as photo cards, two packaging photos in black and copper and in graphite and orange, and WhatsApp buttons to ask price and stock. Dark, premium look.')
    b += header('zenx.html')
    b += f'''<section class="slide" style="min-height:clamp(380px,52vh,520px);color:#f2f6ff;background:#101828"><img class="bg" src="img/zenx-copper.jpg" alt="" width="1800" height="1031"><div class="shade"></div>
<div class="wrap" style="padding-bottom:56px"><div class="copy"><p class="eyebrow">{T('Our own brand', 'எங்கள் சொந்த பிராண்ட்')}</p>
<h1 style="font-size:clamp(40px,6vw,72px)">ZenX</h1>
<p class="sub">{T('Accessories for your phone, in black and copper. Made for AXESS and sold only here.', 'உங்கள் போனுக்கான ஆக்சசரீஸ், கருப்பு மற்றும் காப்பர் நிறத்தில். AXESS-க்காக உருவாக்கப்பட்டு இங்கே மட்டும் விற்கப்படுகிறது.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, please share the ZenX range with prices.')}" target="_blank" rel="noopener">{WAI}{T('Ask for the price list', 'விலைப் பட்டியல் கேட்க')}</a></div></div><div></div></div></section>
<section class="sec"><div class="wrap"><h2 class="t">{T('The ZenX range', 'ZenX தொகுப்பு')}</h2>
<p class="lead">{T('Four pieces to start with. Tap any card to ask the price and stock for your phone model.', 'தொடக்கமாக நான்கு பொருட்கள். உங்கள் போன் மாடலுக்கான விலை, ஸ்டாக் அறிய எந்த கார்டையும் அழுத்துங்கள்.')}</p>
{zgrid()}
</div></section>
<section class="sec alt"><div class="wrap"><h2 class="t">{T('ZenX packaging', 'ZenX பேக்கேஜிங்')}</h2>
<p class="lead">{T('Slim boxes with a pull tab and a clean geometric design.', 'இழுக்கும் பட்டையுடன் மெலிதான பெட்டிகள், தூய வடிவியல் டிசைன்.')}</p>
<div class="gal"><figure><img src="img/zenx-copper.jpg" alt="ZenX range in black and copper packaging" width="1800" height="1031" loading="lazy"><figcaption>{T('Black and copper', 'கருப்பு & காப்பர்')}</figcaption></figure>
<figure><img src="img/zenx-graphite.jpg" alt="ZenX range in graphite and orange packaging" width="1800" height="1031" loading="lazy"><figcaption>{T('Graphite and orange', 'கிராஃபைட் & ஆரஞ்சு')}</figcaption></figure></div></div></section>
<section class="sec"><div class="wrap"><div class="panel"><h2>{T('Want ZenX for your phone?', 'உங்கள் போனுக்கு ZenX வேண்டுமா?')}</h2><p>{T('Send your phone model on WhatsApp. We confirm what fits, the price and the stock, then send a UPI QR. Local delivery in Perambalur.', 'உங்கள் போன் மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள். எது பொருந்தும், விலை, ஸ்டாக்கை உறுதி செய்து UPI QR அனுப்புவோம். பெரம்பலூரில் உள்ளூர் டெலிவரி.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, I want ZenX for my phone. My phone model is: ')}" target="_blank" rel="noopener">{WAI}{T('WhatsApp us your model', 'மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள்')}</a><a class="btn" href="index.html#shop">{T('Browse all accessories', 'அனைத்து ஆக்சசரீஸ்')}</a></div></div></div></section>
'''
    b += footer()
    write('zenx.html', b)


def build_services():
    rep = ''.join(
        f'<div class="it"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">{I24[i]}</svg></span><span class="nm">{T(en, ta)}</span><a href="{wa("Hi AXESS, I need an estimate for: " + en + ". My phone model is: ")}" target="_blank" rel="noopener">{T("Get estimate", "மதிப்பீடு")}</a></div>'
        for i, en, ta in REPAIRS)
    pick = form('pickupForm', 'Hi AXESS, I would like a phone pickup for service.', [
        [field('pk-name', 'Name', 'பெயர்', 'Name', req=True), field('pk-phone', 'Phone number', 'தொலைபேசி எண்', 'Phone', 'tel', True)],
        [field('pk-model', 'Phone model', 'போன் மாடல்', 'Phone model', req=True), field('pk-area', 'Your area in Perambalur', 'பெரம்பலூரில் உங்கள் பகுதி', 'Area', req=True)],
        field('pk-time', 'Preferred time', 'விருப்பமான நேரம்', 'Preferred time', opts=['', '9:30 AM to 12 PM', '12 PM to 3 PM', '3 PM to 6 PM', '6 PM to 9 PM']),
        field('pk-issue', 'What is the problem?', 'என்ன பிரச்சினை?', 'Problem', 'textarea', ph='Cracked screen, battery drains fast...')],
        'Send pickup request on WhatsApp', 'பிக்அப் கோரிக்கையை வாட்ஸ்அப்பில் அனுப்ப')
    upd = form('updateForm', 'Hi AXESS, please share an update on my phone repair.', [
        [field('up-name', 'Name', 'பெயர்', 'Name', req=True), field('up-phone', 'Phone number', 'தொலைபேசி எண்', 'Phone', 'tel', True)],
        field('up-model', 'Phone model', 'போன் மாடல்', 'Phone model')],
        'Ask for a repair update', 'ரிப்பேர் நிலை கேட்க')
    b = head('Phone Repair & Service in Perambalur | AXESS',
             'Phone repair in Perambalur: display, battery, charging port, speaker, microphone, camera, liquid damage and eSIM support. Free phone pickup request on WhatsApp.',
             'services.html',
             'Services page of a mobile repair shop. Lists nine repair types with a WhatsApp estimate button each, and has two forms: a phone pickup request and a repair update request. Both forms prepare a WhatsApp message. Dark copper design, English and Tamil.')
    b += header('services.html')
    b += phero('Services', 'சேவைகள்', 'Phone repair and service', 'மொபைல் ரிப்பேர் & சர்வீஸ்', 'Send your phone model and the problem. We reply with an estimate before any work starts.', 'உங்கள் போன் மாடல், பிரச்சினையை அனுப்புங்கள். வேலை தொடங்கும் முன் மதிப்பீடு தெரிவிப்போம்.')
    b += f'''<section class="sec"><div class="wrap"><h2 class="t">{T('What we repair', 'என்னென்ன ரிப்பேர்')}</h2><div class="svc">{rep}</div>
<div class="panel" style="margin-top:30px"><h3>{T('What to tell us', 'என்ன சொல்ல வேண்டும்')}</h3><p>{T('Your phone model and what happened. For example, a cracked screen, a battery that drains quickly, or a phone that will not charge. Ask about parts and turnaround before you visit.', 'உங்கள் போன் மாடல் மற்றும் என்ன நடந்தது. உதாரணமாக உடைந்த டிஸ்ப்ளே, வேகமாக குறையும் பேட்டரி, சார்ஜ் ஆகாத போன். வருவதற்கு முன் பாகங்கள், எடுக்கும் நேரம் பற்றி கேளுங்கள்.')}</p></div></div></section>
<section class="sec alt" id="pickup"><div class="wrap two">
<div><h2 class="t">{T('Request a phone pickup', 'போன் பிக்அப் கோருங்கள்')}</h2><p class="lead">{T('Fill the form. It prepares a WhatsApp message for you to send. We arrange a pickup in Perambalur.', 'படிவத்தை நிரப்புங்கள். அனுப்ப வாட்ஸ்அப் செய்தி தயாராகும். பெரம்பலூரில் பிக்அப் ஏற்பாடு செய்வோம்.')}</p></div>
<div class="panel">{pick}</div></div></section>
<section class="sec" id="update"><div class="wrap two">
<div><h2 class="t">{T('Repair update', 'ரிப்பேர் நிலை')}</h2><p class="lead">{T('Already gave us your phone? Ask for an update and we reply on WhatsApp.', 'ஏற்கனவே போனை கொடுத்துள்ளீர்களா? நிலையை கேளுங்கள், வாட்ஸ்அப்பில் பதிலளிப்போம்.')}</p></div>
<div class="panel">{upd}</div></div></section>
'''
    b += footer(True)
    write('services.html', b)


def build_why():
    items = [
        ('Own ZenX range', 'எங்கள் சொந்த ZenX தொகுப்பு', 'Our own accessory brand, found only at AXESS.', 'எங்கள் சொந்த ஆக்சசரீஸ் பிராண்ட், AXESS-இல் மட்டும்.'),
        ('A wide range', 'பரந்த தொகுப்பு', 'From plain glass to tripods and ring lights, all in one place.', 'சாதாரண கிளாஸ் முதல் டிரைபாட், ரிங் லைட் வரை, ஒரே இடத்தில்.'),
        ('Repair and service', 'ரிப்பேர் & சர்வீஸ்', 'Display, battery, charging port, camera, eSIM and more.', 'டிஸ்ப்ளே, பேட்டரி, சார்ஜிங் போர்ட், கேமரா, eSIM மற்றும் பல.'),
        ('Delivery and pickup', 'டெலிவரி & பிக்அப்', 'Local delivery for accessories. Phone pickup for service.', 'ஆக்சசரீஸுக்கு உள்ளூர் டெலிவரி. சர்வீஸுக்கு போன் பிக்அப்.'),
        ('Easy payment', 'எளிய பணம் செலுத்தல்', 'We send a UPI QR on WhatsApp, or you can pay at the shop.', 'வாட்ஸ்அப்பில் UPI QR அனுப்புவோம், அல்லது கடையில் செலுத்தலாம்.'),
        ('Tamil and English', 'தமிழ் & ஆங்கிலம்', 'Talk to us in the language you are comfortable with.', 'உங்களுக்கு வசதியான மொழியில் பேசுங்கள்.'),
        ('Easy to find', 'எளிதில் கண்டறியலாம்', 'First floor of the New Municipal Building at the New Bus Stand, Perambalur.', 'பெரம்பலூர் புதிய பேருந்து நிலையத்தில் உள்ள புதிய நகராட்சி கட்டிடத்தின் முதல் தளம்.'),
        ('Trusted locally', 'உள்ளூரில் நம்பிக்கை', 'Around 3,000 customers in Perambalur have shopped with us.', 'பெரம்பலூரில் சுமார் 3,000 வாடிக்கையாளர்கள் எங்களிடம் வாங்கியுள்ளனர்.'),
    ]
    rs = ''.join(f'<div class="reason"><h3>{T(a, b)}</h3><p>{T(c, d)}</p></div>' for a, b, c, d in items)
    b = head('Why AXESS | Mobile accessories and repair in Perambalur',
             'Why shop at AXESS Perambalur: our own ZenX range, a wide choice of accessories, phone repair, local delivery, phone pickup, UPI QR payment and Tamil and English help.',
             'why-axess.html',
             'About page listing eight reasons to choose a mobile accessories and repair shop in a small town, with call, WhatsApp and directions buttons. Dark copper design, English and Tamil.')
    b += header('why-axess.html')
    b += phero('Why AXESS', 'ஏன் AXESS', 'Why AXESS?', 'ஏன் AXESS?', 'A local shop, building a better range for Perambalur.', 'பெரம்பலூருக்காக சிறந்த தொகுப்பை உருவாக்கும் உள்ளூர் கடை.')
    b += f'''<section class="sec"><div class="wrap"><figure class="pfig"><img src="img/why-axess.jpg" alt="An AXESS team member showing a tempered glass pack and a clear screen guard to two customers at the shop counter" width="1400" height="933" loading="lazy"><figcaption>{T('Our team helps you pick the right tempered glass for your phone.', 'உங்கள் போனுக்கு சரியான டெம்பர்டு கிளாஸைத் தேர்ந்தெடுக்க எங்கள் குழு உதவும்.')}</figcaption></figure>
<div class="reasons" style="margin-top:0">{rs}</div>
<div class="cta" style="margin-top:34px"><a class="btn fill" href="tel:{TEL}">{CALLI}{T('Call', 'அழைக்க')} {PH}</a><a class="btn wa" href="{wa('Hi AXESS, I have an enquiry.')}" target="_blank" rel="noopener">{WAI}WhatsApp</a><a class="btn" href="{MAPS}" target="_blank" rel="noopener">{PINI}{T('Directions', 'வழி')}</a></div>
<div class="panel" style="margin-top:30px"><h3>{T('Business and bulk orders', 'வணிக மற்றும் மொத்த ஆர்டர்')}</h3><p>{T('Need accessories for your shop or office? Request a quote and tell us if you need a GST invoice.', 'உங்கள் கடை அல்லது அலுவலகத்துக்கு ஆக்சசரீஸ் வேண்டுமா? விலைப்புள்ளி கேளுங்கள், GST பில் தேவையா என்று சொல்லுங்கள்.')}</p><div class="cta"><a class="btn" href="get-a-quote.html">{T('Get a quote', 'விலைப்புள்ளி கேட்க')}</a></div></div>
</div></section>
'''
    b += map_embed()
    b += footer()
    write('why-axess.html', b)


def build_contact():
    cb = form('callbackForm', 'Hi AXESS, please call me back.', [
        [field('cb-name', 'Name', 'பெயர்', 'Name', req=True), field('cb-phone', 'Phone number', 'தொலைபேசி எண்', 'Phone', 'tel', True)],
        field('cb-time', 'Preferred time', 'விருப்பமான நேரம்', 'Preferred time', opts=['', 'Any time during store hours', '9:30 AM to 12 PM', '12 PM to 3 PM', '3 PM to 6 PM', '6 PM to 9 PM']),
        field('cb-note', 'What would you like help with?', 'என்ன உதவி வேண்டும்?', 'Help needed', 'textarea')],
        'Request a callback on WhatsApp', 'அழைப்பு கோர வாட்ஸ்அப்பில்')
    b = head('Contact Us | AXESS Perambalur',
             'Contact AXESS at Shop 16-17, First Floor, New Municipal Building, New Bus Stand, Perambalur. Call, WhatsApp, request a callback or get directions on Google Maps. Open daily 9:30 AM to 9:30 PM.',
             'contact-us.html',
             'Contact page of a mobile accessories shop with address, opening hours, phone, WhatsApp, email, a Google Maps directions button and a callback request form that prepares a WhatsApp message. Dark copper design, English and Tamil.',
             f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact AXESS", "url": SITE + "contact-us.html"}, ensure_ascii=False)}</script>\n')
    b += header('contact-us.html')
    b += phero('Contact Us', 'தொடர்புக்கு', 'Contact us', 'தொடர்புக்கு', 'Visit, call or message us. We reply fastest on WhatsApp.', 'வருகை தாருங்கள், அழையுங்கள் அல்லது செய்தி அனுப்புங்கள். வாட்ஸ்அப்பில் விரைவாக பதிலளிப்போம்.')
    b += f'''<section class="sec visit"><div class="wrap two">
<div class="panel"><h2>{T('Visit AXESS', 'AXESS-க்கு வாருங்கள்')}</h2>
<dl style="margin-top:16px;display:grid;gap:18px">
<div><dt>{T('Address', 'முகவரி')}</dt><dd>Shop No 16-17, First Floor, New Municipal Building, New Bus Stand, Perambalur 621212, Tamil Nadu<div class="landmark">{T(LM_EN, LM_TA)}</div></dd></div>
<div><dt>{T('Open', 'நேரம்')}</dt><dd>{T('Every day, 9:30 AM to 9:30 PM', 'தினமும் காலை 9:30 முதல் இரவு 9:30 வரை')}</dd></div>
<div><dt>{T('Mobile and WhatsApp', 'மொபைல் & வாட்ஸ்அப்')}</dt><dd class="big"><a href="tel:{TEL}">{PH}</a></dd><dd><a href="tel:{LANDTEL}">{LANDLINE}</a> ({T("landline", "லேண்ட்லைன்")})</dd></div>
<div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div></dl>
<div class="acts"><a class="btn fill" href="tel:{TEL}">{CALLI}{T('Call', 'அழைக்க')}</a><a class="btn wa" href="{wa('Hi AXESS, I have an enquiry.')}" target="_blank" rel="noopener">{WAI}WhatsApp</a><a class="btn" href="{MAPS}" target="_blank" rel="noopener">{PINI}{T('Directions', 'வழி')}</a></div>
<div class="acts"><a class="btn sm" href="get-a-quote.html">{T('Get a business quote', 'வணிக விலைப்புள்ளி')}</a></div></div>
<div class="panel"><h2>{T('Request a callback', 'அழைப்பு கோருங்கள்')}</h2><p>{T('Tell us when to call. The form prepares a WhatsApp message.', 'எப்போது அழைக்க வேண்டும் என்று சொல்லுங்கள். படிவம் வாட்ஸ்அப் செய்தியை தயார் செய்யும்.')}</p>{cb}</div>
</div></section>
<section class="sec"><div class="wrap">{shopfig('wide')}</div></section>
<section class="sec alt"><div class="wrap two">
<div class="panel"><h3>{T('Before you visit', 'வருவதற்கு முன்')}</h3><ul>
<li>{T('WhatsApp us the item name to confirm price and stock.', 'விலை, ஸ்டாக்கை உறுதி செய்ய பொருளின் பெயரை வாட்ஸ்அப்பில் அனுப்புங்கள்.')}</li>
<li>{T('For repairs, bring the phone and tell us the problem. We give an estimate first.', 'ரிப்பேருக்கு போனுடன் வந்து பிரச்சினையை சொல்லுங்கள். முதலில் மதிப்பீடு தருவோம்.')}</li>
<li>{T('Cannot come? Ask for local delivery or a phone pickup.', 'வர முடியவில்லையா? உள்ளூர் டெலிவரி அல்லது போன் பிக்அப் கேளுங்கள்.')}</li></ul></div>
<div class="panel"><h3>{T('Find us', 'எங்களை கண்டறிய')}</h3><p>{T('First floor of the New Municipal Building, at the New Bus Stand in Perambalur.', 'பெரம்பலூர் புதிய பேருந்து நிலையத்தில் உள்ள புதிய நகராட்சி கட்டிடத்தின் முதல் தளம்.')}</p><div class="cta"><a class="btn fill" href="{MAPS}" target="_blank" rel="noopener">{PINI}{T('Open in Google Maps', 'Google Maps-இல் திறக்க')}</a></div></div>
</div></section>
'''
    b += map_embed()
    b += review_block()
    b += footer(True)
    write('contact-us.html', b)


def build_quote():
    q = form('quoteForm', 'Hi AXESS, I would like a quote for my business.', [
        [field('qt-name', 'Your name', 'உங்கள் பெயர்', 'Name', req=True), field('qt-phone', 'Phone number', 'தொலைபேசி எண்', 'Phone', 'tel', True)],
        field('qt-org', 'Business or organisation', 'நிறுவனம்', 'Business'),
        field('qt-items', 'Items and quantity', 'பொருட்கள் மற்றும் எண்ணிக்கை', 'Items and quantity', 'textarea', True, ph='200 tempered glass, 50 chargers...'),
        field('qt-gst', 'I need a GST invoice', 'எனக்கு GST பில் வேண்டும்', 'GST invoice', 'checkbox')],
        'Request quote on WhatsApp', 'விலைப்புள்ளியை வாட்ஸ்அப்பில் கேட்க')
    b = head('Get a Quote | Business and bulk orders | AXESS Perambalur',
             'Request a quote for business and bulk mobile accessories from AXESS Perambalur. Tell us the items, quantity and whether you need a GST invoice.',
             'get-a-quote.html',
             'Quote request page for business and bulk accessory orders. One form collects name, phone, business, items and a GST invoice tick box, then prepares a WhatsApp message. Dark copper design.')
    b += header('')
    b += phero('Get a Quote', 'விலைப்புள்ளி', 'Business and bulk quote', 'வணிக மற்றும் மொத்த விலைப்புள்ளி', 'Tell us what you need. We reply on WhatsApp with prices.', 'உங்களுக்கு என்ன வேண்டும் என்று சொல்லுங்கள். வாட்ஸ்அப்பில் விலையுடன் பதிலளிப்போம்.')
    b += f'<section class="sec"><div class="wrap" style="max-width:760px"><div class="panel">{q}</div></div></section>\n'
    b += footer(True)
    write('get-a-quote.html', b)


def build_sitemap_page():
    rows = [
        ('index.html', 'Home', 'முகப்பு', 'Slides, ZenX, categories, shop, repairs, FAQ', 'ஸ்லைடு, ZenX, வகைகள், கடை, ரிப்பேர், கேள்விகள்'),
        ('models.html', 'Phone models', 'போன் மாடல்', 'Find accessories by brand and model', 'பிராண்ட், மாடல் வாரியாக ஆக்சசரீஸ்'),
        ('zenx.html', 'ZenX', 'ZenX', 'Our own accessory range', 'எங்கள் சொந்த ஆக்சசரீஸ் தொகுப்பு'),
        ('services.html', 'Services', 'சேவைகள்', 'Phone repair, pickup request, repair update', 'போன் ரிப்பேர், பிக்அப், நிலை'),
        ('why-axess.html', 'Why AXESS', 'ஏன் AXESS', 'Reasons to shop with us', 'எங்களிடம் வாங்க காரணங்கள்'),
        ('contact-us.html', 'Contact Us', 'தொடர்புக்கு', 'Address, hours, call, WhatsApp, callback', 'முகவரி, நேரம், அழைப்பு, வாட்ஸ்அப்'),
        ('get-a-quote.html', 'Get a Quote', 'விலைப்புள்ளி', 'Business and bulk orders', 'வணிக, மொத்த ஆர்டர்'),
        ('index.html#faq', 'Common questions', 'கேள்விகள்', 'Answers on delivery, pickup, payment', 'டெலிவரி, பிக்அப், பணம் செலுத்தல்'),
        ('index.html#visit', 'Visit AXESS', 'AXESS-க்கு வாருங்கள்', 'Address and map link', 'முகவரி, வரைபட இணைப்பு'),
    ] + MORE_ROWS
    li = ''.join(f'<li><a href="{h}">{T(en, ta)}<small>{T(d, dt)}</small></a></li>' for h, en, ta, d, dt in rows)
    b = head('Site Map | AXESS Perambalur', 'All pages of the AXESS Perambalur website: home, shop, ZenX, services, why AXESS, contact us and get a quote.', 'site-map.html',
             'Site map page listing every page and main section of a mobile accessories shop website, each as a link with a short description.')
    b += header('')
    b += phero('Site Map', 'தள வரைபடம்', 'Site map', 'தள வரைபடம்', 'Every page on this website.', 'இந்த இணையதளத்தின் அனைத்து பக்கங்கள்.')
    b += f'<section class="sec"><div class="wrap prose"><ul class="maplist">{li}</ul></div></section>\n'
    b += footer()
    write('site-map.html', b)


def build_404():
    b = head('Page not found | AXESS', 'This page was not found. Go to the AXESS home page.', '404.html',
             'Page not found message for a mobile accessories shop website with buttons to go home or open WhatsApp.')
    b += header('')
    b += f'''<section class="sec"><div class="wrap prose"><h1 style="font-size:clamp(32px,5vw,52px)">{T('Page not found', 'பக்கம் கிடைக்கவில்லை')}</h1>
<p class="lead" style="color:var(--muted);margin-top:12px">{T('This page does not exist. Try the home page or message us on WhatsApp.', 'இந்தப் பக்கம் இல்லை. முகப்புப் பக்கத்தைப் பாருங்கள் அல்லது வாட்ஸ்அப்பில் செய்தி அனுப்புங்கள்.')}</p>
<div class="cta"><a class="btn fill" href="index.html">{T('Go to home', 'முகப்புக்கு செல்ல')}</a><a class="btn wa" href="{wa('Hi AXESS, I have an enquiry.')}" target="_blank" rel="noopener">{WAI}WhatsApp</a></div></div></section>
'''
    b += footer()
    # keep the "not found" page out of Google
    b = b.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">')
    b = b.replace(f'<link rel="canonical" href="{SITE}404.html">\n', '')
    write('404.html', b)


def build_misc():
    urls = ''.join(f'<url><loc>{SITE}{"" if p == "index.html" else p}</loc></url>' for p in PAGES)
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write('site.webmanifest', json.dumps({
        "name": "AXESS Perambalur", "short_name": "AXESS", "start_url": "index.html", "display": "standalone",
        "background_color": "#101828", "theme_color": "#101828",
        "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')


exec(open(os.path.join(OUT, 'models_part.py'), encoding='utf-8').read())
exec(open(os.path.join(OUT, 'pages_part.py'), encoding='utf-8').read())
exec(open(os.path.join(OUT, 'extra_part.py'), encoding='utf-8').read())
exec(open(os.path.join(OUT, 'phonepages_part.py'), encoding='utf-8').read())
build_phone_pages(); build_index(); build_models(); build_zenx(); build_services(); build_why(); build_contact(); build_quote(); build_sitemap_page(); build_404(); build_return(); build_creators(); build_cases(); build_oem(); build_seo(); build_catalogue(); build_guides(); build_misc(); finalize_languages()
print('built')
