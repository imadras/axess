# AXESS Perambalur website

Static website for AXESS, Mobile Accessories | Repair & Service | Gadgets, New Bus Stand, Perambalur.
Host it on GitHub Pages. The `CNAME` file points it at axess.in.

## Folders
- Pages in the root are English. `ta/` holds the same pages in Tamil.
- `img/` holds photos. Replace the storefront, why-axess and ZenX photos with real ones when ready.
- `build-source/` holds the generator (`build.py` and its parts). Run `python3 build.py` inside a copy of the site folder to rebuild every page, in both languages, after changing text, offers or items.

## Things to fill in later
- Real reviews: `REVIEWS` and `RATING` in `build-source/extra_part.py`.
- Real products, photos and prices: `ITEMS` in `build-source/extra_part.py`.
- Google review link: replace the Maps link in the QR code once you have the g.page review link.
- Offers: `OFFERS` in `build-source/extra_part.py`.

## Phone finder (home page, right after the hero, and models.html)
- `phones.js` is the one data file: brands, accessory types (with which phones each one fits), stock marks, the XMOBILES button, phones added by hand (coming-soon phones too), and the phone list. How to edit each part is written at the top of the file.
- `finder.js` draws the finder from `phones.js`. Customers search or filter by brand, pick their phone, add accessories to a list and send it on WhatsApp. No checkout.
- The phone list (about 1,370 phones: Android from 2019, iPhone from 2017) comes from the Tamil Mobiles phone library, with each phone's charging port, charging watts, headphone jack, wireless charging, memory card slot, fold type and whether the maker still sells it in India. `build-source/phones_update.py` rewrites only the PHONES block in `phones.js` and the photos in `img/phones/`. Photos in `img/phones/own/<id>.webp` win over the Tamil Mobiles ones.
- Each phone links to its spec page on tamilmobiles.com. About 60 newer Samsung and Apple photos load from Samsung's and Apple's own sites, as on Tamil Mobiles.
- "Want this phone?": a small button to XMOBILES, only on phones the maker still sells new in India (flag `n`), coming-soon phones, and phones XMOBILES has a page for (`XMOBILES.pages` in `phones.js`; those open their page on www.xmobiles.in, the rest open a WhatsApp chat with XMOBILES). Discontinued phones get no button. The sale status comes from Tamil Mobiles (src/status.mjs, checked on the makers' India pages).
- Stock: nothing is marked yet, so every item shows "Ask for stock". Mark items in `STOCK` in `phones.js`.

## Before every publish
1. Pull the latest imadras/tamilmobiles-website next to this folder.
2. Run `python3 build-source/phones_update.py ../tamilmobiles-website`. It refreshes the phone list and which phones are still on sale, so discontinued phones lose the "Want this phone?" button. Read its notes: it names any XMOBILES page whose phone the maker has stopped selling, and any XMOBILES page that matches no phone.
3. Rebuild (`python3 build.py`) and check a new phone and a discontinued phone on the home page.
