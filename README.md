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
- "Want this phone?": a small button to XMOBILES. Phones in `XMOBILES.pages` in `phones.js` that XMOBILES still lists on its Mobiles page and marks In Stock open their page on www.xmobiles.in, even if the maker has stopped selling them; the button goes once XMOBILES sells out, marks them out of stock or removes the listing. Other phones the maker still sells new in India (flag `n`, from Tamil Mobiles' sale status, src/status.mjs) and coming-soon phones open a WhatsApp chat with XMOBILES. Other discontinued phones get no button.
- Stock: nothing is marked yet, so every item shows "Ask for stock". Mark items in `STOCK` in `phones.js`.

## Phone pages (for Google)
- The finder works inside the page, so Google cannot see its phones. `build-source/phonepages_part.py` also makes one plain page per phone that is still on sale (flag `n`) or that XMOBILES still lists in stock: `<id>-accessories.html` in English and `ta/<id>-accessories.html` in Tamil (about 246 today). Each has the phone's photo, facts, the accessories that fit it (same rules as the finder), WhatsApp buttons, a short Q and A, and links to more phones of the brand.
- models.html lists every phone page under "Accessories by phone", and sitemap.xml includes them all.
- The build reads phones.js and finder.js with `node`, so node must be installed.
- A phone that loses flag `n` (and is not in stock at XMOBILES) loses its page on the next build.
- `build-source/lastmod.json` remembers when each page last changed, for the dates in sitemap.xml. Keep it in the repo.

## Before every publish
1. Pull the latest imadras/tamilmobiles-website and imadras/xmobiles-website next to this folder.
2. Run `python3 build-source/phones_update.py ../tamilmobiles-website ../xmobiles-website`. It refreshes the phone list, which phones the makers still sell, and which XMOBILES phones are still listed and in stock, so a discontinued phone loses the "Want this phone?" button once XMOBILES no longer has it. Read what it prints: it names each XMOBILES page that is removed, unlisted or not In Stock.
3. Rebuild (`python3 build.py`) and check a new phone and a discontinued phone on the home page.
