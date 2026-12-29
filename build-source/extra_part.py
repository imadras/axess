# ---------------------------------------------------------------- catalogue, offers, reviews, guides, Tamil pages
# exec'd from build.py after pages_part.py (shares its globals)
import qrcode

I80.update({
    'earbuds': '<circle cx="26" cy="22" r="9"/><circle class="r" cx="54" cy="22" r="9"/><path d="M26 31 C26 50 40 52 40 70 M54 31 C54 50 40 52 40 70"/>',
    'headset': '<path d="M18 46 V38 C18 18 62 18 62 38 V46"/><rect class="rf" x="12" y="44" width="12" height="20" rx="5"/><rect class="rf" x="56" y="44" width="12" height="20" rx="5"/>',
    'laptop': '<rect x="16" y="18" width="48" height="32" rx="3"/><path class="r" d="M8 58 H72 L66 50 H14 Z"/>',
    'mouse': '<rect x="26" y="10" width="28" height="52" rx="14"/><path class="r" d="M40 10 V30 M26 30 H54"/>',
    'watch': '<rect x="26" y="24" width="28" height="32" rx="8"/><path d="M32 24 L34 8 H46 L48 24 M32 56 L34 72 H46 L48 56"/><path class="r" d="M40 34 V40 L45 43"/>',
})
HI.update({
    'rvH': '<path d="M12 3 L14.6 9 L21 9.6 L16.2 13.9 L17.6 20.3 L12 17 L6.4 20.3 L7.8 13.9 L3 9.6 L9.4 9 Z"/>',
    'ofH': '<path d="M4 9 H20 V20 H4 Z M12 9 V20 M3 6 H21 V9 H3 Z"/><path d="M12 6 C10 2 6 3 7 6 M12 6 C14 2 18 3 17 6"/>',
    'cgH': '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    'gdsH': '<path d="M5 4 H15 L19 8 V20 H5 Z"/><path d="M9 12 H15 M9 16 H13"/>',
})

# ---------------------------------------------------------------- catalogue data (sample items)
CATS.clear()
CATS.update({
    'glass': ('Temp glass', 'டெம்பர்டு கிளாஸ்', 'Plain glass, lens protector', 'கிளாஸ், லென்ஸ் ப்ரொடெக்டர்', 'glass'),
    'cases': ('Cases', 'கேஸ்கள்', 'Clear, smoke, printed, skins', 'தெளிவான, ஸ்மோக், பிரிண்டட், ஸ்கின்', 'case'),
    'chargers': ('Chargers', 'சார்ஜர்கள்', 'Chargers and cables', 'சார்ஜர், கேபிள்', 'charger'),
    'earphones': ('Earphones', 'இயர்போன்கள்', 'Wired earphones', 'வயர்டு இயர்போன்', 'earbuds'),
    'wireless': ('Wireless headphones', 'வயர்லெஸ் ஹெட்போன்', 'Neckband, earbuds, over-ear', 'நெக்பேண்ட், இயர்பட்ஸ், ஓவர்-இயர்', 'headset'),
    'car': ('Car accessories', 'கார் ஆக்சசரீஸ்', 'Holders and chargers', 'ஹோல்டர், சார்ஜர்', 'car'),
    'laptop': ('Laptop, PC and Mac', 'லேப்டாப், PC, Mac', 'Hubs, mice, stands, sleeves', 'ஹப், மவுஸ், ஸ்டாண்ட், ஸ்லீவ்', 'laptop'),
    'watch': ('Watch straps', 'வாட்ச் ஸ்ட்ராப்', 'Silicone, metal, leather', 'சிலிக்கான், மெட்டல், லெதர்', 'watch'),
})
ITEMS[:] = [
    ('glass', 'glass', 'Plain tempered glass', 'சாதாரண டெம்பர்டு கிளாஸ்', 'Clear, brandless screen glass. Tell us your phone model.', 'தெளிவான, பிராண்ட் இல்லாத ஸ்கிரீன் கிளாஸ். உங்கள் போன் மாடலைச் சொல்லுங்கள்.'),
    ('glass', 'lens', 'Camera lens protector', 'கேமரா லென்ஸ் ப்ரொடெக்டர்', 'Protects the camera lens from scratches.', 'கேமரா லென்ஸை கீறல்களிலிருந்து காக்கும்.'),
    ('glass', 'glass', 'Glass and case combo', 'கிளாஸ் & கேஸ் காம்போ', 'Tempered glass with a case. 10% off on the combo.', 'டெம்பர்டு கிளாஸ் + கேஸ். காம்போவுக்கு 10% தள்ளுபடி.'),
    ('cases', 'case', 'Transparent case', 'டிரான்ஸ்பரன்ட் கேஸ்', 'Clear back case that shows your phone colour.', 'போனின் நிறத்தைக் காட்டும் தெளிவான பின் கேஸ்.'),
    ('cases', 'smoke', 'Smoke case', 'ஸ்மோக் கேஸ்', 'A darker, smoky clear case.', 'அடர் புகை நிறத்தில் தெளிவான கேஸ்.'),
    ('cases', 'carprint', 'Printed case, Car theme', 'பிரிண்டட் கேஸ், கார் தீம்', 'Printed case with a sports car design.', 'ஸ்போர்ட்ஸ் கார் டிசைனுடன் பிரிண்டட் கேஸ்.'),
    ('cases', 'skin', 'Printed mobile skin', 'பிரிண்டட் மொபைல் ஸ்கின்', 'Printed designs for the back of your phone. From ₹99.', 'போனின் பின்புறத்திற்கான டிசைன்கள். ₹99 முதல்.'),
    ('chargers', 'charger', '100W charger', '100W சார்ஜர்', 'Fast charging for phones and laptops.', 'போன் மற்றும் லேப்டாப்புக்கு வேகமான சார்ஜிங்.'),
    ('chargers', 'charger', 'Phone fast charger', 'போன் ஃபாஸ்ட் சார்ஜர்', 'A compact charger for everyday phone charging.', 'தினசரி போன் சார்ஜிங்குக்கான சிறிய சார்ஜர்.'),
    ('chargers', 'cable', 'Charging cable, C to C', 'சார்ஜிங் கேபிள், C to C', 'Type-C to Type-C charging cable.', 'Type-C to Type-C சார்ஜிங் கேபிள்.'),
    ('chargers', 'cable', 'Lightning cable', 'Lightning கேபிள்', 'For iPhones that use a Lightning port.', 'Lightning போர்ட் உள்ள iPhone-களுக்கு.'),
    ('earphones', 'earbuds', 'Wired earphones, Type-C', 'வயர்டு இயர்போன், Type-C', 'Earphones with a mic for Type-C phones.', 'Type-C போன்களுக்கான மைக் உள்ள இயர்போன்.'),
    ('earphones', 'earbuds', 'Wired earphones, 3.5 mm', 'வயர்டு இயர்போன், 3.5 mm', 'Earphones with a mic for phones with a 3.5 mm jack.', '3.5 mm ஜாக் உள்ள போன்களுக்கான மைக் உள்ள இயர்போன்.'),
    ('earphones', 'earbuds', 'OEM earphones', 'OEM இயர்போன்', 'Original earphones from your phone brand. Warranty as per brand terms.', 'உங்கள் போன் பிராண்டின் ஒரிஜினல் இயர்போன். பிராண்டின் விதிகளின்படி வாரண்டி.'),
    ('wireless', 'headset', 'Bluetooth neckband', 'புளூடூத் நெக்பேண்ட்', 'Wireless earphones that rest around your neck.', 'கழுத்தில் தங்கும் வயர்லெஸ் இயர்போன்.'),
    ('wireless', 'earbuds', 'True wireless earbuds', 'ட்ரூ வயர்லெஸ் இயர்பட்ஸ்', 'Compact earbuds with a charging case.', 'சார்ஜிங் கேஸுடன் சிறிய இயர்பட்ஸ்.'),
    ('wireless', 'headset', 'Over-ear wireless headphones', 'ஓவர்-இயர் வயர்லெஸ் ஹெட்போன்', 'Comfortable headphones for long listening.', 'நீண்ட நேரம் கேட்க வசதியான ஹெட்போன்.'),
    ('car', 'car', 'Car charger', 'கார் சார்ஜர்', 'Charge your phone on the road.', 'பயணத்தில் போனை சார்ஜ் செய்யுங்கள்.'),
    ('car', 'holder', 'Car mobile holder', 'கார் மொபைல் ஹோல்டர்', 'Holds your phone safely in the car.', 'காரில் போனை பாதுகாப்பாக பிடித்துக்கொள்ளும்.'),
    ('car', 'holder', 'Vent clip holder', 'வென்ட் கிளிப் ஹோல்டர்', 'Clips onto the AC vent.', 'AC வென்ட்டில் கிளிப் செய்யலாம்.'),
    ('laptop', 'laptop', 'USB-C hub', 'USB-C ஹப்', 'More ports for your laptop.', 'லேப்டாப்புக்கு கூடுதல் போர்ட்கள்.'),
    ('laptop', 'mouse', 'Wireless mouse', 'வயர்லெஸ் மவுஸ்', 'A simple wireless mouse for PC, Mac and laptops.', 'PC, Mac, லேப்டாப்புக்கான எளிய வயர்லெஸ் மவுஸ்.'),
    ('laptop', 'stand', 'Laptop stand', 'லேப்டாப் ஸ்டாண்ட்', 'Raises your laptop to a comfortable height.', 'லேப்டாப்பை வசதியான உயரத்தில் வைக்கும்.'),
    ('laptop', 'laptop', 'Laptop sleeve', 'லேப்டாப் ஸ்லீவ்', 'A soft sleeve to carry your laptop.', 'லேப்டாப்பை எடுத்துச் செல்ல மென்மையான ஸ்லீவ்.'),
    ('watch', 'watch', 'Silicone watch strap', 'சிலிக்கான் வாட்ச் ஸ்ட்ராப்', 'Soft, light strap for smart watches. Tell us your watch model.', 'ஸ்மார்ட் வாட்ச்சுக்கு மென்மையான ஸ்ட்ராப். உங்கள் வாட்ச் மாடலைச் சொல்லுங்கள்.'),
    ('watch', 'watch', 'Metal link strap', 'மெட்டல் லிங்க் ஸ்ட்ராப்', 'A metal strap for a dressier look.', 'நேர்த்தியான தோற்றத்துக்கு மெட்டல் ஸ்ட்ராப்.'),
    ('watch', 'watch', 'Leather strap', 'லெதர் ஸ்ட்ராப்', 'A leather strap for everyday wear.', 'தினசரி அணிய லெதர் ஸ்ட்ராப்.'),
]


def build_catalogue():
    chips = f'<button type="button" class="chip" data-c="all" aria-pressed="true">{T("All", "அனைத்தும்")}</button>' + ''.join(
        f'<button type="button" class="chip" data-c="{k}" aria-pressed="false">{T(v[0], v[1])}</button>' for k, v in CATS.items())
    cards = ''
    for c, ic, name, name_ta, d_en, d_ta in ITEMS:
        s = e((name + ' ' + CATS[c][0] + ' ' + d_en).lower())
        cards += (f'<article class="card" data-c="{c}" data-s="{s}"><div class="pic">{svg80(ic)}</div><div class="bd"><span class="cat">{T(CATS[c][0], CATS[c][1])}</span>'
                  f'<h3>{T(name, name_ta)}</h3><p>{T(d_en, d_ta)}</p>{btnwa("Hi AXESS, I need " + name + ". My phone model is: ", "Check price and stock", "விலை, ஸ்டாக் பார்க்க")}</div></article>')
    b = pg('catalogue.html', 'Accessories Catalogue: Glass, Cases, Chargers | AXESS Perambalur',
           'Browse mobile accessories at AXESS Perambalur: tempered glass, cases, chargers, earphones, wireless headphones, car accessories, laptop and Mac accessories and watch straps. Check price and stock on WhatsApp.',
           'Catalogue page with category filter chips, a search box and a grid of accessory cards. Each card has a WhatsApp button. Categories: temp glass, cases, chargers, earphones, wireless headphones, car accessories, laptop PC and Mac accessories, watch straps. Dark blue design, English and Tamil.',
           'catalogue.html', jsonld_breadcrumb('catalogue.html', 'Catalogue'))
    b += phero('Catalogue', 'கேட்டலாக்', 'Accessories catalogue', 'ஆக்சசரீஸ் கேட்டலாக்',
               'Temp glass, cases, chargers, earphones, headphones, car and laptop accessories and watch straps.',
               'டெம்பர்டு கிளாஸ், கேஸ், சார்ஜர், இயர்போன், ஹெட்போன், கார், லேப்டாப் ஆக்சசரீஸ், வாட்ச் ஸ்ட்ராப்.')
    b += f'''<section class="sec"><div class="wrap"><h2 class="t" id="cgH">{T('Choose a category', 'வகையைத் தேர்ந்தெடுங்கள்')}</h2>
<p class="lead">{T('Tap Check price and stock on any item. WhatsApp opens with the item already typed. Looking for your phone model? Use the model search.', 'எந்தப் பொருளிலும் "விலை, ஸ்டாக் பார்க்க" அழுத்துங்கள். பொருளின் பெயர் ஏற்கனவே வாட்ஸ்அப்பில் இருக்கும். உங்கள் போன் மாடல் தேட மாடல் தேடலைப் பயன்படுத்துங்கள்.')}</p>

<div class="tools"><input class="search" id="q" type="search" placeholder="Search items" data-en-ph="Search items" data-ta-ph="பொருளைத் தேடுங்கள்" aria-label="Search items"><div class="chips" id="chips" role="group" aria-label="Categories">{chips}</div></div>
<div class="grid" id="grid">{cards}</div>
<div class="empty" id="empty" hidden>{T('No item found. Ask us on WhatsApp, we may have it.', 'பொருள் கிடைக்கவில்லை. வாட்ஸ்அப்பில் கேளுங்கள், எங்களிடம் இருக்கலாம்.')}</div>
<div class="cta" style="margin-top:30px"><a class="btn fill" href="index.html">{T('Find by phone model', 'போன் மாடல் மூலம் தேட')}</a><a class="btn" href="guides.html">{T('Buying guides', 'வாங்கும் வழிகாட்டிகள்')}</a></div>
</div></section>
'''
    b += footer()
    write('catalogue.html', b)


# ---------------------------------------------------------------- offers
OFFERS = [
    ('10% discount on tempered glass and case combo', 'டெம்பர்டு கிளாஸ் & கேஸ் காம்போவுக்கு 10% தள்ளுபடி', 'cases.html', False, 'glass'),
    ('Mobile skins from ₹99', 'மொபைல் ஸ்கின்கள் ₹99 முதல்', 'catalogue.html#cases', False, 'skin'),
    ('Free accessories* for all phone purchases from XMOBILES', 'XMOBILES-இல் போன் வாங்கும் அனைவருக்கும் இலவச ஆக்சசரீஸ்*', 'https://www.xmobiles.in/', True, 'charger'),
    ('Special deal for content creator packs', 'கன்டென்ட் கிரியேட்டர் பேக்குகளுக்கு சிறப்பு சலுகை', 'creators.html', False, 'mic'),
]


def offer_bar():
    items = ''.join(f'<a href="{h}"{" target=_blank rel=noopener" if ext else ""}>{T(a, b)}</a>' for a, b, h, ext, _ in OFFERS)
    return f'<div class="offerbar" role="region" aria-label="Offers"><div class="wrap">{items}</div></div>\n'


def offers_strip():
    cards = ''.join(
        f'<a class="offer" href="{h}"{" target=_blank rel=noopener" if ext else ""}><span class="oi">{svg80(ic)}</span><b>{T(a, b)}</b><span class="go">{T("See offer", "ஆஃபரைப் பார்க்க")}</span></a>'
        for a, b, h, ext, ic in OFFERS[:3])
    return f'''<section class="sec offers" aria-labelledby="ofH"><div class="wrap"><h2 class="t" id="ofH">{T('Offers', 'ஆஃபர்கள்')}</h2>
<div class="offergrid">{cards}</div>
<p class="fine">{T('*Terms apply. Ask in store or on WhatsApp for details.', '*நிபந்தனைகள் பொருந்தும். விவரங்களுக்கு கடையில் அல்லது வாட்ஸ்அப்பில் கேளுங்கள்.')} <a href="https://www.xmobiles.in/" target="_blank" rel="noopener">{T('Visit XMOBILES: www.xmobiles.in', 'XMOBILES தளம்: www.xmobiles.in')}</a></p></div></section>
'''


# ---------------------------------------------------------------- Google reviews
REVIEWS = []      # add real reviews here: {'name': 'First name', 'stars': 5, 'text': 'Review text', 'when': 'a month ago'}
RATING = None     # for example {'score': '5.0', 'count': 21}


def qr_svg(data):
    q = qrcode.QRCode(border=2, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(data)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    path = ''.join(f'M{x} {y}h1v1h-1z' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg class="qr" viewBox="0 0 {n} {n}" shape-rendering="crispEdges" role="img" aria-label="QR code to open the AXESS Google Maps page and leave a review">'
            f'<rect width="{n}" height="{n}" fill="#fff"/><path d="{path}" fill="#101828"/></svg>')


def review_block():
    stars = '★★★★★'
    rt = ''
    if RATING:
        rt = f'<p class="score"><b>{RATING["score"]}</b> {T("out of 5 on Google Maps", "5-இல் Google Maps-இல்")} ({RATING["count"]} {T("reviews", "மதிப்புரைகள்")})</p>'
    cards = ''.join(
        f'<figure class="rv"><div class="st" aria-label="{r["stars"]} out of 5">{"★" * r["stars"]}</div><blockquote>{e(r["text"])}</blockquote>'
        f'<figcaption>{e(r["name"])} · Google{(" · " + e(r["when"])) if r.get("when") else ""}</figcaption></figure>' for r in REVIEWS)
    if cards:
        cards = f'<div class="rvgrid">{cards}</div>'
    return f'''<section class="sec reviews" aria-labelledby="rvH"><div class="wrap"><div class="rvbox">
<div><h2 class="t" id="rvH">{T('Share your experience', 'உங்கள் அனுபவத்தைப் பகிருங்கள்')}</h2>
<p class="stars" aria-hidden="true">{stars}</p>{rt}
<p class="lead">{T('Shopped or repaired with AXESS? Scan the QR code or open our Google page to read reviews and leave yours.', 'AXESS-இல் வாங்கினீர்களா அல்லது ரிப்பேர் செய்தீர்களா? QR ஸ்கேன் செய்யுங்கள் அல்லது எங்கள் Google பக்கத்தில் மதிப்புரைகளைப் படித்து உங்களுடையதை எழுதுங்கள்.')}</p>
<a class="btn fill" href="{MAPS}" target="_blank" rel="noopener">{T('Open our Google page', 'எங்கள் Google பக்கத்தைத் திறக்க')}</a></div>
<div class="qrwrap">{qr_svg(MAPS)}<span>{T('Scan to open', 'திறக்க ஸ்கேன் செய்யுங்கள்')}</span></div></div>{cards}</div></section>
'''


# ---------------------------------------------------------------- buying guides
GUIDES = [
    {
        'slug': 'guide-tempered-glass.html', 'short': ('Tempered glass guide', 'டெம்பர்டு கிளாஸ் வழிகாட்டி'),
        'title': 'How to Choose a Tempered Glass for Your Phone | AXESS Perambalur',
        'desc': 'A simple guide to choosing tempered glass for your phone: match the exact model, camera protectors, curved screens, cases and what to do if bubbles appear.',
        'h1': ('How to choose a tempered glass for your phone', 'உங்கள் போனுக்கு டெம்பர்டு கிளாஸை எப்படி தேர்ந்தெடுப்பது'),
        'intro': ('A good screen guard can save you from an expensive display repair. Here is what to check before you buy.', 'நல்ல ஸ்கிரீன் கார்டு விலை உயர்ந்த டிஸ்ப்ளே ரிப்பேரைத் தவிர்க்கும். வாங்கும் முன் இவற்றைப் பாருங்கள்.'),
        'tips': [
            ('Match your exact model', 'உங்கள் சரியான மாடலைப் பொருத்துங்கள்', 'Sizes differ, even between phones of the same brand. A glass for a similar model may not fit. Pick your brand and model on our home page.', 'ஒரே பிராண்ட் போன்களுக்கிடையிலும் அளவுகள் மாறும். ஒத்த மாடலுக்கான கிளாஸ் பொருந்தாமல் போகலாம். எங்கள் முகப்புப் பக்கத்தில் பிராண்ட், மாடலைத் தேர்ந்தெடுங்கள்.'),
            ('Check the screen edges', 'திரை ஓரங்களைப் பாருங்கள்', 'On phones with curved screens, flat glass may leave the edges uncovered. Ask us which glass suits your model.', 'வளைந்த திரை உள்ள போன்களில் தட்டையான கிளாஸ் ஓரங்களை மூடாமல் போகலாம். உங்கள் மாடலுக்கு எந்த கிளாஸ் சரி என்று கேளுங்கள்.'),
            ('Add a camera protector', 'கேமரா ப்ரொடெக்டர் சேர்க்கவும்', 'A lens protector keeps the camera glass free from scratches. Fit it on a clean surface so dust does not get trapped.', 'லென்ஸ் ப்ரொடெக்டர் கேமரா கண்ணாடியை கீறல்களிலிருந்து காக்கும். தூசி சிக்காமல் இருக்க சுத்தமான இடத்தில் ஒட்டுங்கள்.'),
            ('Pick a case that suits the glass', 'கிளாஸுக்குப் பொருந்தும் கேஸை தேர்ந்தெடுங்கள்', 'A case that presses on the screen edges can lift the glass. Choose a case with a small raised lip.', 'திரை ஓரங்களை அழுத்தும் கேஸ் கிளாஸை தூக்கிவிடலாம். சிறிய உயர்ந்த விளிம்பு உள்ள கேஸைத் தேர்ந்தெடுங்கள்.'),
            ('Know what to do about bubbles', 'குமிழிகள் வந்தால் என்ன செய்வது', 'If air bubbles stay after a few days, bring the phone and the glass to the shop. Under our return policy we replace genuine cases within about a week.', 'சில நாட்களுக்குப் பிறகும் காற்றுக் குமிழிகள் இருந்தால் போனையும் கிளாஸையும் கடைக்குக் கொண்டு வாருங்கள். எங்கள் கொள்கைப்படி உண்மையான குறைபாடுகளை சுமார் ஒரு வாரத்துக்குள் மாற்றுவோம்.'),
        ],
        'faq': [('Does tempered glass stop all damage?', 'டெம்பர்டு கிளாஸ் எல்லா சேதத்தையும் தடுக்குமா?', 'It takes the knocks and scratches that would hit the screen, but it cannot protect against every fall. Use a case as well.', 'திரையைத் தாக்கும் அடி, கீறல்களை அது ஏற்றுக்கொள்ளும், ஆனால் எல்லா விழுதலையும் தடுக்காது. கேஸும் பயன்படுத்துங்கள்.'),
                ('How do I find glass for my phone?', 'என் போனுக்கான கிளாஸை எப்படி கண்டுபிடிப்பது?', 'Pick your brand and model on our home page and tap Check price and stock. We confirm the fit on WhatsApp.', 'எங்கள் முகப்புப் பக்கத்தில் பிராண்ட், மாடலைத் தேர்ந்தெடுத்து "விலை, ஸ்டாக் பார்க்க" அழுத்துங்கள். பொருத்தத்தை வாட்ஸ்அப்பில் உறுதி செய்வோம்.')],
        'related': ['tempered-glass-perambalur.html', 'guide-phone-case.html', 'catalogue.html#glass'],
    },
    {
        'slug': 'guide-phone-charger.html', 'short': ('Charger and cable guide', 'சார்ஜர், கேபிள் வழிகாட்டி'),
        'title': 'How to Choose a Phone Charger and Cable | AXESS Perambalur',
        'desc': 'A simple guide to phone chargers and cables: watts, USB-C and Lightning ports, C to C cables, 100W chargers for laptops, and OEM versus other makers.',
        'h1': ('How to choose a phone charger and cable', 'போன் சார்ஜர், கேபிளை எப்படி தேர்ந்தெடுப்பது'),
        'intro': ('The right charger and cable keep your phone charging fast and safely. These five checks help you choose.', 'சரியான சார்ஜர், கேபிள் உங்கள் போனை வேகமாகவும் பாதுகாப்பாகவும் சார்ஜ் செய்யும். தேர்ந்தெடுக்க இந்த ஐந்தைப் பாருங்கள்.'),
        'tips': [
            ('Know what your phone supports', 'உங்கள் போன் எதை ஆதரிக்கும் என்று பாருங்கள்', 'A good charger gives the phone only what it asks for. A phone charges at the speed it supports, even from a stronger charger.', 'நல்ல சார்ஜர் போன் கேட்பதை மட்டுமே கொடுக்கும். வலுவான சார்ஜரில் இணைத்தாலும் போன் தான் ஆதரிக்கும் வேகத்தில் சார்ஜ் ஆகும்.'),
            ('Match the port', 'போர்ட்டைப் பொருத்துங்கள்', 'Most new phones use USB-C. iPhone 14 and older use Lightning, and iPhone 15 and newer use USB-C. Choose your model on our home page to see its port.', 'பெரும்பாலான புதிய போன்கள் USB-C பயன்படுத்தும். iPhone 14 மற்றும் பழையவை Lightning, iPhone 15 மற்றும் புதியவை USB-C. உங்கள் போனின் போர்ட்டைப் பார்க்க முகப்புப் பக்கத்தில் மாடலைத் தேர்ந்தெடுங்கள்.'),
            ('Do not ignore the cable', 'கேபிளை புறக்கணிக்காதீர்கள்', 'A worn or very thin cable slows charging and wears out sooner. For a USB-C charger you generally need a C to C cable for fast charging.', 'தேய்ந்த அல்லது மிகவும் மெல்லிய கேபிள் சார்ஜிங்கை மெதுவாக்கும், சீக்கிரம் பழுதாகும். USB-C சார்ஜரில் வேகமாக சார்ஜ் செய்ய பொதுவாக C to C கேபிள் வேண்டும்.'),
            ('Use a 100W charger for laptops', 'லேப்டாப்புக்கு 100W சார்ஜர்', 'A 100W USB-C charger can charge phones, tablets and many laptops. Check your laptop wattage before you buy.', '100W USB-C சார்ஜர் போன், டேப்லெட், பல லேப்டாப்புகளை சார்ஜ் செய்யும். வாங்கும் முன் உங்கள் லேப்டாப்பின் வாட்டேஜைப் பாருங்கள்.'),
            ('OEM or another maker', 'OEM அல்லது வேறு தயாரிப்பாளர்', 'OEM chargers come from your phone brand, with a tax invoice. Warranty is as per brand terms, often 6 to 12 months. Other makers cost less.', 'OEM சார்ஜர்கள் உங்கள் போன் பிராண்டிடமிருந்து வரும், வரி விலைப்பட்டியலுடன். வாரண்டி பிராண்டின் விதிகளின்படி, பெரும்பாலும் 6 முதல் 12 மாதங்கள். பிற தயாரிப்பாளர்களின் சார்ஜர்கள் விலை குறைவு.'),
        ],
        'faq': [('Can a higher-watt charger harm my phone?', 'அதிக வாட் சார்ஜர் என் போனுக்கு தீங்கு செய்யுமா?', 'A good quality charger gives the phone only the power it asks for. Use a trusted charger and cable.', 'தரமான சார்ஜர் போன் கேட்கும் மின்சாரத்தை மட்டுமே கொடுக்கும். நம்பகமான சார்ஜர், கேபிளைப் பயன்படுத்துங்கள்.'),
                ('What if my charger or cable stops working?', 'சார்ஜர் அல்லது கேபிள் வேலை செய்யாமல் போனால்?', 'If it stops working within a few days, bring it to the shop. We replace genuine cases. OEM items have warranty as per brand terms.', 'சில நாட்களுக்குள் வேலை செய்யாவிட்டால் கடைக்குக் கொண்டு வாருங்கள். உண்மையான குறைபாடுகளை மாற்றுவோம். OEM பொருட்களுக்கு பிராண்டின் விதிகளின்படி வாரண்டி உண்டு.')],
        'related': ['chargers-cables-perambalur.html', 'oem-accessories.html', 'catalogue.html#chargers'],
    },
    {
        'slug': 'guide-phone-case.html', 'short': ('Phone case guide', 'போன் கேஸ் வழிகாட்டி'),
        'title': 'How to Choose a Phone Case | Transparent, Smoke or Printed | AXESS Perambalur',
        'desc': 'A simple guide to choosing a phone case: transparent, smoke and printed cases, camera and edge protection, wireless charging and fit.',
        'h1': ('How to choose a phone case', 'போன் கேஸை எப்படி தேர்ந்தெடுப்பது'),
        'intro': ('A case protects your phone and changes how it looks. Here is how to choose the one that suits you.', 'கேஸ் போனைக் காக்கும், தோற்றத்தையும் மாற்றும். உங்களுக்குப் பொருந்துவதைத் தேர்ந்தெடுக்க இங்கே வழி.'),
        'tips': [
            ('Transparent shows your phone', 'டிரான்ஸ்பரன்ட் கேஸ் போனைக் காட்டும்', 'A clear case keeps the phone colour visible. Clear cases can turn slightly yellow over time.', 'தெளிவான கேஸ் போனின் நிறத்தைக் காட்டும். காலப்போக்கில் தெளிவான கேஸ்கள் லேசாக மஞ்சளாகலாம்.'),
            ('Smoke for a darker look', 'அடர் தோற்றத்துக்கு ஸ்மோக்', 'A smoke case gives a darker, premium look and hides small marks better than a fully clear case.', 'ஸ்மோக் கேஸ் அடர், பிரீமியம் தோற்றம் தரும், முழுவதும் தெளிவான கேஸை விட சிறு அடையாளங்களை நன்றாக மறைக்கும்.'),
            ('Printed for your style', 'உங்கள் ஸ்டைலுக்கு பிரிண்டட்', 'Printed cases, such as our car theme, add a design. Check that the print finish feels good in your hand.', 'எங்கள் கார் தீம் போன்ற பிரிண்டட் கேஸ்கள் டிசைன் சேர்க்கும். பிரிண்ட் கையில் நன்றாக இருக்கிறதா என்று பாருங்கள்.'),
            ('Look for a raised edge', 'உயர்ந்த விளிம்பைப் பாருங்கள்', 'A small raised lip around the camera and screen helps when the phone is placed face down.', 'கேமரா, திரையைச் சுற்றி சிறிய உயர்ந்த விளிம்பு போனை குப்புற வைக்கும்போது உதவும்.'),
            ('Check wireless charging', 'வயர்லெஸ் சார்ஜிங்கைப் பாருங்கள்', 'Thin cases usually work with wireless charging. Thick or metal-plated cases may block it.', 'மெல்லிய கேஸ்கள் பொதுவாக வயர்லெஸ் சார்ஜிங்குடன் வேலை செய்யும். தடிமனான அல்லது உலோக பூச்சு கேஸ்கள் தடுக்கலாம்.'),
        ],
        'faq': [('What if the case does not fit properly?', 'கேஸ் சரியாக பொருந்தாவிட்டால்?', 'Bring it to the shop. Case fitting issues are one of the genuine cases where we replace the item.', 'கடைக்குக் கொண்டு வாருங்கள். கேஸ் பொருத்த பிரச்சினை நாங்கள் மாற்றித் தரும் உண்மையான குறைபாடுகளில் ஒன்று.'),
                ('Do you have cases for my model?', 'என் மாடலுக்கு கேஸ் உள்ளதா?', 'Pick your brand and model on our home page and check stock on WhatsApp.', 'எங்கள் முகப்புப் பக்கத்தில் பிராண்ட், மாடலைத் தேர்ந்தெடுத்து வாட்ஸ்அப்பில் ஸ்டாக் பாருங்கள்.')],
        'related': ['phone-cases-perambalur.html', 'cases.html', 'guide-tempered-glass.html'],
    },
    {
        'slug': 'guide-earphones-headphones.html', 'short': ('Earphones and headphones guide', 'இயர்போன், ஹெட்போன் வழிகாட்டி'),
        'title': 'Earphones or Wireless Headphones? How to Choose | AXESS Perambalur',
        'desc': 'A simple guide to choosing between wired earphones, neckbands, true wireless earbuds and over-ear wireless headphones.',
        'h1': ('Earphones or wireless headphones: how to choose', 'இயர்போன் அல்லது வயர்லெஸ் ஹெட்போன்: எப்படி தேர்ந்தெடுப்பது'),
        'intro': ('There are four common kinds. Here is what each one is good for.', 'நான்கு பொதுவான வகைகள் உள்ளன. ஒவ்வொன்றும் எதற்கு நல்லது என்று இங்கே.'),
        'tips': [
            ('Wired earphones', 'வயர்டு இயர்போன்', 'No battery to charge. Check your phone port first: 3.5 mm, USB-C or Lightning. Many new phones have no 3.5 mm jack.', 'சார்ஜ் செய்ய பேட்டரி இல்லை. முதலில் உங்கள் போன் போர்ட்டைப் பாருங்கள்: 3.5 mm, USB-C அல்லது Lightning. பல புதிய போன்களில் 3.5 mm ஜாக் இல்லை.'),
            ('Bluetooth neckband', 'புளூடூத் நெக்பேண்ட்', 'Rests around your neck and usually lasts longer between charges. Good for daily travel and workouts.', 'கழுத்தில் தங்கும், பொதுவாக சார்ஜுக்கு இடையே அதிக நேரம் நீடிக்கும். தினசரி பயணம், உடற்பயிற்சிக்கு நல்லது.'),
            ('True wireless earbuds', 'ட்ரூ வயர்லெஸ் இயர்பட்ஸ்', 'Small and cable-free, with a charging case. Each earbud has a smaller battery, so you recharge in the case.', 'சிறியவை, கேபிள் இல்லாதவை, சார்ஜிங் கேஸுடன். ஒவ்வொரு இயர்பட்டிலும் சிறிய பேட்டரி, எனவே கேஸில் மீண்டும் சார்ஜ் செய்வீர்கள்.'),
            ('Over-ear wireless headphones', 'ஓவர்-இயர் வயர்லெஸ் ஹெட்போன்', 'Large and comfortable for long listening, with bigger batteries. Less pocket-friendly.', 'நீண்ட நேரம் கேட்க பெரியவை, வசதியானவை, பெரிய பேட்டரியுடன். பாக்கெட்டில் வைக்க சிரமம்.'),
            ('Check fit, battery and mic', 'பொருத்தம், பேட்டரி, மைக்கைப் பாருங்கள்', 'Choose a comfortable fit, enough battery for your day and a clear mic for calls. Come to the shop to try.', 'வசதியான பொருத்தம், நாளுக்கு போதுமான பேட்டரி, அழைப்புகளுக்கு தெளிவான மைக்கைத் தேர்ந்தெடுங்கள். கடைக்கு வந்து முயற்சித்துப் பாருங்கள்.'),
        ],
        'faq': [('Which is best for calls?', 'அழைப்புகளுக்கு எது சிறந்தது?', 'Look for a clear mic. Neckbands and over-ear headphones often suit long calls. Ask us to show a few.', 'தெளிவான மைக்கைத் தேடுங்கள். நெக்பேண்டுகள், ஓவர்-இயர் ஹெட்போன்கள் நீண்ட அழைப்புகளுக்கு பொருந்தும். சிலவற்றைக் காட்டச் சொல்லுங்கள்.'),
                ('Do you have OEM earphones?', 'OEM இயர்போன் உள்ளதா?', 'Yes, ask for your phone brand on the OEM accessories page. They come with a tax invoice, and warranty as per brand terms.', 'ஆம், OEM ஆக்சசரீஸ் பக்கத்தில் உங்கள் போன் பிராண்டைக் கேளுங்கள். வரி விலைப்பட்டியலுடன் வரும்; வாரண்டி பிராண்டின் விதிகளின்படி.')],
        'related': ['oem-accessories.html', 'catalogue.html#earphones', 'catalogue.html#wireless'],
    },
    {
        'slug': 'guide-car-accessories.html', 'short': ('Car accessories guide', 'கார் ஆக்சசரீஸ் வழிகாட்டி'),
        'title': 'How to Choose a Car Mobile Holder and Car Charger | AXESS Perambalur',
        'desc': 'A simple guide to car mobile holders and car chargers: vent, dashboard and windshield mounts, grip, safe placement and charging.',
        'h1': ('How to choose a car mobile holder and charger', 'கார் மொபைல் ஹோல்டர், சார்ஜரை எப்படி தேர்ந்தெடுப்பது'),
        'intro': ('A good holder and charger make navigation and calls easier on the road.', 'நல்ல ஹோல்டர், சார்ஜர் பயணத்தில் வழிகாட்டுதல், அழைப்புகளை எளிதாக்கும்.'),
        'tips': [
            ('Pick the mount type', 'மவுண்ட் வகையைத் தேர்ந்தெடுங்கள்', 'Vent clip holders fit on the AC vent. Suction holders stick to the dashboard or windshield. Choose by your car dashboard.', 'வென்ட் கிளிப் ஹோல்டர்கள் AC வென்ட்டில் பொருந்தும். சக்ஷன் ஹோல்டர்கள் டேஷ்போர்டு அல்லது கண்ணாடியில் ஒட்டும். உங்கள் காரின் டேஷ்போர்டுக்கு ஏற்ப தேர்ந்தெடுங்கள்.'),
            ('Check the grip', 'பிடியைப் பாருங்கள்', 'The holder should open wide enough for your phone with its case on, and hold it firmly over bumps.', 'கேஸுடன் உங்கள் போன் பொருந்தும் அளவுக்கு ஹோல்டர் விரிய வேண்டும், குழிகளிலும் உறுதியாக பிடிக்க வேண்டும்.'),
            ('Place it safely', 'பாதுகாப்பாக வையுங்கள்', 'Keep the phone out of your line of sight and away from airbags. Set your route before you drive and follow the local rules on phone use while driving.', 'போனை பார்வையை மறைக்காத இடத்தில், ஏர்பேக்குகளிலிருந்து தள்ளி வையுங்கள். ஓட்டும் முன் வழியை அமைத்துக்கொள்ளுங்கள், ஓட்டும்போது போன் பயன்பாடு குறித்த விதிகளைப் பின்பற்றுங்கள்.'),
            ('Choose a car charger with enough watts', 'போதுமான வாட் உள்ள கார் சார்ஜர்', 'A USB-C car charger with a higher rating charges faster. Two ports let a passenger charge too.', 'அதிக ரேட்டிங் உள்ள USB-C கார் சார்ஜர் வேகமாக சார்ஜ் செய்யும். இரண்டு போர்ட்கள் இருந்தால் பயணியும் சார்ஜ் செய்யலாம்.'),
            ('Keep the cable short', 'கேபிளை குட்டையாக வையுங்கள்', 'A short cable keeps the dashboard tidy and away from the gear lever.', 'குட்டை கேபிள் டேஷ்போர்டை சுத்தமாக வைக்கும், கியர் லீவரிலிருந்து தள்ளி இருக்கும்.'),
        ],
        'faq': [('Will a holder damage my dashboard?', 'ஹோல்டர் என் டேஷ்போர்டை பாதிக்குமா?', 'Vent clip holders do not use adhesive. Suction holders can leave a mark on some surfaces, so ask us which suits your car.', 'வென்ட் கிளிப் ஹோல்டர்கள் ஒட்டும் பொருள் பயன்படுத்தாது. சக்ஷன் ஹோல்டர்கள் சில பரப்புகளில் அடையாளம் விடலாம், எனவே உங்கள் காருக்கு எது சரி என்று கேளுங்கள்.'),
                ('Do you deliver car accessories?', 'கார் ஆக்சசரீஸ் டெலிவரி உண்டா?', 'We offer local delivery in Perambalur. Message us on WhatsApp.', 'பெரம்பலூரில் உள்ளூர் டெலிவரி உண்டு. வாட்ஸ்அப்பில் செய்தி அனுப்புங்கள்.')],
        'related': ['catalogue.html#car', 'guide-phone-charger.html', 'chargers-cables-perambalur.html'],
    },
]
PAGES += ['catalogue.html', 'guides.html'] + [g['slug'] for g in GUIDES]
MORE_ROWS += [('catalogue.html', 'Catalogue', 'கேட்டலாக்', 'Browse all accessories by category', 'வகை வாரியாக அனைத்து ஆக்சசரீஸ்'),
              ('guides.html', 'Buying guides', 'வாங்கும் வழிகாட்டிகள்', 'How to choose glass, chargers, cases, audio and car gear', 'கிளாஸ், சார்ஜர், கேஸ், ஆடியோ, கார் ஆக்சசரீஸ் தேர்வு')] + \
             [(g['slug'], g['short'][0], g['short'][1], g['h1'][0], g['h1'][1]) for g in GUIDES]
CORE_LINKS.insert(1, ('catalogue.html', 'Catalogue', 'கேட்டலாக்'))
CORE_LINKS.append(('guides.html', 'Buying guides', 'வாங்கும் வழிகாட்டிகள்'))


def guide_link_label(r):
    base = r.split('#')[0]
    for g in GUIDES:
        if g['slug'] == r:
            return g['short']
    for s in SEO:
        if s['slug'] == r:
            return s['link']
    for h, en, ta in CORE_LINKS:
        if h == r:
            return (en, ta)
    m = {'catalogue.html#glass': ('Temp glass', 'டெம்பர்டு கிளாஸ்'), 'catalogue.html#chargers': ('Chargers', 'சார்ஜர்கள்'), 'catalogue.html#earphones': ('Earphones', 'இயர்போன்கள்'),
         'catalogue.html#wireless': ('Wireless headphones', 'வயர்லெஸ் ஹெட்போன்'), 'catalogue.html#car': ('Car accessories', 'கார் ஆக்சசரீஸ்')}
    return m.get(r, (base, base))


def build_guides():
    cards = ''.join(f'<a class="gcard" href="{g["slug"]}"><b>{T(*g["short"])}</b><span>{T(*g["intro"])}</span></a>' for g in GUIDES)
    b = pg('guides.html', 'Buying Guides: Glass, Chargers, Cases | AXESS Perambalur',
           'Simple buying guides from AXESS Perambalur: how to choose tempered glass, chargers and cables, phone cases, earphones and headphones, and car mobile holders.',
           'Hub page listing five buying guides for mobile accessories, each as a card with a short summary. Dark blue design, English and Tamil.',
           'guides.html', jsonld_breadcrumb('guides.html', 'Buying guides'))
    b += phero('Buying guides', 'வாங்கும் வழிகாட்டிகள்', 'Accessory buying guides', 'ஆக்சசரீஸ் வாங்கும் வழிகாட்டிகள்',
               'Short, simple guides to help you choose the right accessory.', 'சரியான ஆக்சசரீஸைத் தேர்ந்தெடுக்க உதவும் சுருக்கமான, எளிய வழிகாட்டிகள்.')
    b += f'<section class="sec"><div class="wrap"><h2 class="t" id="gdsH">{T("Pick a guide", "வழிகாட்டியைத் தேர்ந்தெடுங்கள்")}</h2><div class="gcards">{cards}</div></div></section>\n'
    b += footer()
    write('guides.html', b)
    for g in GUIDES:
        tips = ''.join(f'<li><h3>{T(a, c)}</h3><p>{T(d, f)}</p></li>' for a, c, d, f in g['tips'])
        faq = ''.join(f'<details><summary>{T(q, qt)}</summary><p>{T(a, at)}</p></details>' for q, qt, a, at in g['faq'])
        rel = ''.join(f'<a class="btn sm" href="{r}">{T(*guide_link_label(r))}</a>' for r in g['related'])
        pb = pg(g['slug'], g['title'], g['desc'],
                'Buying guide page for mobile accessories with a short introduction, five numbered tips, questions and answers, and links to related pages. Dark blue design, English and Tamil.',
                'guides.html', jsonld_breadcrumb(g['slug'], g['short'][0], g['faq']))
        pb += phero('Buying guides', 'வாங்கும் வழிகாட்டிகள்', g['h1'][0], g['h1'][1], g['intro'][0], g['intro'][1])
        pb += f'''<section class="sec"><div class="wrap prose seo"><ol class="tips">{tips}</ol>
<h2 class="t" id="fqH" style="margin-top:44px">{T('Common questions', 'அடிக்கடி கேட்கப்படும் கேள்விகள்')}</h2><div class="faq"><div class="list">{faq}</div></div>
<div class="panel" style="margin-top:36px"><h3>{T('Need help choosing?', 'தேர்ந்தெடுக்க உதவி வேண்டுமா?')}</h3><p>{T('Send your phone model on WhatsApp and we suggest what fits.', 'உங்கள் போன் மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள், பொருந்துவதைப் பரிந்துரைப்போம்.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, I need help choosing. My phone model is: ')}" target="_blank" rel="noopener">{WAI}WhatsApp</a><a class="btn" href="index.html">{T('Find by phone model', 'போன் மாடல் மூலம் தேட')}</a></div></div>
<h2 class="t" id="mrH" style="margin-top:36px;font-size:24px">{T('Related', 'தொடர்புடையவை')}</h2><div class="cta">{rel}<a class="btn sm" href="guides.html">{T('All guides', 'அனைத்து வழிகாட்டிகள்')}</a></div>
</div></section>
'''
        pb += footer()
        write(g['slug'], pb)


# ---------------------------------------------------------------- language pages (/ta/) and hreflang
def _unesc(s):
    return html.unescape(s)


# Tamil page titles for pages whose heading is the same in both languages
TA_TITLE = {'zenx.html': 'ZenX | எங்கள் சொந்த ஆக்சசரீஸ் | AXESS பெரம்பலூர்'}


def _lastmods(paths):
    """Date each page last changed, for sitemap.xml. Kept in build-source/lastmod.json (path: [hash, date])."""
    import datetime
    store = os.path.join(OUT, 'build-source', 'lastmod.json')
    try:
        old = json.load(open(store, encoding='utf-8'))
    except Exception:
        old = {}
    today = datetime.date.today().isoformat()
    new = {}
    for p in paths:
        fp = os.path.join(OUT, p)
        if not os.path.exists(fp):
            continue
        body = re.sub(r'\?v=[0-9a-f]{8}', '', open(fp, encoding='utf-8').read())
        h = hashlib.sha1(body.encode('utf-8')).hexdigest()[:16]
        new[p] = [h, old[p][1] if p in old and old[p][0] == h else today]
    os.makedirs(os.path.dirname(store), exist_ok=True)
    json.dump(new, open(store, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    return {p: v[1] for p, v in new.items()}


def _tamil_version(src, path):
    s = src
    # visible text
    s = re.sub(r'(<(\w+)\b[^>]*\bdata-ta="([^"]*)"[^>]*>)(.*?)(</\2>)', lambda m: m.group(1) + m.group(3) + m.group(5), s, flags=re.S)

    def ph(m):
        tag = m.group(0)
        mm = re.search(r'data-ta-ph="([^"]*)"', tag)
        return re.sub(r'placeholder="[^"]*"', 'placeholder="' + mm.group(1) + '"', tag) if mm else tag
    s = re.sub(r'<(?:input|textarea)\b[^>]*data-ta-ph="[^"]*"[^>]*>', ph, s)

    def ar(m):
        tag = m.group(0)
        mm = re.search(r'data-ta-aria="([^"]*)"', tag)
        return re.sub(r'aria-label="[^"]*"', 'aria-label="' + mm.group(1) + '"', tag) if mm else tag
    s = re.sub(r'<\w+\b[^>]*data-ta-aria="[^"]*"[^>]*>', ar, s)
    # title and description from the first Tamil heading and lead paragraph
    h1m = re.search(r'<h1[^>]*>(.*?)</h1>', s, flags=re.S)
    h1 = None
    if h1m:
        parts = re.findall(r'data-ta="([^"]*)"', h1m.group(0))
        if parts:
            class _H: pass
            h1 = _H(); h1.group = lambda n, _p=''.join(parts).strip(): _p
    lead = re.search(r'</h1>\s*<p[^>]*>\s*<span[^>]*data-ta="([^"]*)"', s)
    if h1:
        title = h1.group(1).rstrip('.') + ' | AXESS பெரம்பலூர்'
        s = re.sub(r'<title>.*?</title>', '<title>' + title + '</title>', s, count=1, flags=re.S)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*"', r'\g<1>' + title + '"', s)
    if path in TA_TITLE:
        title = TA_TITLE[path]
        s = re.sub(r'<title>.*?</title>', '<title>' + title + '</title>', s, count=1, flags=re.S)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*"', r'\g<1>' + title + '"', s)
    if lead:
        d = lead.group(1)
        s = re.sub(r'(<meta name="description" content=")[^"]*"', r'\g<1>' + d + '"', s)
        s = re.sub(r'(<meta property="og:description" content=")[^"]*"', r'\g<1>' + d + '"', s)
    s = s.replace('<html lang="en"', '<html lang="ta" data-base="../"', 1)
    s = s.replace('content="en_IN"', 'content="ta_IN"')
    url_en = SITE + ('' if path == 'index.html' else path)
    url_ta = SITE + 'ta/' + path
    s = s.replace(f'<link rel="canonical" href="{url_en}">', f'<link rel="canonical" href="{url_ta}">')
    s = s.replace(f'<meta property="og:url" content="{url_en}">', f'<meta property="og:url" content="{url_ta}">')
    # asset paths now live one folder up
    ext = r'(?:css|js|png|jpg|jpeg|webp|svg|ico|xml|webmanifest|txt)'
    s = re.sub(r'((?:href|src)=")(?!https?:|/|#|mailto:|tel:|\.\./)([^"#?]*\.' + ext + r')((?:\?[^"#]*)?")', r'\g<1>../\2\3', s)
    # Tamil FAQ markup for search
    qa = re.findall(r'<details><summary><span[^>]*>(.*?)</span></summary><p><span[^>]*>(.*?)</span></p></details>', s, flags=re.S)
    if qa:
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "ta",
               "mainEntity": [{"@type": "Question", "name": _unesc(q), "acceptedAnswer": {"@type": "Answer", "text": _unesc(a)}} for q, a in qa]}
        block = '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>'
        s, n = re.subn(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>', lambda m: block, s, count=1, flags=re.S)
    s = s.replace('"item": "' + SITE + '"', '"item": "' + SITE + 'ta/index.html"')
    s = re.sub(r'"item": "' + re.escape(SITE) + r'([a-z0-9-]+\.html)"', r'"item": "' + SITE + r'ta/\1"', s)
    return s


def finalize_languages():
    ta_dir = os.path.join(OUT, 'ta')
    os.makedirs(ta_dir, exist_ok=True)
    for path in PAGES:
        fp = os.path.join(OUT, path)
        if not os.path.exists(fp):
            continue
        s = open(fp, encoding='utf-8').read()
        url_en = SITE + ('' if path == 'index.html' else path)
        url_ta = SITE + 'ta/' + path
        alt = (f'<link rel="alternate" hreflang="en" href="{url_en}">\n<link rel="alternate" hreflang="ta" href="{url_ta}">\n'
               f'<link rel="alternate" hreflang="x-default" href="{url_en}">\n')
        def toggle(en_href, ta_href, cur):
            cen = ' aria-current="true"' if cur == 'en' else ''
            cta = ' aria-current="true"' if cur == 'ta' else ''
            return ('<div class="lang" role="group" aria-label="Language">'
                    f'<a href="{en_href}" hreflang="en" lang="en"{cen}>EN</a>'
                    f'<a href="{ta_href}" hreflang="ta" lang="ta"{cta}>தமிழ்</a></div>')
        pat = r'<div class="lang" role="group" aria-label="Language">.*?</div>'
        en = re.sub(pat, lambda m: toggle(path, 'ta/' + path, 'en'), s, count=1, flags=re.S)
        en = en.replace('</head>', alt + '</head>', 1)
        open(fp, 'w', encoding='utf-8').write(en)
        ta = _tamil_version(s, path)
        ta = re.sub(pat, lambda m: toggle('../' + path, path, 'ta'), ta, count=1, flags=re.S)
        ta = ta.replace('</head>', alt + '</head>', 1)
        open(os.path.join(ta_dir, path), 'w', encoding='utf-8').write(ta)
    urls = ''
    lm = _lastmods([x for p in PAGES for x in (p, 'ta/' + p)])
    for p in PAGES:
        u = SITE + ('' if p == 'index.html' else p)
        t = SITE + 'ta/' + p
        for loc, f in ((u, p), (t, 'ta/' + p)):
            urls += (f'<url><loc>{loc}</loc><lastmod>{lm.get(f, "")}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{u}"/><xhtml:link rel="alternate" hreflang="ta" href="{t}"/></url>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + '</urlset>\n')


def map_embed():
    return f'''<section class="sec mapsec" aria-labelledby="mpH"><div class="wrap"><h2 class="t" id="mpH">{T('Find us on the map', 'வரைபடத்தில் எங்களைக் கண்டறியுங்கள்')}</h2>
<div class="mapbox"><iframe title="AXESS on Google Maps" src="https://maps.google.com/maps?q=11.2353358,78.881587&amp;z=17&amp;hl=en&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
<p class="fine">{T('Opp to Vallalar Hotel, First Floor, New Bus Stand, Perambalur.', 'வள்ளலார் ஹோட்டல் எதிரில், முதல் தளம், புதிய பேருந்து நிலையம், பெரம்பலூர்.')}</p>
<div class="cta"><a class="btn fill" href="{MAPS}" target="_blank" rel="noopener">{T('Open in Google Maps', 'Google Maps-இல் திறக்க')}</a></div></div></section>
'''


# ---------------------------------------------------------------- home: trust bar and hero
def _ti(path):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'


def trust_bar():
    items = [
        (_ti('<rect x="2" y="7" width="12" height="9" rx="1"/><path d="M14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>'), ('Local delivery', 'உள்ளூர் டெலிவரி'), ('in Perambalur', 'பெரம்பலூரில்')),
        (_ti('<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>'), ('Original OEM options', 'ஒரிஜினல் OEM தேர்வுகள்'), ('warranty as per brand terms', 'பிராண்ட் விதிப்படி வாரண்டி')),
        (_ti('<path d="M5 18V12a7 7 0 0 1 14 0v6"/><rect x="3" y="12" width="4" height="7" rx="1.5"/><rect x="17" y="12" width="4" height="7" rx="1.5"/>'), ('Local support', 'உள்ளூர் சப்போர்ட்'), ('in Perambalur', 'பெரம்பலூரில்')),
        (_ti('<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>'), ('Phone pickup', 'போன் பிக்அப்'), ('for repair and service', 'ரிப்பேர், சர்வீஸுக்கு')),
    ]
    cells = ''.join(f'<li>{ic}<span><b>{T(*a)}</b><small>{T(*b)}</small></span></li>' for ic, a, b in items)
    return f'<div class="trust" role="region" aria-label="Why shop with AXESS"><ul class="wrap">{cells}</ul></div>\n'


def hero_art():
    # Floating product photos for the first hero slide. Phones: Apple and Samsung product images.
    # Accessories: Unsplash License photos and AXESS's own ZenX glass photo. Sources in img/hero/CREDITS.md.
    acc = [
        ('glass', 'Tempered glass', 'டெம்பர்டு கிளாஸ்'),
        ('case', 'Phone case', 'போன் கேஸ்'),
        ('charger', 'Fast charger', 'ஃபாஸ்ட் சார்ஜர்'),
        ('cable', 'Charging cable', 'சார்ஜிங் கேபிள்'),
        ('tws', 'Wireless earbuds', 'வயர்லெஸ் இயர்பட்ஸ்'),
        ('stand', 'Mobile stand', 'மொபைல் ஸ்டாண்ட்'),
    ]
    tiles = ''.join(
        f'<figure class="acc acc-{k}" style="--i:{n}"><img src="img/hero/{k}.webp" alt="" width="400" height="300" decoding="async">'
        f'<figcaption>{T(en, ta)}</figcaption></figure>'
        for n, (k, en, ta) in enumerate(acc))
    return ('<div class="pstage">'
            '<span class="pring" aria-hidden="true"></span>'
            '<figure class="ph ph-ip"><img src="img/hero/iphone-18-pro.webp" alt="iPhone 18 Pro" width="404" height="640" fetchpriority="high"><figcaption>iPhone 18 Pro</figcaption></figure>'
            '<figure class="ph ph-gs"><img src="img/hero/galaxy-s26.webp" alt="Samsung Galaxy S26" width="536" height="640" decoding="async"><figcaption>Galaxy S26</figcaption></figure>'
            f'{tiles}</div>')


def _hpcards(items):
    # items: (icon_name, viewbox, name_en, name_ta, tag_en, tag_ta)
    out = ''
    for ic, vb, ne, nt, te, tt in items:
        lib = I80 if vb == 80 else I24
        out += (f'<div class="hp"><span class="hpi"><svg viewBox="0 0 {vb} {vb}" aria-hidden="true">{lib[ic]}</svg></span>'
                f'<b>{T(ne, nt)}</b><span class="tag">{T(te, tt)}</span></div>')
    return f'<div class="hprods">{out}</div>'


def hero2():
    def slide(i, n, label, copy, art, on=False):
        hid = '' if on else ' aria-hidden="true"'
        return (f'<div class="hslide{" on" if on else ""}" role="group" aria-roledescription="slide" aria-label="{i} of {n}: {label}"{hid}>'
                f'<div class="wrap hgrid"><div class="hcopy">{copy}</div><div class="hart">{art}</div></div></div>')
    s1 = f'''<h1>{T('Find the right ', 'உங்கள் போனுக்கு பொருந்தும் ')}<em>{T('accessories', 'ஆக்சசரீஸைக்')}</em>{T(' for your phone.', ' கண்டுபிடியுங்கள்.')}</h1>
<p>{T('Covers, screen protectors, chargers, cables, audio and more, at AXESS Perambalur. Pick your phone, we show what fits, then you check price and stock on WhatsApp.', 'கவர், ஸ்கிரீன் ப்ரொடெக்டர், சார்ஜர், கேபிள், ஆடியோ மற்றும் பல, AXESS பெரம்பலூரில். உங்கள் போனைத் தேர்ந்தெடுங்கள், பொருந்துவதைக் காட்டுவோம், பிறகு விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் பாருங்கள்.')}</p>
<div class="cta"><a class="btn fill big" href="#find">{T('Pick your phone', 'உங்கள் போனைத் தேர்ந்தெடுங்கள்')} <span aria-hidden="true">&darr;</span></a><a class="btn" href="catalogue.html">{T('Full catalogue', 'முழு கேட்டலாக்')}</a></div>'''
    s2 = f'''<p class="eyebrow">{T("This week's offers", 'இந்த வார ஆஃபர்கள்')}</p>
<h2 class="h1">{T('Save on combos, ', 'காம்போ, ஸ்கின், சார்ஜரில் ')}<em>{T('skins and chargers.', 'சேமியுங்கள்.')}</em></h2>
<p>{T('Pick a deal and tap WhatsApp. We confirm the price and stock for your phone.', 'ஒரு ஆஃபரைத் தேர்ந்தெடுத்து வாட்ஸ்அப்பை அழுத்துங்கள். உங்கள் போனுக்கான விலை, ஸ்டாக்கை உறுதி செய்வோம்.')}</p>
<div class="cta"><a class="btn fill big" href="#ofH">{T('See all offers', 'அனைத்து ஆஃபர்கள்')} <span aria-hidden="true">&rarr;</span></a><a class="btn wa" href="{wa('Hi AXESS, please share this week offers for my phone. My phone model is: ')}" target="_blank" rel="noopener">{WAI}{T('Ask on WhatsApp', 'வாட்ஸ்அப்பில் கேளுங்கள்')}</a></div>'''
    a2 = _hpcards([
        ('glass', 80, 'Glass + clear case combo', 'கிளாஸ் + கிளியர் கேஸ் காம்போ', '10% off', '10% தள்ளுபடி'),
        ('skin', 80, 'Printed mobile skin', 'பிரிண்டட் மொபைல் ஸ்கின்', 'From ₹99', '₹99 முதல்'),
        ('charger', 80, 'ZenX charger + C to C cable', 'ZenX சார்ஜர் + C to C கேபிள்', 'Combo price', 'காம்போ விலை'),
        ('case', 80, 'Free accessories with a new phone', 'புது போனுடன் இலவச ஆக்சசரீஸ்', 'At XMOBILES*', 'XMOBILES-இல்*'),
    ])
    s3 = f'''<p class="eyebrow">{T('Phone repair', 'மொபைல் ரிப்பேர்')}</p>
<h2 class="h1">{T('Cracked screen or weak battery? ', 'உடைந்த திரை அல்லது பலவீனமான பேட்டரி? ')}<em>{T('We fix it here.', 'இங்கேயே சரிசெய்வோம்.')}</em></h2>
<p>{T('Display, battery, charging port and camera repairs at the New Bus Stand, with phone pickup in Perambalur. Send your model for an estimate.', 'புதிய பேருந்து நிலையத்தில் டிஸ்ப்ளே, பேட்டரி, சார்ஜிங் போர்ட், கேமரா ரிப்பேர், பெரம்பலூரில் போன் பிக்அப்புடன். மதிப்பீட்டுக்கு உங்கள் மாடலை அனுப்புங்கள்.')}</p>
<div class="cta"><a class="btn fill big" href="services.html">{T('See repairs', 'ரிப்பேர் பாருங்கள்')} <span aria-hidden="true">&rarr;</span></a><a class="btn wa" href="{wa('Hi AXESS, I need a repair estimate. My phone model is: ')}" target="_blank" rel="noopener">{WAI}{T('Get an estimate', 'மதிப்பீடு பெற')}</a></div>'''
    a3 = _hpcards([
        ('display', 24, 'Display replacement', 'டிஸ்ப்ளே மாற்றம்', 'Get estimate', 'மதிப்பீடு'),
        ('battery', 24, 'Battery replacement', 'பேட்டரி மாற்றம்', 'Get estimate', 'மதிப்பீடு'),
        ('port', 24, 'Charging port repair', 'சார்ஜிங் போர்ட் ரிப்பேர்', 'Get estimate', 'மதிப்பீடு'),
        ('camera', 24, 'Camera repair', 'கேமரா ரிப்பேர்', 'Get estimate', 'மதிப்பீடு'),
    ])
    s4 = f'''<p class="eyebrow">{T('Content creator bundle', 'கன்டென்ட் கிரியேட்டர் பண்டில்')}</p>
<h2 class="h1">{T('Reels starter kit, ', 'ரீல்ஸ் ஸ்டார்டர் கிட், ')}<em>{T('one bundle price.', 'ஒரே பண்டில் விலை.')}</em></h2>
<p>{T('Tripod, ring light and wireless collar mic for reels, vlogs and live selling. Add a gimbal for smooth walking shots.', 'ரீல்ஸ், வ்லாக், லைவ் விற்பனைக்கு டிரைபாட், ரிங் லைட், வயர்லெஸ் காலர் மைக். நடைப் படப்பிடிப்புக்கு ஜிம்பலையும் சேர்க்கலாம்.')}</p>
<div class="cta"><a class="btn fill big" href="creators.html#kits">{T('See creator kits', 'கிரியேட்டர் கிட்கள்')} <span aria-hidden="true">&rarr;</span></a><a class="btn wa" href="{wa('Hi AXESS, please share the bundle price for the Reels starter kit (tripod, ring light, wireless collar mic).')}" target="_blank" rel="noopener">{WAI}{T('Ask the bundle price', 'பண்டில் விலை கேளுங்கள்')}</a></div>'''
    a4 = _hpcards([
        ('tripod', 80, 'Tripod with phone holder', 'போன் ஹோல்டருடன் டிரைபாட்', 'In the kit', 'கிட்டில் உள்ளது'),
        ('ring', 80, 'Ring light', 'ரிங் லைட்', 'In the kit', 'கிட்டில் உள்ளது'),
        ('lav', 80, 'Wireless collar mic', 'வயர்லெஸ் காலர் மைக்', 'In the kit', 'கிட்டில் உள்ளது'),
        ('gimbal', 80, 'Gimbal stabiliser', 'ஜிம்பல் ஸ்டெபிலைசர்', 'Add-on', 'கூடுதல்'),
    ])
    slides = [('Find accessories', s1, hero_art()), ('Offers', s2, a2), ('Phone repair', s3, a3), ('Content creator bundle', s4, a4)]
    n = len(slides)
    body = ''.join(slide(i + 1, n, lab, c, a, on=(i == 0)) for i, (lab, c, a) in enumerate(slides))
    dots = ''.join(f'<button type="button" aria-label="Slide {i + 1}: {lab}" aria-current="{"true" if i == 0 else "false"}"></button>' for i, (lab, _, _) in enumerate(slides))
    ctrl = (f'<div class="wrap hctrl"><button type="button" class="hs-btn hs-prev" aria-label="Previous slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5 L8 12 L15 19"/></svg></button>'
            f'<div class="hdots">{dots}</div>'
            f'<button type="button" class="hs-btn hs-next" aria-label="Next slide"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5 L16 12 L9 19"/></svg></button>'
            f'<button type="button" class="hs-btn hs-pause" aria-pressed="false" aria-label="Pause slideshow"><svg class="pa" viewBox="0 0 14 14" aria-hidden="true"><rect x="2" y="1" width="3.5" height="12"/><rect x="8.5" y="1" width="3.5" height="12"/></svg><svg class="pl" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1 L13 7 L3 13 Z"/></svg></button></div>')
    return f'<section class="hero2 hslider" role="region" aria-roledescription="carousel" aria-label="Featured">{body}{ctrl}</section>\n'


def home_hero():
    return trust_bar() + hero2()
