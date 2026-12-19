"""Fetch public RSS/Atom feeds and write news.json (titles, links, dates, short summaries only)."""
import json, re, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
FEEDS = [  # edit this list; a feed that fails is skipped
    ("CISA Advisories", "https://www.cisa.gov/cybersecurity-advisories/all.xml"),
    ("The Hacker News", "https://feeds.feedburner.com/TheHackersNews"),
    ("BleepingComputer", "https://www.bleepingcomputer.com/feed/"),
    ("Krebs on Security", "https://krebsonsecurity.com/feed/"),
]
def iso(s):
    try: d = parsedate_to_datetime(s)
    except Exception: d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    return (d if d.tzinfo else d.replace(tzinfo=timezone.utc)).astimezone(timezone.utc).isoformat()
def txt(e, *names):
    for n in names:
        x = e.find(n)
        if x is not None and (x.text or "").strip(): return x.text.strip()
    return ""
items, ok, failed = [], [], []
for name, url in FEEDS:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "osint-hub-news/1.0"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
        A = "{http://www.w3.org/2005/Atom}"
        rows = root.findall(".//item") + root.findall(f".//{A}entry")
        for e in rows[:15]:
            link = txt(e, "link") or (e.find(f"{A}link").get("href") if e.find(f"{A}link") is not None else "")
            d = txt(e, "pubDate", f"{A}published", f"{A}updated")
            if not link.startswith("http") or not d: continue
            s = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt(e, "description", f"{A}summary")))[:200]
            items.append({"id": link, "title": txt(e, "title", f"{A}title"), "url": link, "p": iso(d), "d": s, "src": name})
        ok.append(name)
    except Exception as ex:
        failed.append(f"{name}: {type(ex).__name__}")
items.sort(key=lambda x: x["p"], reverse=True)
json.dump({"updated": datetime.now(timezone.utc).isoformat(), "ok": ok, "failed": failed, "items": items[:150]}, open("news.json", "w"), indent=1)
print(len(items), "items;", "failed:", failed)
