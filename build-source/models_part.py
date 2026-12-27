# ---------------------------------------------------------------- phone model finder
# exec'd from build.py, so it shares its globals (T, e, wa, head, header, footer, phero, write, WAI, WA, ASSET_V ...)
# The phones and accessories live in phones.js (one data file); finder.js draws them in the page.
# To refresh the phone list from the Tamil Mobiles library: python3 build-source/phones_update.py /path/to/tamilmobiles-website
import re


def slug(x):
    return re.sub(r'[^a-z0-9]+', '-', x.lower()).strip('-')


# brand names used by the small "find by brand" strip; the full list and every model are in phones.js
BRANDS = [(b, None) for b in ['Apple', 'Samsung', 'Vivo', 'OPPO', 'Realme', 'Redmi', 'POCO', 'Motorola', 'Nothing', 'OnePlus', 'Google', 'iQOO']]


def finder_scripts():
    return f'<script src="phones.js?v={ASSET_V}"></script>\n<script src="finder.js?v={ASSET_V}"></script>\n'


def finder_block():
    srch = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 L21 21"/></svg>')
    return f'''<section class="sec pfsec" id="find" aria-labelledby="pfH"><div class="wrap"><div id="pf" data-wa="{WA}">
<div id="pfp">
<h2 class="s" id="pfH">{T('Which phone do you have?', 'உங்களிடம் எந்த போன் உள்ளது?')}</h2>
<p class="pflead">{T('Pick your model and see every accessory we have for it: glass, cases, chargers, earphones and more.', 'உங்கள் மாடலைத் தேர்ந்தெடுங்கள்; அதற்கு எங்களிடம் உள்ள எல்லா ஆக்சசரீஸையும் பாருங்கள்: கிளாஸ், கேஸ், சார்ஜர், இயர்போன் மற்றும் பல.')}</p>
<label class="pfsearch">{srch}<input id="pfq" type="search" placeholder="Type your model, for example A35 or iPhone 15" data-en-ph="Type your model, for example A35 or iPhone 15" data-ta-ph="மாடலை டைப் செய்யுங்கள், உதாரணம் A35 அல்லது iPhone 15" aria-label="Search your phone model" data-ta-aria="உங்கள் போன் மாடலைத் தேடுங்கள்" autocomplete="off" enterkeyhint="search"></label>
<div class="pfchips" id="pfb" role="group" aria-label="Brand"></div>
<p class="pfcount" id="pfn" aria-live="polite"></p>
<div class="pfgrid" id="pfg"></div>
<div class="pfmore"><button type="button" class="btn" id="pfm" hidden>{T('Show more', 'மேலும்')}</button></div>
<div class="panel" id="pfx" hidden><h3>{T('Cannot find your phone?', 'உங்கள் போன் கிடைக்கவில்லையா?')}</h3><p>{T('Send us the model on WhatsApp. We check what we have and reply with price and stock.', 'மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள். எங்களிடம் உள்ளதைப் பார்த்து விலை, ஸ்டாக்குடன் பதிலளிப்போம்.')}</p>
<div class="cta"><a class="btn wa" href="{wa('Hi AXESS, my phone model is: ')}" target="_blank" rel="noopener">{WAI}{T('WhatsApp us your model', 'மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள்')}</a></div></div>
<noscript><p class="hint">{T('Send your phone model on WhatsApp and we reply with the accessories we have for it.', 'உங்கள் போன் மாடலை வாட்ஸ்அப்பில் அனுப்புங்கள்; அதற்கான ஆக்சசரீஸைச் சொல்வோம்.')}</p></noscript>
</div>
<div id="pfr" hidden></div>
<div class="pfbar" id="pfs" hidden></div>
</div></div></section>
'''


def build_models():
    b = head('Find Accessories for Your Phone Model | AXESS Perambalur',
             'Choose your phone from more than a thousand models sold in India and see the tempered glass, cases, chargers, cables, earphones and other accessories AXESS Perambalur has for it. Ask price and stock on WhatsApp.',
             'models.html',
             'Phone model finder for a mobile accessories shop. A visitor searches or filters by brand among about 1,400 phones with photos, picks theirs, and sees the screen glass, cases, chargers, earphones, stands and storage that fit it, each with a WhatsApp button and a list they can send in one message. English and Tamil.')
    b += header('models.html')
    b += phero('Phone models', 'போன் மாடல்', 'Find accessories for your phone', 'உங்கள் போனுக்கான ஆக்சசரீஸ்',
               'Search your model or pick your brand. We show what fits, then you check price and stock on WhatsApp.',
               'மாடலைத் தேடுங்கள் அல்லது பிராண்டைத் தேர்ந்தெடுங்கள். எது பொருந்தும் என்று காட்டுவோம், பிறகு விலை, ஸ்டாக்கை வாட்ஸ்அப்பில் பாருங்கள்.')
    b += finder_block() + finder_scripts()
    b += phone_index_block()
    b += footer(True)
    write('models.html', b)
