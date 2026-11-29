# broitsonething.com — One Thing (dubstep/riddim artist, Cincinnati)

Static site hosted on GitHub Pages from this repo (`main` branch, root). Custom domain `www.broitsonething.com` (GoDaddy DNS → GitHub). Owner: Shawn (artist name One Thing).

## How the site is built
- **Every HTML page is generated** by `_build/build.py`. Never hand-edit `index.html`, `music/`, `hypnosis/`, `video/`, `presskit/`, `merch/` or `404.html` — edit `_build/build.py`, then run:
  ```
  python3 _build/build.py
  ```
- Shared styles: `assets/style.css`. Shared JS (mobile menu, wub bars, countdown): `assets/site.js`. CSS/JS links get a content-hash `?v=` automatically on each build.
- Images: `images/` (covers, press photos, merch in `images/merch/`, lookbook in `images/lookbook/`). Hero video: `video/one-thing-live.mp4` (silent loop, keep it under ~4 MB).
- `files/` holds the press-kit zips. `sitemap.xml`, `robots.txt`, `CNAME` are written by the build.
- `_build/product_art.py` makes 3:4 store images for Fourthwall: `python3 _build/product_art.py COVER OUT_PREFIX "TITLE" "KIND"`.

## Key facts (in build.py constants)
- Store: Fourthwall at https://shop.broitsonething.com (product URLs under `/products/`). `SHOP_LIVE = True`.
- Merch/digital product lists: `PRODUCTS` and `DIGITAL` in build.py.
- Surprise MF releases Fri Dec 4, 2026 12:00 AM ET (`DROP_ISO`); pre-save = DistroKid HyperFollow. After release, swap the countdown section for an "out now" card.
- Press quotes: `QUOTES` (Melodrift, Entertainment Now) and `reacts(...)` blocks for IDFK and Surprise MF.
- Brand: black `#08080b`, acid green `#c6ff00`, hot pink `#ff2bd6`; fonts Unbounded (display) + Space Mono.

## Publishing
Commit and push to `main`; GitHub Pages deploys in ~1 minute. Browsers may cache pages up to 10 minutes — check in a private tab.
