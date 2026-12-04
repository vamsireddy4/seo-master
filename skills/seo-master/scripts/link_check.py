#!/usr/bin/env python3
"""Are the backlinks you earned (or paid for) still there?

Usage: link_check.py targets.csv        (columns: page_url,target_url)
       link_check.py --selftest

GETs each linking page (never trusts HEAD: many servers answer HEAD wrongly) and looks for
an <a href> pointing at target_url. Status per row:
  verified      page loads and links to the target (rel tokens and page meta nofollow shown)
  link_removed  page loads, link is gone
  lost          page is 404/410
  server_error  5xx: recheck later before calling it lost
  not_checked   403/429/timeout/other: bot-blocked or rate-limited, check by hand
Matching ignores scheme, "www.", trailing slash and #fragment. Exit 1 if any lost/link_removed.
Stdlib only.
"""
import csv
import os
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crawl import fetch  # GET with status, never raises (0 = network error), shared


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors, self.meta_nofollow = [], False

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "a" and a.get("href"):
            self.anchors.append((a["href"], a.get("rel", "").lower().split()))
        elif tag == "meta" and a.get("name", "").lower() in ("robots", "googlebot") and "nofollow" in a.get("content", "").lower():
            self.meta_nofollow = True


def norm(url):
    p = urlsplit(url)
    host = p.netloc.lower().removeprefix("www.")
    return host + (p.path.rstrip("/") or "") + ("?" + p.query if p.query else "")


def check(page_url, target_url, status, html):
    if status in (404, 410): return "lost", ""
    if status >= 500: return "server_error", ""
    if status != 200: return "not_checked", f"HTTP {status or 'timeout/network error'}"
    p = Links(); p.feed(html)
    want = norm(target_url)
    for href, rel in p.anchors:
        if norm(urljoin(page_url, href)) == want:
            notes = ["rel=" + " ".join(rel)] if rel else ["followed"] if not p.meta_nofollow else []
            if p.meta_nofollow: notes.append("page meta nofollow")
            return "verified", ", ".join(notes)
    return "link_removed", ""


def selftest():
    html = ('<html><head></head><body><a href="https://www.x.com/pricing/#top" rel="Sponsored NoFollow">x</a>'
            '<a href="/local">l</a></body></html>')
    assert check("https://blog.com/p", "http://x.com/pricing", 200, html) == ("verified", "rel=sponsored nofollow")
    assert check("https://blog.com/p", "https://blog.com/local/", 200, html) == ("verified", "followed")
    meta = html.replace("<head>", '<head><meta name="robots" content="index, nofollow">')
    assert check("https://blog.com/p", "https://blog.com/local", 200, meta) == ("verified", "page meta nofollow")
    assert check("https://blog.com/p", "https://x.com/other", 200, html)[0] == "link_removed"
    assert [check("u", "t", s, "")[0] for s in (404, 410, 503, 403, 429, 0)] == \
        ["lost", "lost", "server_error", "not_checked", "not_checked", "not_checked"]
    print("selftest ok")


def main(path):
    counts, bad = {}, False
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            page, target = row["page_url"].strip(), row["target_url"].strip()
            status, _, html = fetch(page)
            st, note = check(page, target, status, html)
            counts[st] = counts.get(st, 0) + 1
            bad |= st in ("lost", "link_removed")
            print(f"{st:13} {page} -> {target}" + (f"  ({note})" if note else ""))
    print("\n" + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) == 2:
        sys.exit(main(sys.argv[1]))
    else:
        sys.exit(__doc__)
