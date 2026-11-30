import json, re, time
from pathlib import Path
from urllib.robotparser import RobotFileParser
import requests
from bs4 import BeautifulSoup

SITE = "https://elonmuskinterviews.wordpress.com"
LIMIT = None #  set to None to collect all
OUT = Path("data/raw")
OUT.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers["User-Agent"] = "StudentProjectCollector/1.0"

res = session.get(SITE + "/robots.txt", timeout=30)
res.raise_for_status()
robots = RobotFileParser()
robots.parse(res.text.splitlines())

def get(url):
    if not robots.can_fetch("StudentProjectCollector", url):
        raise SystemExit(f"robots.txt does not allow: {url}")
    time.sleep(2)
    return session.get(url, timeout=30)

# 1. Find post links on every listing page
links, page = [], 1
while True:
    url = f"{SITE}/category/english/" + (f"page/{page}/" if page > 1 else "")
    r = get(url)
    if r.status_code == 404:
        break
    r.raise_for_status()
    found = 0
    for a in BeautifulSoup(r.text, "html.parser").find_all("a", href=True):
        href = a["href"].split("#")[0].split("?")[0]
        if re.match(re.escape(SITE) + r"/\d{4}/\d{2}/\d{2}/[^/]+/?$", href) and href not in links:
            links.append(href)
            found += 1
    print(f"Page {page}: {found} new links")
    if found == 0:
        break
    page += 1

# 2. Save each transcript
for url in links[:LIMIT]:
    r = get(url)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    body = soup.select_one(".entry-content")
    if body is None:
        print("No content found:", url)
        continue
    for junk in body.select("script, style, .sharedaddy, #jp-post-flair"):
        junk.decompose()
    paragraphs = [" ".join(p.get_text().split()) for p in body.find_all("p")]
    data = {
        "title": soup.title.get_text(strip=True) if soup.title else "",
        "url": url,
        "date_in_url": "-".join(url.split("/")[3:6]),  # post date, not interview date
        "paragraphs": [p for p in paragraphs if p],
    }
    name = url.rstrip("/").split("/")[-1]
    (OUT / f"{name}.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Saved:", name, len(data["paragraphs"]), "paragraphs")