# ---------------------------------------------------------------- creators, cases, OEM, SEO pages, clip art
# exec'd from build.py (shares its globals)

# ---- extra line icons (80 grid)
I80.update({
    'mic': '<rect x="32" y="10" width="16" height="32" rx="8"/><path d="M22 34 C22 50 32 56 40 56 C48 56 58 50 58 34 M40 56 V70 M30 70 H50"/><path class="r" d="M32 24 H48"/>',
    'lav': '<rect class="rf" x="30" y="10" width="20" height="14" rx="4"/><path d="M40 24 C40 42 24 40 24 56 C24 66 40 68 40 68"/><circle class="r" cx="40" cy="68" r="5"/>',
    'gimbal': '<rect x="28" y="10" width="24" height="40" rx="5"/><circle class="r" cx="40" cy="30" r="6"/><path d="M40 50 V72 M30 72 H50 M18 20 C14 30 14 40 18 50 M62 20 C66 30 66 40 62 50"/>',
    'led': '<rect x="12" y="14" width="56" height="34" rx="5"/><path class="r" d="M22 24 H58 M22 31 H58 M22 38 H58"/><path d="M40 48 V72 M28 72 H52"/>',
    'selfie': '<rect x="28" y="8" width="24" height="36" rx="4"/><path class="r" d="M40 44 V56"/><rect x="35" y="56" width="10" height="16" rx="4"/>',
    'clip': '<rect x="18" y="28" width="44" height="30" rx="4"/><path class="r" d="M30 28 V14 H50 V28"/><path d="M40 58 V70"/>',
    'sd': '<path d="M22 10 H48 L60 22 V70 H22 Z"/><path class="r" d="M30 20 V30 M37 20 V30 M44 20 V30"/>',
    'action': '<rect x="14" y="22" width="52" height="38" rx="7"/><circle class="r" cx="40" cy="41" r="11"/><circle cx="40" cy="41" r="4" fill="currentColor"/><path d="M20 22 V16 H34 V22"/>',
    'phones': '<path d="M18 46 V38 C18 18 62 18 62 38 V46"/><rect class="rf" x="12" y="44" width="12" height="20" rx="5"/><rect class="rf" x="56" y="44" width="12" height="20" rx="5"/>',
    'smoke': '<rect x="22" y="8" width="36" height="64" rx="8"/><rect class="rf" x="26" y="12" width="28" height="56" rx="5" opacity=".35"/><rect class="r" x="28" y="14" width="16" height="16" rx="5"/>',
    'carprint': '<rect x="22" y="8" width="36" height="64" rx="8"/><path class="r" d="M27 54 Q28 49 34 48 L38 45 H44 L48 48 Q53 49 54 54 Z"/><circle cx="33" cy="55" r="2.5"/><circle cx="48" cy="55" r="2.5"/>',
})

# ---- section clip art (24 grid) placed in front of home and page headings
HI = {
    'zxH': '<path d="M12 3 L14 9 L20 12 L14 15 L12 21 L10 15 L4 12 L10 9 Z"/>',
    'catH': '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    'stH': '<path d="M9 6 H20 M9 12 H20 M9 18 H20"/><circle cx="5" cy="6" r="1.2"/><circle cx="5" cy="12" r="1.2"/><circle cx="5" cy="18" r="1.2"/>',
    'shH': '<path d="M5 8 H19 L18 20 H6 Z"/><path d="M9 8 V6 a3 3 0 0 1 6 0 V8"/>',
    'rpH': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M13 3 L11 9 L14 12 L10 16 L12 21"/>',
    'whyH': '<path d="M12 3 L19 6 V12 C19 16 16 19 12 21 C8 19 5 16 5 12 V6 Z"/><path d="M9 12 L11 14 L15 10"/>',
    'fqH': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5 a2.5 2.5 0 1 1 3.5 2.3 C12.3 12.2 12 12.7 12 13.5 M12 16.6 V16.7"/>',
    'viH': '<path d="M12 21 C12 21 5 14 5 9 a7 7 0 0 1 14 0 c0 5 -7 12 -7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'soH': '<path d="M4 5 H20 V16 H11 L6 20 V16 H4 Z"/>',
    'mrH': '<path d="M12 4 V20 M4 12 H20"/><circle cx="12" cy="12" r="9"/>',
    'kitH': '<rect x="4" y="8" width="16" height="12" rx="2"/><path d="M9 8 V5 H15 V8"/>',
    'gdH': '<rect x="3" y="7" width="18" height="12" rx="2"/><circle cx="12" cy="13" r="3.5"/><path d="M8 7 L9.5 4 H14.5 L16 7"/>',
    'grH': '<rect x="3" y="7" width="18" height="12" rx="2"/><circle cx="12" cy="13" r="3.5"/><path d="M8 7 L9.5 4 H14.5 L16 7"/>',
    'bdH': '<circle cx="12" cy="12" r="9"/><path d="M8 12 L11 15 L16 9"/>',
    'csH': '<rect x="8" y="3" width="8" height="18" rx="2"/><circle cx="12" cy="7" r="1.5"/>',
    'omH': '<path d="M6 4 H18 L19 20 H5 Z"/><path d="M9 9 H15"/>',
    'obH': '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M9 10 H15 M9 14 H13"/>',
    'sqH': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16 L21 21"/>',
    'swH': '<path d="M12 3 L14 9 L20 12 L14 15 L12 21 L10 15 L4 12 L10 9 Z"/>',
}


def clip_art(html):
    def rep(m):
        k = m.group(2)
        if k in HI and 'class="hi"' not in html[m.end():m.end() + 30]:
            return m.group(0) + f'<svg class="hi" viewBox="0 0 24 24" aria-hidden="true">{HI[k]}</svg>'
        return m.group(0)
    return re.sub(r'(<h2 class="t" id="(\w+)"[^>]*>)', rep, html)


# ---- illustrations
def creator_scene():
    return '''<svg class="scene" viewBox="0 0 600 372" role="img" aria-label="Illustration of a content creator recording a video with a phone on a ring light stand and a handheld microphone">
<defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b1f26"/><stop offset="1" stop-color="#0c1322"/></linearGradient>
<radialGradient id="glow" cx=".3" cy=".33" r=".55"><stop offset="0" stop-color="#7aa5ff" stop-opacity=".38"/><stop offset="1" stop-color="#7aa5ff" stop-opacity="0"/></radialGradient></defs>
<rect width="600" height="372" rx="24" fill="url(#sg)"/><rect width="600" height="372" rx="24" fill="url(#glow)"/>
<g fill="#7aa5ff" opacity=".8"><path d="M82 70 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4z"/><path d="M270 54 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z"/><path d="M560 120 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z"/></g>
<rect x="36" y="30" width="82" height="28" rx="14" fill="#101828"/><circle cx="55" cy="44" r="6" fill="#e5534b"/><text x="68" y="49" font-family="Inter,Arial,sans-serif" font-size="14" font-weight="700" fill="#f2f6ff">REC</text>
<rect x="0" y="338" width="600" height="34" fill="#12151a"/><rect x="0" y="334" width="600" height="8" fill="#2a3a58"/>
<path d="M170 300 L128 338 M170 300 L212 338 M170 300 V338" stroke="#3a414d" stroke-width="6" stroke-linecap="round"/>
<rect x="167" y="150" width="6" height="152" rx="3" fill="#3a414d"/>
<circle cx="170" cy="120" r="82" fill="none" stroke="#7aa5ff" stroke-opacity=".22" stroke-width="12"/>
<circle cx="170" cy="120" r="70" fill="none" stroke="#eaf2ff" stroke-width="13"/>
<circle cx="170" cy="120" r="56" fill="#0c1322"/>
<rect x="150" y="86" width="40" height="68" rx="7" fill="#101828" stroke="#8a919c" stroke-width="2.5"/><circle cx="160" cy="95" r="3.5" fill="#5b6573"/><path d="M156 112 L180 100 M156 130 L184 114" stroke="#7aa5ff" stroke-opacity=".5" stroke-width="3"/>
<path d="M320 338 V268 Q320 226 362 222 H438 Q480 226 480 268 V338 Z" fill="#2f6bff"/>
<path d="M376 222 Q400 242 424 222" fill="none" stroke="#1b3f99" stroke-width="5"/>
<rect x="388" y="194" width="24" height="32" fill="#b97a54"/>
<ellipse cx="400" cy="160" rx="36" ry="40" fill="#c58b63"/>
<path d="M364 156 Q360 110 400 110 Q440 110 436 156 Q426 134 400 134 Q374 134 364 156 Z" fill="#14100d"/>
<circle cx="388" cy="164" r="3.2" fill="#1a1410"/><circle cx="412" cy="164" r="3.2" fill="#1a1410"/>
<path d="M388 180 Q400 191 412 180" stroke="#1a1410" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M360 162 Q356 104 400 104 Q444 104 440 162" fill="none" stroke="#e9eaee" stroke-width="7" stroke-linecap="round"/>
<rect x="350" y="148" width="15" height="34" rx="7" fill="#e9eaee"/><rect x="435" y="148" width="15" height="34" rx="7" fill="#e9eaee"/>
<path d="M472 252 Q512 254 512 214" stroke="#2f6bff" stroke-width="24" fill="none" stroke-linecap="round"/>
<rect x="503" y="150" width="14" height="52" rx="7" fill="#2a3a58"/><circle cx="510" cy="146" r="15" fill="#7aa5ff"/><path d="M498 146 H522 M510 133 V159" stroke="#1b3f99" stroke-width="1.5"/>
<circle cx="510" cy="208" r="12" fill="#c58b63"/>
<rect x="236" y="312" width="42" height="26" rx="5" fill="#162036" stroke="#8a919c" stroke-width="2"/><circle cx="257" cy="325" r="7" fill="none" stroke="#7aa5ff" stroke-width="2.5"/>
<path d="M292 338 V318 L298 312 H314 V338 Z" fill="#3a414d"/><path d="M299 320 V328 M304 320 V328 M309 320 V328" stroke="#7aa5ff" stroke-width="2"/>
<rect x="540" y="296" width="30" height="42" rx="4" fill="#162036" stroke="#3a414d" stroke-width="2"/><rect x="546" y="302" width="18" height="12" rx="2" fill="#7aa5ff" opacity=".7"/>
</svg>'''


def rr(x, y, w, h, r):
    return f'M{x+r} {y} H{x+w-r} A{r} {r} 0 0 1 {x+w} {y+r} V{y+h-r} A{r} {r} 0 0 1 {x+w-r} {y+h} H{x+r} A{r} {r} 0 0 1 {x} {y+h-r} V{y+r} A{r} {r} 0 0 1 {x+r} {y} Z'


def phone_mock(kind):
    g = 'pg' + kind
    defs = f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a6a86"/><stop offset="1" stop-color="#232a38"/></linearGradient>' \
           f'<linearGradient id="{g}s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3d7bff"/><stop offset="1" stop-color="#171a21"/></linearGradient></defs>'
    cam = ('<rect x="12" y="12" width="56" height="60" rx="16" fill="#0b0c0f" stroke="#4a515c" stroke-width="2"/>'
           '<circle cx="30" cy="31" r="10" fill="#162036" stroke="#7b8490" stroke-width="2"/><circle cx="30" cy="31" r="4.5" fill="#2a3a55"/>'
           '<circle cx="52" cy="31" r="10" fill="#162036" stroke="#7b8490" stroke-width="2"/><circle cx="52" cy="31" r="4.5" fill="#2a3a55"/>'
           '<circle cx="41" cy="58" r="5" fill="#f1d9b5"/>')
    hole = rr(8, 8, 64, 68, 18)
    outer = rr(-4, -4, 168, 308, 32)
    if kind == 'glass':
        body = (f'<rect x="0" y="0" width="160" height="300" rx="26" fill="#0b0c0f" stroke="#4a515c" stroke-width="2"/>'
                f'<rect x="8" y="8" width="144" height="284" rx="19" fill="url(#{g}s)"/><rect x="58" y="15" width="44" height="11" rx="5.5" fill="#0b0c0f"/>'
                '<text x="80" y="170" text-anchor="middle" font-family="Poppins,Arial,sans-serif" font-size="30" font-weight="500" fill="#f2f6ff" opacity=".9">12:30</text>'
                f'<rect x="8" y="8" width="144" height="284" rx="19" fill="#fff" fill-opacity=".05" stroke="#fff" stroke-opacity=".8" stroke-width="2.5"/>'
                '<rect x="14" y="14" width="132" height="272" rx="15" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="1.5" stroke-dasharray="5 5"/>'
                '<path d="M8 130 L128 8 H152 V30 L8 190 Z" fill="#fff" fill-opacity=".13"/>')
    else:
        body = f'<rect x="0" y="0" width="160" height="300" rx="26" fill="url(#{g})"/>' + cam
        if kind == 'clear':
            body += (f'<path d="{outer} {hole}" fill="#fff" fill-opacity=".08" fill-rule="evenodd" stroke="#fff" stroke-opacity=".8" stroke-width="3"/>'
                     f'<path d="{rr(4, 4, 152, 292, 24)}" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="1.5"/>'
                     f'<rect x="6" y="8" width="64" height="68" rx="18" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="3"/>'
                     '<path d="M96 6 L150 6 L150 22 L70 296 H48 Z" fill="#fff" fill-opacity=".12"/>')
        elif kind == 'smoke':
            body += (f'<path d="{outer} {hole}" fill="#15171c" fill-opacity=".66" fill-rule="evenodd" stroke="#8a919c" stroke-opacity=".7" stroke-width="3"/>'
                     f'<rect x="6" y="8" width="64" height="68" rx="18" fill="none" stroke="#c9ced6" stroke-opacity=".7" stroke-width="3"/>'
                     '<path d="M96 6 L150 6 L150 22 L70 296 H48 Z" fill="#fff" fill-opacity=".09"/>')
        else:  # car theme
            body += (f'<path d="{outer} {hole}" fill="#162036" fill-rule="evenodd" stroke="#7aa5ff" stroke-opacity=".8" stroke-width="3"/>'
                     f'<rect x="6" y="8" width="64" height="68" rx="18" fill="none" stroke="#7aa5ff" stroke-width="3"/>'
                     '<path d="M120 90 L160 90 L160 130 Z M96 90 L112 90 L160 170 L160 190 Z" fill="#2f6bff" fill-opacity=".28"/>'
                     '<path d="M14 168 H62 M8 180 H52 M20 192 H46" stroke="#bcd2ff" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>'
                     '<g transform="translate(18 190) scale(1.2)"><path d="M2 30 Q4 18 22 15 L38 6 Q52 2 68 6 L84 15 Q100 18 102 30 Z" fill="#2f6bff"/>'
                     '<path d="M40 10 L51 6 L64 7 L76 14 L36 14 Z" fill="#162036" fill-opacity=".6"/>'
                     '<circle cx="26" cy="31" r="8" fill="#0c1322" stroke="#bcd2ff" stroke-width="2"/><circle cx="78" cy="31" r="8" fill="#0c1322" stroke="#bcd2ff" stroke-width="2"/></g>'
                     '<path d="M26 270 H134" stroke="#bcd2ff" stroke-opacity=".6" stroke-width="3" stroke-dasharray="14 10" stroke-linecap="round"/>')
    return f'<svg class="mock" viewBox="-8 -8 176 316" role="img" aria-label="Mockup of a {kind} phone product">{defs}{body}</svg>'


# ---- small helpers
def pg(path, title, desc, search, active, extra=''):
    return head(title, desc, path, search, extra) + header(active)


def btnwa(msg, label_en, label_ta, cls='btn wa sm'):
    return f'<a class="{cls}" href="{wa(msg)}" target="_blank" rel="noopener">{WAI}{T(label_en, label_ta)}</a>'


def pcard(icon, name, d_en, d_ta, msg, img=None, mock=None, extra='', name_ta=None):
    if mock:
        pic = f'<div class="pic mk">{mock}</div>'
    elif img:
        pic = f'<div class="pic"><img src="{img}" alt="" width="640" height="640" loading="lazy"></div>'
    else:
        pic = f'<div class="pic">{svg80(icon)}</div>'
    nm = T(name, name_ta) if name_ta else e(name)
    return (f'<article class="card"><div class="pic-wrap">{pic}</div><div class="bd"><h3>{nm}</h3><p>{T(d_en, d_ta)}</p>{extra}'
            f'{btnwa(msg, "Check price and stock", "விலை, ஸ்டாக் பார்க்க")}</div></article>')


SAMPLE = lambda: f'<span class="sample">{T("Mockup with sample items. Real products, photos and prices coming soon.", "மாதிரி பொருட்களுடன் வடிவம். உண்மையான பொருட்கள், படங்கள், விலைகள் விரைவில்.")}</span>'

SEO = [
    {
        'slug': 'mobile-accessories-perambalur.html',
        'link': ('Mobile accessories', 'மொபைல் ஆக்சசரீஸ்'),
        'title': 'Mobile Accessories Shop in Perambalur | AXESS, New Bus Stand',
        'desc': 'AXESS is a mobile accessories shop at the New Bus Stand, Perambalur. Tempered glass, cases, chargers, cables, car holders, tripods, ring lights and the ZenX range. Check price and stock on WhatsApp.',
        'h1': ('Mobile accessories shop in Perambalur', 'பெரம்பலூரில் மொபைல் ஆக்சசரீஸ் கடை'),
        'intro': ('AXESS is a mobile accessories shop on the first floor of the New Municipal Building at the New Bus Stand, Perambalur. You can find tempered glass, cases, chargers, cables, car holders, tripods and ring lights, along with our own ZenX range. Tell us your phone model and we show you what fits.',
                  'AXESS பெரம்பலூர் புதிய பேருந்து நிலையத்தில், புதிய நகராட்சி கட்டடத்தின் முதல் தளத்தில் உள்ள மொபைல் ஆக்சசரீஸ் கடை. டெம்பர்டு கிளாஸ், கேஸ், சார்ஜர், கேபிள், கார் ஹோல்டர், டிரைபாட், ரிங் லைட் மற்றும் எங்கள் சொந்த ZenX தொகுப்பு இங்கே கிடைக்கும். உங்கள் போன் மாடலைச் சொல்லுங்கள், பொருந்துவதைக் காட்டுவோம்.'),
        'points': [('Tempered glass, cases and skins for popular models', 'பிரபல மாடல்களுக்கு டெம்பர்டு கிளாஸ், கேஸ், ஸ்கின்'),
                   ('Chargers, 100W chargers and C to C cables', 'சார்ஜர், 100W சார்ஜர், C to C கேபிள்'),
                   ('Car chargers and mobile holders for cars', 'கார் சார்ஜர், காருக்கான மொபைல் ஹோல்டர்'),
                   ('Tripods, ring lights and wooden mobile stands', 'டிரைபாட், ரிங் லைட், மர மொபைல் ஸ்டாண்ட்'),
                   ('Our own ZenX range, found only at AXESS', 'எங்கள் சொந்த ZenX தொகுப்பு, AXESS-இல் மட்டும்'),
                   ('Local delivery in Perambalur', 'பெரம்பலூரில் உள்ளூர் டெலிவரி')],
        'faq': [('Where is AXESS in Perambalur?', 'பெரம்பலூரில் AXESS எங்கே உள்ளது?', 'Shop No 16-17, First Floor, New Municipal Building, New Bus Stand, Perambalur 621212, opposite Vallalar Hotel. We are open every day from 9:30 AM to 9:30 PM.', 'கடை எண் 16-17, முதல் தளம், புதிய நகராட்சி கட்டடம், புதிய பேருந்து நிலையம், பெரம்பலூர் 621212, வள்ளலார் ஹோட்டல் எதிரில். தினமும் காலை 9:30 முதல் இரவு 9:30 வரை திறந்திருக்கும்.'),
                ('Can I check stock before I visit?', 'வருவதற்கு முன் ஸ்டாக் பார்க்கலாமா?', 'Yes. Send the item and your phone model on WhatsApp at +91 80988 44448 and we reply with price and stock.', 'பார்க்கலாம். பொருள், போன் மாடலை +91 80988 44448 வாட்ஸ்அப்பில் அனுப்புங்கள். விலை, ஸ்டாக்குடன் பதிலளிப்போம்.'),
                ('Do you deliver accessories?', 'ஆக்சசரீஸ் டெலிவரி உண்டா?', 'We offer local delivery in Perambalur. Ask us on WhatsApp about your area.', 'பெரம்பலூரில் உள்ளூர் டெலிவரி உண்டு. உங்கள் பகுதி பற்றி வாட்ஸ்அப்பில் கேளுங்கள்.')],
        'related': ['models.html', 'phone-cases-perambalur.html', 'chargers-cables-perambalur.html', 'oem-accessories.html'],
        'msg': 'Hi AXESS, I am looking for mobile accessories. ',
    },
    {
        'slug': 'mobile-repair-perambalur.html',
        'link': ('Mobile repair', 'மொபைல் ரிப்பேர்'),
        'title': 'Mobile Phone Repair in Perambalur | Display, Battery, Charging Port | AXESS',
        'desc': 'Mobile phone repair in Perambalur at AXESS, New Bus Stand. Display, battery, charging port, speaker, microphone, camera, buttons, liquid damage and eSIM support. Phone pickup for service.',
        'h1': ('Mobile phone repair in Perambalur', 'பெரம்பலூரில் மொபைல் போன் ரிப்பேர்'),
        'intro': ('Is your phone screen broken, the battery weak or the charging port loose? Send us your phone model and the problem on WhatsApp and we reply with an estimate. We also offer phone pickup for service, so you do not need to travel.',
                  'போன் திரை உடைந்ததா, பேட்டரி பலவீனமா, சார்ஜிங் போர்ட் தளர்ந்ததா? போன் மாடல், பிரச்சினையை வாட்ஸ்அப்பில் அனுப்புங்கள், மதிப்பீட்டுடன் பதிலளிப்போம். சர்வீஸுக்கு போன் பிக்அப்பும் உண்டு, நீங்கள் வர வேண்டியதில்லை.'),
        'points': [('Display repair', 'டிஸ்ப்ளே ரிப்பேர்'), ('Battery replacement', 'பேட்டரி மாற்றம்'), ('Charging port repair', 'சார்ஜிங் போர்ட் ரிப்பேர்'),
                   ('Speaker and microphone', 'ஸ்பீக்கர், மைக்ரோஃபோன்'), ('Volume and power button strips', 'வால்யூம், பவர் பட்டன் ஸ்ட்ரிப்'),
                   ('Liquid damage, camera and eSIM support', 'லிக்விட் டேமேஜ், கேமரா, eSIM சப்போர்ட்')],
        'faq': [('How do I get a repair estimate?', 'ரிப்பேர் மதிப்பீடு எப்படி பெறுவது?', 'Send your phone model and the problem on WhatsApp. We reply with an estimate.', 'போன் மாடல், பிரச்சினையை வாட்ஸ்அப்பில் அனுப்புங்கள். மதிப்பீட்டுடன் பதிலளிப்போம்.'),
                ('Can you pick up my phone for repair?', 'ரிப்பேருக்கு என் போனை பிக்அப் செய்வீர்களா?', 'Yes, phone pickup for service is available. Message us your address on WhatsApp.', 'ஆம், சர்வீஸுக்கு போன் பிக்அப் உண்டு. உங்கள் முகவரியை வாட்ஸ்அப்பில் அனுப்புங்கள்.'),
                ('Which repairs do you do?', 'எந்த ரிப்பேர்கள் செய்கிறீர்கள்?', 'Display, battery, charging port, speaker, microphone, volume and power button strips, liquid damage, camera and eSIM support.', 'டிஸ்ப்ளே, பேட்டரி, சார்ஜிங் போர்ட், ஸ்பீக்கர், மைக்ரோஃபோன், வால்யூம், பவர் பட்டன் ஸ்ட்ரிப், லிக்விட் டேமேஜ், கேமரா, eSIM சப்போர்ட்.')],
        'related': ['services.html', 'tempered-glass-perambalur.html', 'contact-us.html'],
        'msg': 'Hi AXESS, I need a repair estimate. My phone model and the problem: ',
    },
    {
        'slug': 'tempered-glass-perambalur.html',
        'link': ('Tempered glass', 'டெம்பர்டு கிளாஸ்'),
        'title': 'Tempered Glass and Screen Guard in Perambalur | AXESS',
        'desc': 'Tempered glass, screen guards and camera protectors for your phone model at AXESS Perambalur, New Bus Stand. Pick your brand and model, then check price and stock on WhatsApp.',
        'h1': ('Tempered glass and screen guard in Perambalur', 'பெரம்பலூரில் டெம்பர்டு கிளாஸ், ஸ்கிரீன் கார்டு'),
        'intro': ('A good screen guard saves you an expensive display repair. At AXESS you can pick your phone brand and model and see the tempered glass that fits. We also have camera protectors and ZenX Armor Glass from our own range.',
                  'நல்ல ஸ்கிரீன் கார்டு விலை உயர்ந்த டிஸ்ப்ளே ரிப்பேரைத் தவிர்க்கும். AXESS-இல் போன் பிராண்ட், மாடலைத் தேர்ந்தெடுத்து பொருந்தும் டெம்பர்டு கிளாஸைப் பாருங்கள். கேமரா ப்ரொடெக்டர்களும், எங்கள் சொந்த ZenX Armor Glass-உம் உண்டு.'),
        'points': [('Plain clear tempered glass', 'சாதாரண தெளிவான டெம்பர்டு கிளாஸ்'), ('Camera lens protectors', 'கேமரா லென்ஸ் ப்ரொடெக்டர்'),
                   ('ZenX Armor Glass from our own range', 'எங்கள் சொந்த ZenX Armor Glass'), ('Glass for iPhone, Samsung, Vivo, OPPO, Realme, Redmi and more', 'iPhone, Samsung, Vivo, OPPO, Realme, Redmi மற்றும் பலவற்றுக்கு கிளாஸ்')],
        'faq': [('How do I find the glass for my phone?', 'என் போனுக்கான கிளாஸை எப்படி கண்டுபிடிப்பது?', 'Open the Phone models page, pick your brand and model, and tap Check price and stock. We confirm the exact fit on WhatsApp.', 'போன் மாடல் பக்கத்தில் பிராண்ட், மாடலைத் தேர்ந்தெடுத்து "விலை, ஸ்டாக் பார்க்க" அழுத்துங்கள். பொருத்தத்தை வாட்ஸ்அப்பில் உறுதி செய்வோம்.'),
                ('Do you have camera protectors?', 'கேமரா ப்ரொடெக்டர் உள்ளதா?', 'Yes, camera protectors are part of our range. Send your model on WhatsApp to check stock.', 'ஆம், கேமரா ப்ரொடெக்டர்கள் எங்கள் தொகுப்பில் உள்ளன. ஸ்டாக் பார்க்க மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள்.')],
        'related': ['models.html', 'phone-cases-perambalur.html', 'cases.html'],
        'msg': 'Hi AXESS, I need tempered glass. My phone model is: ',
    },
    {
        'slug': 'phone-cases-perambalur.html',
        'link': ('Phone cases', 'போன் கேஸ்'),
        'title': 'Phone Cases and Back Covers in Perambalur | Transparent, Smoke, Printed | AXESS',
        'desc': 'Transparent cases, smoke cases and printed cases for your phone at AXESS Perambalur, New Bus Stand. Pick your model and check price and stock on WhatsApp.',
        'h1': ('Phone cases and back covers in Perambalur', 'பெரம்பலூரில் போன் கேஸ், பேக் கவர்'),
        'intro': ('Choose a clear case that shows your phone, a smoke case with a darker look, or a printed case such as the car theme. We also have the ZenX Shield Case. Tell us your model and we check what we have.',
                  'போனைக் காட்டும் தெளிவான கேஸ், அடர் தோற்றமுள்ள ஸ்மோக் கேஸ், அல்லது கார் தீம் போன்ற பிரிண்டட் கேஸ் தேர்ந்தெடுக்கலாம். ZenX Shield Case-உம் உண்டு. மாடலைச் சொல்லுங்கள், உள்ளதைப் பார்த்துச் சொல்கிறோம்.'),
        'points': [('Transparent cases', 'டிரான்ஸ்பரன்ட் கேஸ்'), ('Smoke cases', 'ஸ்மோக் கேஸ்'), ('Printed cases, including a car theme', 'கார் தீம் உள்ளிட்ட பிரிண்டட் கேஸ்'),
                   ('Printed mobile skins', 'பிரிண்டட் மொபைல் ஸ்கின்'), ('ZenX Shield Case from our own range', 'எங்கள் சொந்த ZenX Shield Case')],
        'faq': [('Do you have cases for Android phones?', 'ஆண்ட்ராய்டு போன்களுக்கு கேஸ் உள்ளதா?', 'Yes. Pick your brand and model on the Phone models page and check stock on WhatsApp.', 'ஆம். போன் மாடல் பக்கத்தில் பிராண்ட், மாடலைத் தேர்ந்தெடுத்து வாட்ஸ்அப்பில் ஸ்டாக் பாருங்கள்.'),
                ('Can I see the case designs?', 'கேஸ் டிசைன்களைப் பார்க்கலாமா?', 'See the Cases page for transparent, smoke and printed designs. Visit the shop to see more.', 'டிரான்ஸ்பரன்ட், ஸ்மோக், பிரிண்டட் டிசைன்களுக்கு கேஸ் பக்கத்தைப் பாருங்கள். மேலும் பார்க்க கடைக்கு வாருங்கள்.')],
        'related': ['cases.html', 'models.html', 'tempered-glass-perambalur.html'],
        'msg': 'Hi AXESS, I need a phone case. My phone model is: ',
    },
    {
        'slug': 'chargers-cables-perambalur.html',
        'link': ('Chargers and cables', 'சார்ஜர், கேபிள்'),
        'title': 'Mobile Chargers and Cables in Perambalur | 100W, Type-C, Car Charger | AXESS',
        'desc': 'Mobile chargers, 100W fast chargers, C to C cables, car chargers and OEM chargers at AXESS Perambalur, New Bus Stand. Check price and stock on WhatsApp.',
        'h1': ('Mobile chargers and cables in Perambalur', 'பெரம்பலூரில் மொபைல் சார்ஜர், கேபிள்'),
        'intro': ('Find a 100W charger for fast charging, a C to C cable, a car charger, or an original charger for your phone brand. Send your phone model on WhatsApp and we help you pick the right one.',
                  'வேகமான சார்ஜிங்குக்கு 100W சார்ஜர், C to C கேபிள், கார் சார்ஜர், அல்லது உங்கள் போன் பிராண்டின் ஒரிஜினல் சார்ஜர் கிடைக்கும். போன் மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள், சரியானதைத் தேர்ந்தெடுக்க உதவுவோம்.'),
        'points': [('100W fast chargers', '100W வேகமான சார்ஜர்'), ('Type-C to Type-C cables', 'Type-C to Type-C கேபிள்'), ('Car chargers', 'கார் சார்ஜர்'),
                   ('Brand OEM chargers and cables', 'பிராண்ட் OEM சார்ஜர், கேபிள்'), ('Lightning cables for older iPhones', 'பழைய iPhone-களுக்கு Lightning கேபிள்')],
        'faq': [('Do you have original (OEM) chargers?', 'ஒரிஜினல் (OEM) சார்ஜர் உள்ளதா?', 'See the OEM accessories page for Samsung, Apple, OPPO, Vivo, Google, Realme, Redmi and others, then ask for stock on WhatsApp.', 'Samsung, Apple, OPPO, Vivo, Google, Realme, Redmi மற்றும் பிறவற்றுக்கு OEM ஆக்சசரீஸ் பக்கத்தைப் பாருங்கள், பிறகு வாட்ஸ்அப்பில் ஸ்டாக் கேளுங்கள்.'),
                ('Which cable does my phone need?', 'என் போனுக்கு எந்த கேபிள் வேண்டும்?', 'Most new phones use Type-C. Older iPhones such as the 13 and 14 use Lightning. Pick your model on the Phone models page to see the port.', 'பெரும்பாலான புதிய போன்கள் Type-C பயன்படுத்தும். 13, 14 போன்ற பழைய iPhone-கள் Lightning பயன்படுத்தும். போர்ட்டைப் பார்க்க போன் மாடல் பக்கத்தில் மாடலைத் தேர்ந்தெடுங்கள்.')],
        'related': ['oem-accessories.html', 'models.html', 'mobile-accessories-perambalur.html'],
        'msg': 'Hi AXESS, I need a charger or cable. My phone model is: ',
    },
]

CORE_LINKS = [
    ('models.html', 'Phone models', 'போன் மாடல்'),
    ('creators.html', 'Content creators', 'கன்டென்ட் கிரியேட்டர்கள்'),
    ('cases.html', 'Cases and glass', 'கேஸ், கிளாஸ்'),
    ('oem-accessories.html', 'OEM accessories', 'OEM ஆக்சசரீஸ்'),
]
PAGES += ['creators.html', 'cases.html', 'oem-accessories.html'] + [s['slug'] for s in SEO]


def seo_links():
    items = ''.join(f'<a href="{h}">{T(a, b)}</a>' for h, a, b in CORE_LINKS[1:])
    items += ''.join(f'<a href="{s["slug"]}">{T(*s["link"])}</a>' for s in SEO)
    return f'<div class="seolinks"><h3>{T("Popular in Perambalur", "பெரம்பலூரில் பிரபலம்")}</h3><p>{items}</p></div>'


MORE_ROWS = [('return-policy.html', 'Return Policy', 'திருப்பி அளிக்கும் கொள்கை', 'Replacements and warranty', 'மாற்றீடு, வாரண்டி'),
             ('creators.html', 'Content creators', 'கன்டென்ட் கிரியேட்டர்கள்', 'Gadgets for recording and reels', 'ரெக்கார்டிங், ரீல்ஸ் கேஜெட்கள்'),
             ('cases.html', 'Cases and glass', 'கேஸ், கிளாஸ்', 'Plain glass, transparent, smoke and printed cases', 'கிளாஸ், டிரான்ஸ்பரன்ட், ஸ்மோக், பிரிண்டட் கேஸ்'),
             ('oem-accessories.html', 'OEM accessories', 'OEM ஆக்சசரீஸ்', 'Brand-original accessories', 'பிராண்ட் ஒரிஜினல் ஆக்சசரீஸ்')] + \
            [(s['slug'], s['link'][0], s['link'][1], s['h1'][0], s['h1'][1]) for s in SEO]


def more_strip():
    tiles = [('creators.html', 'tripod', 'For content creators', 'கன்டென்ட் கிரியேட்டர்களுக்கு', 'Tripods, ring lights, mics and gimbals', 'டிரைபாட், ரிங் லைட், மைக், ஜிம்பல்'),
             ('cases.html', 'case', 'Cases and glass', 'கேஸ், கிளாஸ்', 'Plain, transparent, smoke and printed', 'சாதாரண, டிரான்ஸ்பரன்ட், ஸ்மோக், பிரிண்டட்'),
             ('oem-accessories.html', 'charger', 'OEM accessories', 'OEM ஆக்சசரீஸ்', 'Samsung, Apple, OPPO, Vivo and more', 'Samsung, Apple, OPPO, Vivo மற்றும் பல')]
    t = ''.join(f'<a class="cat-tile" href="{h}"><span class="ci">{svg80(i)}</span><b>{T(a, b)}</b><span class="d">{T(c, d)}</span></a>' for h, i, a, b, c, d in tiles)
    return f'''<section class="sec" aria-labelledby="mrH"><div class="wrap"><h2 class="t" id="mrH">{T('More from AXESS', 'AXESS-இல் மேலும்')}</h2>
<div class="catgrid three">{t}</div></div></section>
'''


# ---------------------------------------------------------------- content creators
CREATOR_ITEMS = [
    ('tripod', 'Tripod', 'டிரைபாட்', 'A steady stand for reels, vlogs and live video.', 'ரீல்ஸ், வ்லாக், லைவ் வீடியோவுக்கு நிலையான ஸ்டாண்ட்.'),
    ('ring', 'Ring light', 'ரிங் லைட்', 'Even light on your face for videos and calls.', 'வீடியோ, அழைப்புகளுக்கு முகத்தில் சீரான வெளிச்சம்.'),
    ('led', 'LED light panel', 'LED லைட் பேனல்', 'Soft panel light for product shots and interviews.', 'பொருள் படங்கள், பேட்டிகளுக்கு மென்மையான வெளிச்சம்.'),
    ('gimbal', 'Gimbal stabiliser', 'ஜிம்பல் ஸ்டெபிலைசர்', 'Smooth walking shots without the shake.', 'குலுக்கல் இல்லாத நடைப்பயண ஷாட்கள்.'),
    ('lav', 'Wireless collar mic', 'வயர்லெஸ் காலர் மைக்', 'Clip-on mic for clear voice while you move.', 'நகரும்போதும் தெளிவான குரலுக்கு கிளிப்-ஆன் மைக்.'),
    ('lav', 'Wired lavalier mic', 'வயர்டு லேவலியர் மைக்', 'A simple clip mic for phones and cameras.', 'போன், கேமராவுக்கான எளிய கிளிப் மைக்.'),
    ('mic', 'USB and podcast mic', 'USB, பாட்காஸ்ட் மைக்', 'Clean sound for voice-overs, songs and podcasts.', 'வாய்ஸ்-ஓவர், பாடல், பாட்காஸ்டுக்கு தெளிவான ஒலி.'),
    ('selfie', 'Selfie stick with tripod', 'செல்ஃபி ஸ்டிக் டிரைபாட்', 'Handheld stick that also stands on a table.', 'கையில் பிடிக்கும் ஸ்டிக், மேசையிலும் நிற்கும்.'),
    ('clip', 'Phone clamp with cold shoe', 'போன் கிளாம்ப் (கோல்ட் ஷூ)', 'Hold your phone and add a light or mic on top.', 'போனைப் பிடித்து மேலே லைட், மைக் பொருத்தலாம்.'),
    ('stand', 'Desk mobile stand', 'மேசை மொபைல் ஸ்டாண்ட்', 'Hands-free stand for recording at a desk.', 'மேசையில் ரெக்கார்டிங்குக்கு கை இல்லாமல் வைக்கும் ஸ்டாண்ட்.'),
    ('sd', 'Memory card and reader', 'மெமரி கார்டு, ரீடர்', 'More space for long videos, with an OTG reader.', 'நீண்ட வீடியோக்களுக்கு இடம், OTG ரீடருடன்.'),
    ('action', 'Action camera', 'ஆக்ஷன் கேமரா', 'Compact camera for travel and bike videos.', 'பயணம், பைக் வீடியோக்களுக்கு சிறிய கேமரா.'),
    ('phones', 'Monitoring headphones', 'மானிட்டரிங் ஹெட்போன்', 'Hear your recording while you edit.', 'எடிட் செய்யும்போது ரெக்கார்டிங்கைக் கேளுங்கள்.'),
]
KITS = [
    ('Reels starter kit', 'ரீல்ஸ் ஸ்டார்டர் கிட்', ['Tripod', 'Ring light', 'Wireless collar mic'], ['டிரைபாட்', 'ரிங் லைட்', 'வயர்லெஸ் காலர் மைக்'], 'Everything to start posting reels.', 'ரீல்ஸ் போட தேவையான அனைத்தும்.'),
    ('Vlog kit', 'வ்லாக் கிட்', ['Gimbal stabiliser', 'Collar mic', 'Memory card'], ['ஜிம்பல்', 'காலர் மைக்', 'மெமரி கார்டு'], 'For walking and travel vlogs.', 'நடைப்பயண, பயண வ்லாக்குகளுக்கு.'),
    ('Voice and podcast kit', 'வாய்ஸ் & பாட்காஸ்ட் கிட்', ['USB mic', 'Desk stand', 'Headphones'], ['USB மைக்', 'மேசை ஸ்டாண்ட்', 'ஹெட்போன்'], 'For voice-overs, songs and podcasts.', 'வாய்ஸ்-ஓவர், பாடல், பாட்காஸ்டுக்கு.'),
    ('Shop live-selling kit', 'கடை லைவ் விற்பனை கிட்', ['Ring light', 'LED panel', 'Desk stand'], ['ரிங் லைட்', 'LED பேனல்', 'மேசை ஸ்டாண்ட்'], 'For shops selling on live video.', 'லைவ் வீடியோவில் விற்கும் கடைகளுக்கு.'),
]


def build_creators():
    cards = ''.join(pcard(i, n, d, dt, f'Hi AXESS, I need {n} for video recording. Please share price and stock.', name_ta=nt) for i, n, nt, d, dt in CREATOR_ITEMS)
    kits = ''
    for n, nt, items, items_t, d, dt in KITS:
        li = ''.join(f'<li>{T(a, b)}</li>' for a, b in zip(items, items_t))
        kits += (f'<article class="kit"><h3>{T(n, nt)}</h3><p>{T(d, dt)}</p><ul>{li}</ul>'
                 f'{btnwa("Hi AXESS, I would like the " + n + ". Please share what is included, price and stock.", "Ask about this kit", "இந்த கிட் பற்றி கேளுங்கள்")}</article>')
    b = pg('creators.html', 'Gadgets for Content Creators in Perambalur | Tripod, Ring Light, Mic | AXESS',
           'Recording gadgets for content creators at AXESS Perambalur: tripods, ring lights, LED panels, gimbals, wireless and USB mics, memory cards and action cameras. Check price and stock on WhatsApp.',
           'Page for content creators with an illustration of a creator recording a video, starter kits for reels, vlogs and podcasts, and a grid of recording gadgets with WhatsApp buttons. Dark copper design, English and Tamil.',
           'creators.html', jsonld_breadcrumb('creators.html', 'Content creators'))
    b += phero('Content creators', 'கன்டென்ட் கிரியேட்டர்கள்', 'Gadgets for content creators', 'கன்டென்ட் கிரியேட்டர்களுக்கான கேஜெட்கள்',
               'Light, sound and stability for your reels, vlogs, songs and live videos. All in one place in Perambalur.',
               'உங்கள் ரீல்ஸ், வ்லாக், பாடல், லைவ் வீடியோக்களுக்கு வெளிச்சம், ஒலி, நிலைத்தன்மை. பெரம்பலூரில் ஒரே இடத்தில்.')
    b += f'''<section class="sec"><div class="wrap split"><div>
<h2 class="t" id="gdH" style="font-size:clamp(26px,3.2vw,38px)">{T('Start recording today', 'இன்றே ரெக்கார்டிங்கைத் தொடங்குங்கள்')}</h2>
<p class="lead">{T('Tell us what you record and your budget. We suggest a simple setup that works with the phone you already have.', 'நீங்கள் எதை ரெக்கார்ட் செய்கிறீர்கள், பட்ஜெட் என்ன என்று சொல்லுங்கள். உங்களிடம் உள்ள போனுடன் வேலை செய்யும் எளிய செட்அப்பைப் பரிந்துரைப்போம்.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, I am a content creator. I record: ')}" target="_blank" rel="noopener">{WAI}{T('Tell us what you record', 'என்ன ரெக்கார்ட் செய்கிறீர்கள் என்று சொல்லுங்கள்')}</a>
<a class="btn" href="#kits">{T('See starter kits', 'ஸ்டார்டர் கிட்களைப் பார்க்க')}</a></div></div>
<div>{creator_scene()}</div></div></section>

<section class="sec alt" id="kits" aria-labelledby="kitH"><div class="wrap"><h2 class="t" id="kitH">{T('Starter kits', 'ஸ்டார்டர் கிட்கள்')}</h2>
<p class="lead">{T('Ready-made combinations. We confirm what is included, the price and the stock on WhatsApp.', 'தயாரான காம்பினேஷன்கள். என்ன உள்ளது, விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் உறுதி செய்வோம்.')}</p>
{SAMPLE()}<div class="kits">{kits}</div></div></section>

<section class="sec" aria-labelledby="gdH2"><div class="wrap"><h2 class="t" id="grH">{T('Recording gadgets', 'ரெக்கார்டிங் கேஜெட்கள்')}</h2>
<div class="grid" style="margin-top:22px">{cards}</div></div></section>

<section class="sec alt"><div class="wrap"><div class="panel"><h2>{T('Not sure what to buy?', 'என்ன வாங்குவது என்று தெரியவில்லையா?')}</h2>
<p>{T('Send your phone model and what you want to record. We suggest what works and what you can skip.', 'உங்கள் போன் மாடல், எதை ரெக்கார்ட் செய்ய விரும்புகிறீர்கள் என்று அனுப்புங்கள். எது பொருந்தும், எதை தவிர்க்கலாம் என்று சொல்கிறோம்.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, I want to start recording videos. My phone model: ')}" target="_blank" rel="noopener">{WAI}WhatsApp</a>
<a class="btn" href="models.html">{T('Phone models', 'போன் மாடல்')}</a></div></div></div></section>
'''
    b += footer()
    write('creators.html', clip_art(b.replace('id="grH"', 'id="grH"').replace('class="t" id="grH"', 'class="t" id="grH"')))


def jsonld_breadcrumb(path, name, faq=None):
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}
    out = [bc]
    if faq:
        out.append({"@context": "https://schema.org", "@type": "FAQPage",
                    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, _, a, _ in faq]})
    return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in out)


# ---------------------------------------------------------------- cases and glass mockups
def build_cases():
    items = [
        ('glass', 'Plain tempered glass', 'சாதாரண டெம்பர்டு கிளாஸ்', 'Clear, brandless screen glass. Pick your model for the exact size.', 'தெளிவான, பிராண்ட் இல்லாத ஸ்கிரீன் கிளாஸ். சரியான அளவுக்கு மாடலைத் தேர்ந்தெடுங்கள்.'),
        ('clear', 'Transparent case', 'டிரான்ஸ்பரன்ட் கேஸ்', 'Clear back case that shows your phone colour.', 'போனின் நிறத்தைக் காட்டும் தெளிவான பின் கேஸ்.'),
        ('smoke', 'Smoke case', 'ஸ்மோக் கேஸ்', 'A darker, smoky clear case with a premium look.', 'அடர் புகை நிறத்தில் தெளிவான கேஸ், பிரீமியம் தோற்றம்.'),
        ('car', 'Printed case, Car theme', 'பிரிண்டட் கேஸ், கார் தீம்', 'Printed back case with a sports car design.', 'ஸ்போர்ட்ஸ் கார் டிசைனுடன் பிரிண்டட் பின் கேஸ்.'),
    ]
    cards = ''
    for k, n, nt, d, dt in items:
        extra = f'<p class="tagline-mini">{T("Brandless", "பிராண்ட் இல்லாதது")}</p>'
        cards += pcard('case', n, d, dt, f'Hi AXESS, I need {n}. My phone model is: ', mock=phone_mock(k), extra=extra, name_ta=nt)
    b = pg('cases.html', 'Plain Tempered Glass, Transparent, Smoke and Car Theme Cases | AXESS Perambalur',
           'Plain tempered glass, transparent case, smoke case and printed car theme case for your phone at AXESS Perambalur. Pick your model and check price and stock on WhatsApp.',
           'Mockup page for four brandless phone products: plain tempered glass, a transparent case, a smoke case and a printed case with a car theme. Each has a drawn illustration, a model picker link and a WhatsApp button. Dark copper design, English and Tamil.',
           'cases.html', jsonld_breadcrumb('cases.html', 'Cases and glass'))
    b += phero('Cases and glass', 'கேஸ், கிளாஸ்', 'Plain glass and cases', 'சாதாரண கிளாஸ், கேஸ்கள்',
               'Four everyday products, brandless, for almost any phone model.', 'நான்கு தினசரி பொருட்கள், பிராண்ட் இல்லாதவை, கிட்டத்தட்ட எந்த போன் மாடலுக்கும்.')
    b += f'''<section class="sec"><div class="wrap"><h2 class="t" id="csH">{T('Pick a style', 'ஸ்டைலைத் தேர்ந்தெடுங்கள்')}</h2>
<p class="lead">{T('Choose the style, then choose your phone model. We confirm the fit on WhatsApp.', 'ஸ்டைலைத் தேர்ந்தெடுத்து, பிறகு உங்கள் போன் மாடலைத் தேர்ந்தெடுங்கள். பொருத்தத்தை வாட்ஸ்அப்பில் உறுதி செய்வோம்.')}</p>
<span class="sample">{T('Mockup drawings. We will replace these with photos of the real products.', 'மாதிரி படங்கள். உண்மையான பொருட்களின் புகைப்படங்களால் மாற்றுவோம்.')}</span>
<div class="grid four" style="margin-top:22px">{cards}</div>
<div class="cta" style="margin-top:28px"><a class="btn fill" href="models.html">{T('Choose your phone model', 'உங்கள் போன் மாடலைத் தேர்ந்தெடுங்கள்')}</a>
<a class="btn" href="tempered-glass-perambalur.html">{T('About tempered glass', 'டெம்பர்டு கிளாஸ் பற்றி')}</a></div></div></section>
'''
    b += footer()
    write('cases.html', clip_art(b))


# ---------------------------------------------------------------- OEM accessories
OEM = [
    ('Samsung', ['Charger', 'Cable', 'Earphones']),
    ('Apple', ['Charger', 'USB-C cable', 'Earphones']),
    ('OPPO', ['Charger', 'Cable', 'Earphones']),
    ('Vivo', ['Charger', 'Cable', 'Earphones']),
    ('Google', ['Charger', 'Cable', 'Earphones']),
    ('Realme', ['Charger', 'Cable', 'Earphones']),
    ('Redmi', ['Charger', 'Cable', 'Earphones']),
    ('Others', ['Charger', 'Cable', 'Earphones']),
]
OEM_TA = {'Charger': 'சார்ஜர்', 'Cable': 'கேபிள்', 'USB-C cable': 'USB-C கேபிள்', 'Earphones': 'இயர்போன்'}


def build_oem():
    cards = ''
    for brand, its in OEM:
        others = brand == 'Others'
        sub = T('Motorola, Nothing, OnePlus, POCO, Infinix, Tecno and more', 'Motorola, Nothing, OnePlus, POCO, Infinix, Tecno மற்றும் பல') if others else T('Original accessories for ' + brand + ' phones', brand + ' போன்களுக்கான ஒரிஜினல் ஆக்சசரீஸ்')
        chips = ''.join(f'<a class="oc" href="{wa("Hi AXESS, I need an OEM " + i.lower() + " for " + ("my phone brand: " if others else brand + ". Phone model: ") )}" target="_blank" rel="noopener">{T(i, OEM_TA[i])}</a>' for i in its)
        cards += (f'<article class="bcard"><div class="mono" aria-hidden="true">{brand[0]}</div><h3>{brand if not others else T("Other brands", "பிற பிராண்டுகள்")}</h3><p>{sub}</p>'
                  f'<div class="ocs">{chips}</div>{btnwa("Hi AXESS, please share OEM accessories stock for " + ("my phone brand: " if others else brand + ". Phone model: "), "Ask for OEM stock", "OEM ஸ்டாக் கேளுங்கள்")}</article>')
    b = pg('oem-accessories.html', 'OEM Accessories in Perambalur | Samsung, Apple, OPPO, Vivo, Google, Realme, Redmi | AXESS',
           'Brand OEM chargers, cables and earphones for Samsung, Apple, OPPO, Vivo, Google, Realme, Redmi and other phones at AXESS Perambalur. Ask for stock on WhatsApp.',
           'OEM accessories page with one card per phone brand (Samsung, Apple, OPPO, Vivo, Google, Realme, Redmi and others), each with charger, cable and earphones links that open WhatsApp. Dark copper design, English and Tamil.',
           'oem-accessories.html', jsonld_breadcrumb('oem-accessories.html', 'OEM accessories'))
    b += phero('OEM accessories', 'OEM ஆக்சசரீஸ்', 'OEM accessories by brand', 'பிராண்ட் வாரியாக OEM ஆக்சசரீஸ்',
               'Chargers, cables and earphones made by your phone brand. Pick your brand and ask for stock.',
               'உங்கள் போன் பிராண்ட் தயாரித்த சார்ஜர், கேபிள், இயர்போன். பிராண்டைத் தேர்ந்தெடுத்து ஸ்டாக் கேளுங்கள்.')
    b += f'''<section class="sec"><div class="wrap"><h2 class="t" id="obH">{T('Choose your brand', 'உங்கள் பிராண்டைத் தேர்ந்தெடுங்கள்')}</h2>
<p class="lead">{T('OEM means the accessory comes from the phone brand itself. Every OEM accessory comes with the brand warranty and a tax invoice. Stock changes, so we confirm availability and price on WhatsApp.', 'OEM என்றால் ஆக்சசரீஸ் போன் பிராண்டே தயாரித்தது. ஒவ்வொரு OEM ஆக்சசரீஸும் பிராண்ட் வாரண்டி, வரி விலைப்பட்டியலுடன் வரும். ஸ்டாக் மாறும், எனவே இருப்பு, விலையை வாட்ஸ்அப்பில் உறுதி செய்வோம்.')}</p>
<span class="sample">{T('Sample list. The brands and items will follow your real stock.', 'மாதிரி பட்டியல். பிராண்டுகள், பொருட்கள் உங்கள் உண்மையான ஸ்டாக்கைப் பின்பற்றும்.')}</span>
<div class="bgrid" style="margin-top:22px">{cards}</div>
<div class="panel" style="margin-top:34px"><h3>{T('Warranty on OEM accessories', 'OEM ஆக்சசரீஸ் வாரண்டி')}</h3><p>{T('OEM accessories carry the brand warranty, usually 6 to 12 months depending on the brand. Claims are handled at the brand service centre, and we guide you. You get a tax invoice with every OEM purchase.', 'OEM ஆக்சசரீஸ்களுக்கு பிராண்ட் வாரண்டி உண்டு, பொதுவாக பிராண்டைப் பொறுத்து 6 முதல் 12 மாதங்கள். க்ளெய்ம் அந்தந்த பிராண்ட் சர்வீஸ் சென்டரில் செய்யப்படும், நாங்கள் வழிகாட்டுவோம். ஒவ்வொரு OEM வாங்குதலுக்கும் வரி விலைப்பட்டியல் கிடைக்கும்.')} <a href="return-policy.html">{T('Read the return policy', 'திருப்பி அளிக்கும் கொள்கையைப் படிக்க')}</a></p></div>
<div class="panel" style="margin-top:18px"><h3>{T('Looking for a non-OEM option?', 'OEM அல்லாத தேர்வு வேண்டுமா?')}</h3><p>{T('We also have chargers and cables from other makers, and our own ZenX range.', 'பிற தயாரிப்பாளர்களின் சார்ஜர், கேபிள்களும், எங்கள் சொந்த ZenX தொகுப்பும் உண்டு.')}</p>
<div class="cta"><a class="btn" href="chargers-cables-perambalur.html">{T('Chargers and cables', 'சார்ஜர், கேபிள்')}</a><a class="btn" href="zenx.html">ZenX</a></div></div></div></section>
'''
    b += footer()
    write('oem-accessories.html', clip_art(b))


# ---------------------------------------------------------------- SEO landing pages
def build_seo():
    for s in SEO:
        rel = ''
        labels = {p[0]: p for p in CORE_LINKS}
        for r in s['related']:
            if r in labels:
                en, ta = labels[r][1], labels[r][2]
            else:
                en, ta = next(((x['link'][0], x['link'][1]) for x in SEO if x['slug'] == r), None) or {'services.html': ('Repair services', 'ரிப்பேர் சேவைகள்'), 'contact-us.html': ('Contact us', 'தொடர்புக்கு')}.get(r, (r, r))
            rel += f'<a class="btn sm" href="{r}">{T(en, ta)}</a>'
        pts = ''.join(f'<li>{T(a, c)}</li>' for a, c in s['points'])
        faq = ''.join(f'<details><summary>{T(q, qt)}</summary><p>{T(a, at)}</p></details>' for q, qt, a, at in s['faq'])
        h1 = s['h1']
        b = pg(s['slug'], s['title'], s['desc'],
               'Local search landing page for a mobile shop in Perambalur: intro, what the shop offers, questions and answers, address and hours, and WhatsApp, call and directions buttons. Dark copper design, English and Tamil.',
               '', jsonld_breadcrumb(s['slug'], s['link'][0], s['faq']))
        b += phero(s['link'][0], s['link'][1], h1[0], h1[1], s['intro'][0], s['intro'][1])
        b += f'''<section class="sec"><div class="wrap prose seo">
<h2 class="t" id="bdH">{T('What you can find', 'என்ன கிடைக்கும்')}</h2><ul class="ticks">{pts}</ul>
<div class="cta" style="margin-top:22px"><a class="btn wa" href="{wa(s['msg'])}" target="_blank" rel="noopener">{WAI}{T('Ask on WhatsApp', 'வாட்ஸ்அப்பில் கேளுங்கள்')}</a>
<a class="btn fill" href="tel:{TEL}">{CALLI}{PH}</a><a class="btn" href="{MAPS}" target="_blank" rel="noopener">{PINI}{T('Directions', 'வழி')}</a></div>
<h2 class="t" id="fqH" style="margin-top:44px">{T('Common questions', 'அடிக்கடி கேட்கப்படும் கேள்விகள்')}</h2>
<div class="faq"><div class="list">{faq}</div></div>
<div class="panel" style="margin-top:36px"><h3>{T('Visit AXESS, Perambalur', 'AXESS-க்கு வாருங்கள், பெரம்பலூர்')}</h3>
<p>Shop No 16-17, First Floor, New Municipal Building, New Bus Stand, Perambalur 621212. {T(LM_EN + '.', LM_TA + '.')}<br>{T('Open daily, 9:30 AM to 9:30 PM', 'தினமும் காலை 9:30 முதல் இரவு 9:30 வரை')}</p></div>
<h2 class="t" id="mrH" style="margin-top:36px;font-size:24px">{T('Related pages', 'தொடர்புடைய பக்கங்கள்')}</h2><div class="cta">{rel}</div>
</div></section>
'''
        b += footer()
        write(s['slug'], clip_art(b))


# ---------------------------------------------------------------- return policy
def build_return():
    secs = [
        ('shH', 'Accessories', 'ஆக்சசரீஸ்',
         'Most accessories such as cases, tempered glass, chargers and cables do not carry a warranty. We still take responsibility in genuine cases, and we are happy to replace the item. A few examples:',
         'கேஸ், டெம்பர்டு கிளாஸ், சார்ஜர், கேபிள் போன்ற பெரும்பாலான ஆக்சசரீஸ்களுக்கு வாரண்டி இல்லை. ஆனால் உண்மையான குறைபாடுகளுக்கு நாங்கள் பொறுப்பேற்று பொருளை மாற்றித் தருவோம். சில எடுத்துக்காட்டுகள்:',
         [('Tempered glass with air bubbles, reported within a few days or within a week', 'சில நாட்களுக்குள் அல்லது ஒரு வாரத்திற்குள் தெரிவிக்கப்படும் காற்றுக் குமிழி உள்ள டெம்பர்டு கிளாஸ்'),
          ('A case that does not fit the phone properly', 'போனுக்கு சரியாகப் பொருந்தாத கேஸ்'),
          ('A charger or cable that stops working within a few days', 'சில நாட்களுக்குள் வேலை செய்யாமல் போகும் சார்ஜர் அல்லது கேபிள்'),
          ('Tempered glass that is not compatible with your model', 'உங்கள் மாடலுக்குப் பொருந்தாத டெம்பர்டு கிளாஸ்')],
         'Please visit the shop with the item and we will check it and sort it out.', 'பொருளுடன் கடைக்கு வாருங்கள், நாங்கள் சரிபார்த்து தீர்வு தருவோம்.'),
        ('whyH', 'OEM accessories', 'OEM ஆக்சசரீஸ்',
         'OEM accessories are genuine and come with the brand warranty, usually 6 to 12 months depending on the brand. You also get a tax invoice. Warranty claims are made at the respective brand service centre, and we will guide you on how to go about it.',
         'OEM ஆக்சசரீஸ் ஒரிஜினல், பிராண்ட் வாரண்டியுடன் வரும், பொதுவாக பிராண்டைப் பொறுத்து 6 முதல் 12 மாதங்கள். வரி விலைப்பட்டியலும் கிடைக்கும். வாரண்டி க்ளெய்ம் அந்தந்த பிராண்ட் சர்வீஸ் சென்டரில் செய்யப்படும், எப்படி செய்வது என்று நாங்கள் வழிகாட்டுவோம்.',
         [], '', ''),
        ('obH', 'Orders and shipping', 'ஆர்டர், ஷிப்பிங்',
         'We do not sell online. Orders are confirmed on WhatsApp and collected at the shop or delivered locally, so returns by courier or shipping are not possible. If something is wrong with your item, please bring it to the shop.',
         'நாங்கள் ஆன்லைனில் விற்பதில்லை. ஆர்டர்கள் வாட்ஸ்அப்பில் உறுதி செய்யப்பட்டு கடையில் பெறப்படும் அல்லது உள்ளூரில் டெலிவரி செய்யப்படும். எனவே கூரியர் அல்லது ஷிப்பிங் மூலம் திருப்பி அனுப்ப இயலாது. பொருளில் குறை இருந்தால் கடைக்குக் கொண்டு வாருங்கள்.',
         [], '', ''),
        ('rpH', 'Repairs', 'ரிப்பேர்',
         'Spare parts used in repairs come with a store warranty. We explain the warranty terms when you take the service at the shop. The service warranty will not apply in these cases:',
         'ரிப்பேரில் பயன்படுத்தும் பாகங்களுக்கு கடை வாரண்டி உண்டு. கடையில் சர்வீஸ் பெறும்போது வாரண்டி விதிகளை விளக்குவோம். பின்வரும் நிலைகளில் சர்வீஸ் வாரண்டி பொருந்தாது:',
         [('Liquid damage', 'திரவ சேதம்'), ('Physical damage', 'உடல் சேதம் (உடைதல், விழுதல்)'), ('Repair done by a third party', 'வேறு நபர் அல்லது கடையில் செய்த ரிப்பேர்')],
         '', ''),
    ]
    body = ''
    for k, en, ta, pe, pt, lst, ne, nt in secs:
        li = f'<ul>{"".join(f"<li>{T(a, c)}</li>" for a, c in lst)}</ul>' if lst else ''
        note = f'<p>{T(ne, nt)}</p>' if ne else ''
        body += f'<h2 class="t" id="{k}">{T(en, ta)}</h2><p>{T(pe, pt)}</p>{li}{note}'
    b = pg('return-policy.html', 'Return and Warranty Policy | AXESS Perambalur',
           'AXESS Perambalur return and warranty policy: replacement of genuine faulty accessories, brand warranty on OEM accessories, no returns by shipping, and store warranty on repairs.',
           'Return policy page explaining replacements for genuine faults, OEM brand warranty, no returns by shipping, and repair warranty terms, with WhatsApp and call buttons. Dark copper design, English and Tamil.',
           '', jsonld_breadcrumb('return-policy.html', 'Return Policy'))
    b += phero('Return Policy', 'திருப்பி அளிக்கும் கொள்கை', 'Return and warranty policy', 'திருப்பி அளிக்கும் மற்றும் வாரண்டி கொள்கை',
               'We want you to be happy with every purchase. This is how replacements and warranty work at AXESS.',
               'ஒவ்வொரு வாங்குதலிலும் நீங்கள் மகிழ்ச்சியாக இருக்க வேண்டும் என்பதே எங்கள் விருப்பம். AXESS-இல் மாற்றீடு, வாரண்டி எப்படி செயல்படுகிறது என்பது இங்கே.')
    b += f'''<section class="sec"><div class="wrap prose seo">{body}
<div class="panel" style="margin-top:36px"><h3>{T('Questions about a purchase or repair?', 'வாங்கிய பொருள் அல்லது ரிப்பேர் பற்றி கேள்வியா?')}</h3><p>{T('Message or call us and we will help.', 'எங்களுக்கு செய்தி அனுப்புங்கள் அல்லது அழைக்கவும், உதவுவோம்.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, I have a question about a return or warranty. ')}" target="_blank" rel="noopener">{WAI}WhatsApp</a><a class="btn fill" href="tel:{TEL}">{CALLI}{PH}</a></div></div>
</div></section>
'''
    b += footer()
    write('return-policy.html', b)
