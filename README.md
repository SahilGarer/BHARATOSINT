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

## Update notes
New sections: India OSINT, News, Link Analysis, Evidence, Geo Map, About. Free libraries: Cytoscape.js, Leaflet, OpenStreetMap tiles, NVD API.
Logo: replace assets/logo.svg. Photo: add assets/profile.jpg (it appears in About automatically).
Browser-local data can be lost if site data is cleared; use the export buttons.

## Automatic news
Push this folder to a GitHub repository. The workflow in .github/workflows/news.yml runs every 6 hours (or on demand under Actions > Update news > Run workflow), reads the feeds listed in scripts/fetch_news.py and commits news.json. Hosts such as Vercel, Netlify or GitHub Pages redeploy on each commit. Edit FEEDS to add or remove sources, and check each feed allows this use.
