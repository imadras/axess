# AXESS Perambalur website

Static website for AXESS, Mobile Accessories | Repair & Service | Gadgets, New Bus Stand, Perambalur.
Host it on GitHub Pages. The `CNAME` file points it at axess.in.

## Folders
- Pages in the root are English. `ta/` holds the same pages in Tamil.
- `img/` holds photos. Replace the storefront, why-axess and ZenX photos with real ones when ready.
- `build-source/` holds the generator (`build.py` and its parts). Run `python3 build.py` inside a copy of the site folder to rebuild every page, in both languages, after changing text, offers or items.

## Things to fill in later
- Real reviews: `REVIEWS` and `RATING` in `build-source/extra_part.py`.
- Real products, photos and prices: `ITEMS` in `build-source/extra_part.py`, and the model list in `build-source/models_part.py`.
- Google review link: replace the Maps link in the QR code once you have the g.page review link.
- Offers: `OFFERS` in `build-source/extra_part.py`.
