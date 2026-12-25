# KoraNova website
Preview: run `python3 -m http.server 8000` in this folder, then open http://localhost:8000

## Deploy free on Cloudflare Pages
1. In the Cloudflare dashboard open Workers & Pages, create a Pages project and choose direct upload.
2. Upload this folder and deploy. You get a free *.pages.dev address.
3. Replace YOUR-SITE.pages.dev in index.html, robots.txt and sitemap.xml with it, then upload again.

## Assets you need to provide
- Logo (the current wordmark is text)
- Hero artwork if you want it instead of the trailer thumbnail
- Approved screenshots (the gallery currently loads images from your itch.io page)
- Trailer: the ID is set in the data-v attribute and links in index.html

## Your media
Run `python3 fetch_media.py` once in this folder to store the trailer thumbnail and itch.io images locally. Check the images before publishing. assets/stadium.jpg is original website artwork, not gameplay.
