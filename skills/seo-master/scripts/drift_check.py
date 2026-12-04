#!/usr/bin/env python3
"""SEO drift check: snapshot a page, then flag what changed since.

Usage: drift_check.py baseline URL [--store drift.json]
       drift_check.py compare URL [--store drift.json]
       drift_check.py --selftest

Snapshot: status, title, meta description, canonical, robots meta + X-Robots-Tag, H1,
JSON-LD @types, og:* tags, main-text hash. Stored per URL in a JSON file.
compare prints CRITICAL / WARNING / INFO lines; exit 1 if any CRITICAL.
  CRITICAL: noindex added, canonical changed/removed, title or H1 removed, H1 similarity < 0.5,
            status became 4xx/5xx, a rich-result schema type removed
  WARNING:  title or meta description changed, an og: tag removed, only FAQPage/HowTo removed
  INFO:     schema type added, main text changed
Rules after claude-seo drift_compare. Stdlib only.
"""
import difflib
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crawl import summarize, strip_tags  # title/description/h1/canonical/robots/schema parsing, shared

UA = "Mozilla/5.0 (compatible; seo-drift-check/1.0)"
RETIRED = {"FAQPage", "HowTo"}  # rich results restricted/retired: losing them is a warning, not an outage


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.headers.get("X-Robots-Tag", ""), r.read(3_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("X-Robots-Tag", "") if e.headers else "", ""


def snapshot(url, status, x_robots, html):
    s = summarize(url, status, html)
    og = dict(re.findall(r"<meta[^>]+property=[\"'](og:[^\"']+)[\"'][^>]+content=[\"']([^\"']*)", html, re.I))
    text = re.sub(r"\s+", " ", strip_tags(html)).strip()
    return {"status": status, "title": s["title"], "description": s["description"], "canonical": s["canonical"],
            "robots": (s["robots_meta"] + " " + x_robots).strip().lower(),
            "h1": re.sub(r"\s+", " ", strip_tags(s["h1"])).strip(),
            # ponytail: regex @type strings only (arrays like ["A","B"] missed), use json.loads walk if that matters
            "schema": s["schema_types"], "og": og, "text_hash": hashlib.sha256(text.encode()).hexdigest()[:16]}


def compare(old, new):
    out = []
    add = lambda lvl, msg: out.append((lvl, msg))
    if "noindex" in new["robots"] and "noindex" not in old["robots"]: add("CRITICAL", "noindex added")
    if old["canonical"] and old["canonical"] != new["canonical"]:
        add("CRITICAL", f"canonical {'removed' if not new['canonical'] else 'changed'}: {old['canonical']} -> {new['canonical']}")
    if new["status"] >= 400 and old["status"] < 400: add("CRITICAL", f"status became {new['status']}")
    if old["title"] and not new["title"]: add("CRITICAL", "title removed")
    elif old["title"] != new["title"]: add("WARNING", f"title changed: {old['title']!r} -> {new['title']!r}")
    if old["h1"] and not new["h1"]: add("CRITICAL", "H1 removed")
    elif old["h1"] and difflib.SequenceMatcher(None, old["h1"].lower(), new["h1"].lower()).ratio() < 0.5:
        add("CRITICAL", f"H1 rewritten: {old['h1']!r} -> {new['h1']!r}")
    if old["description"] != new["description"]: add("WARNING", "meta description changed")
    for k in sorted(set(old["og"]) - set(new["og"])): add("WARNING", f"{k} removed")
    gone, added = set(old["schema"]) - set(new["schema"]), set(new["schema"]) - set(old["schema"])
    if gone - RETIRED: add("CRITICAL", f"schema removed: {', '.join(sorted(gone))}")
    elif gone: add("WARNING", f"schema removed (retired rich result): {', '.join(sorted(gone))}")
    if added: add("INFO", f"schema added: {', '.join(sorted(added))}")
    if old["text_hash"] != new["text_hash"]: add("INFO", "main text changed")
    return out


def selftest():
    html = ('<html><head><title>Blue Widgets</title><meta name="description" content="Buy widgets">'
            '<link rel="canonical" href="https://x.com/w"><meta property="og:title" content="W">'
            '<script type="application/ld+json">{"@type":"Product"}</script>'
            '<script type="application/ld+json">{"@type":"FAQPage"}</script></head>'
            '<body><h1>Blue <b>Widgets</b></h1><p>Hello</p></body></html>')
    a = snapshot("https://x.com/w", 200, "", html)
    assert a["h1"] == "Blue Widgets" and a["schema"] == ["FAQPage", "Product"] and a["og"] == {"og:title": "W"}
    assert compare(a, a) == []
    lv = lambda o: {l for l, _ in o}
    b = snapshot("https://x.com/w", 200, "noindex", html.replace('"@type":"FAQPage"', '"@type":"Article"'))
    out = compare(a, b)
    assert ("CRITICAL", "noindex added") in out and ("WARNING", "schema removed (retired rich result): FAQPage") in out
    assert ("INFO", "schema added: Article") in out
    c = snapshot("https://x.com/w", 200, "", html.replace('"@type":"Product"', '"@type":"Thing"')
                 .replace("Blue <b>Widgets</b>", "Contact us today").replace('href="https://x.com/w"', 'href="https://x.com/"')
                 .replace('<meta property="og:title" content="W">', ""))
    out = compare(a, c)
    assert sum(l == "CRITICAL" for l, _ in out) == 3 and ("WARNING", "og:title removed") in out, out  # canonical, H1, Product
    d = snapshot("https://x.com/w", 404, "", "")
    assert {"status became 404", "title removed", "H1 removed"} <= {m for _, m in compare(a, d)}
    e = snapshot("https://x.com/w", 200, "", html.replace("<title>Blue Widgets", "<title>Blue Widgets 2026")
                 .replace("Blue <b>Widgets</b>", "Blue Widget"))
    assert lv(compare(a, e)) == {"WARNING", "INFO"}, compare(a, e)  # small H1 edit is not critical
    print("selftest ok")


def main(argv):
    store = argv[argv.index("--store") + 1] if "--store" in argv else "drift.json"
    cmd, url = argv[0], argv[1]
    db = json.load(open(store)) if os.path.exists(store) else {}
    snap = snapshot(url, *fetch(url))
    if cmd == "baseline":
        db[url] = snap
        json.dump(db, open(store, "w"), indent=1)
        print(f"baseline saved for {url} in {store}")
        return 0
    if url not in db:
        sys.exit(f"no baseline for {url} in {store}; run: drift_check.py baseline {url}")
    out = compare(db[url], snap)
    for lvl, msg in sorted(out, key=lambda x: ["CRITICAL", "WARNING", "INFO"].index(x[0])):
        print(f"{lvl:8} {msg}")
    print("no drift" if not out else "")
    return 1 if any(l == "CRITICAL" for l, _ in out) else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) >= 3 and sys.argv[1] in ("baseline", "compare"):
        sys.exit(main(sys.argv[1:]))
    else:
        sys.exit(__doc__)
