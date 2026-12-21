"""Pull posts from the Substack RSS feed into the Writing section of site/index.html.

Run from the repo root:  python3 scripts/sync_substack.py
The deploy workflow runs it every Monday. It only touches the JSON block
<script type="application/json" id="post-data"> ... </script> in the page.
Tags you add by hand to a post are kept; posts that drop off the feed are kept.
"""
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://princediop.substack.com/feed"
PAGE = "site/index.html"
START = '<script type="application/json" id="post-data">'


def fetch_feed():
    req = urllib.request.Request(FEED, headers={"User-Agent": "personal-site-sync/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        root = ET.fromstring(r.read())
    posts = []
    for item in root.iter("item"):
        url = (item.findtext("link") or "").strip().split("?")[0]
        if not url:
            continue
        post = {
            "title": (item.findtext("title") or "").strip(),
            "subtitle": (item.findtext("description") or "").strip(),
            "date": parsedate_to_datetime(item.findtext("pubDate")).date().isoformat(),
            "url": url,
        }
        posts.append(post)
    return posts


def main():
    html = open(PAGE, encoding="utf-8").read()
    a = html.index(START) + len(START)
    b = html.index("</script>", a)
    current = json.loads(html[a:b])

    try:
        fresh = fetch_feed()
    except Exception as e:  # a feed outage should never block a deploy
        print(f"Could not read the Substack feed, leaving posts as they are: {e}")
        return
    if not fresh:
        print("Feed has no posts, leaving posts as they are.")
        return

    by_url = {p["url"]: p for p in current}
    for p in fresh:
        old = by_url.get(p["url"], {})
        if old.get("tags"):
            p["tags"] = old["tags"]
    seen = {p["url"] for p in fresh}
    merged = fresh + [p for p in current if p["url"] not in seen]
    merged.sort(key=lambda p: p["date"], reverse=True)

    body = "\n[\n" + ",\n".join(
        " " + json.dumps(p, ensure_ascii=False).replace("</", "<\\/") for p in merged
    ) + "\n]\n"
    new = html[:a] + body + html[b:]
    if new == html:
        print(f"No new posts ({len(merged)} total).")
        return
    open(PAGE, "w", encoding="utf-8").write(new)
    print(f"Writing section updated: {len(merged)} posts.")


if __name__ == "__main__":
    sys.exit(main())
