# OSINT Intelligence Hub

Static website: no build step, server or install needed.

## Run
Unzip and open index.html in a modern browser. Or serve the folder:
    python3 -m http.server 8000
then visit http://localhost:8000

## Host
Upload these files to any static host (GitHub Pages, Netlify, Vercel).

## Files
- index.html: page shell
- styles.css: colors and layout
- app.js: views, search, investigations, graph, reports, globe
- tools-data.js: tool list as [name, category, purpose, coverage, url]

## Limits
No accounts, server database, encryption or live API integrations. Data stays in the
browser's local storage, so keep JSON backups. Tool links have not been individually tested.
The Sora font loads from Google Fonts, with a system fallback offline.

## Before going live
Replace https://YOUR-DOMAIN.com with your address in index.html, robots.txt and sitemap.xml.
Upload all files to the site root, enable HTTPS, then submit sitemap.xml in Google Search Console.
