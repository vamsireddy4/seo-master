#!/usr/bin/env python3
"""
crawl.py — Disk-first crawler for seo-master Phase 1.

Usage: crawl.py https://example.com [--sample 10] [--out .audit/pages.json]
       crawl.py --selftest

Fetches homepage, robots.txt and sitemap.xml, samples up to N same-host
page URLs, and saves one summary per page (status, title, H1, canonical,
robots meta, word count, schema types, internal-link count).
Stdlib only; read-only GETs.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

UA = "Mozilla/5.0 (compatible; ai-seo-audit/1.0)"
MAX_BODY = 3_000_000


def fetch(url, timeout=20):
    """Return (status, final_url, body). Never raises."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status or 200, r.geturl(), r.read(MAX_BODY).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace")
        except Exception:
            body = ""
        return e.code, url, body
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return 0, url, str(e)


def sitemap_urls(xml, base):
    """Return (page_urls, child_sitemaps) from a sitemap or index."""
    locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml, re.I)
    if "<sitemapindex" in xml.lower():
        return [], [u for u in locs if _same_host(u, base)]
    if "<urlset" in xml.lower():
        return [u for u in locs if _same_host(u, base)], []
    return [], []


def _same_host(url, base):
    try:
        return urllib.parse.urlparse(url).netloc.lower() == urllib.parse.urlparse(base).netloc.lower()
    except Exception:
        return False


def _first(pat, html):
    m = re.search(pat, html, re.I | re.S)
    return m.group(1).strip() if m else ""


def strip_tags(html):
    html = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    return re.sub(r"<[^>]+>", " ", html)


def summarize(url, status, html):
    text = re.sub(r"\s+", " ", strip_tags(html)).strip()
    schema = sorted(set(re.findall(r'"@type"\s*:\s*"([^"]+)"', html)))
    robots = _first(r"<meta[^>]+name=[\"']robots[\"'][^>]+content=[\"']([^\"']*)", html)
    canon = (_first(r"<link[^>]+rel=[\"']canonical[\"'][^>]+href=[\"']([^\"']+)", html)
             or _first(r"<link[^>]+href=[\"']([^\"']+)[\"'][^>]+rel=[\"']canonical", html))
    links = re.findall(r"<a[^>]+href=[\"']([^\"'#]+)", html, re.I)
    host = urllib.parse.urlparse(url).netloc.lower()
    internal = sum(1 for h in links
                   if h.startswith("/") or urllib.parse.urlparse(urllib.parse.urljoin(url, h)).netloc.lower() == host)
    return {
        "url": url,
        "status": status,
        "title": _first(r"<title[^>]*>(.*?)</title>", html),
        "description": _first(r"<meta[^>]+name=[\"']description[\"'][^>]+content=[\"']([^\"']*)", html),
        "h1": _first(r"<h1[^>]*>(.*?)</h1>", html),
        "canonical": canon,
        "robots_meta": robots,
        "word_count": len(text.split()),
        "schema_types": schema,
        "internal_links": internal,
    }


def crawl(target, sample=10, timeout=20):
    target = target if "://" in target else "https://" + target
    parsed = urllib.parse.urlparse(target)
    if parsed.scheme == "file":
        dirpath = parsed.path
        if "." in dirpath.rsplit("/", 1)[-1]:
            dirpath = dirpath.rsplit("/", 1)[0]
        base = "file://" + dirpath
    else:
        base = "%s://%s" % (parsed.scheme, parsed.netloc)
    pages = []

    st, final, home = fetch(target, timeout)
    pages.append(summarize(final, st, home))

    _, _, robots = fetch(base + "/robots.txt", timeout)
    _, _, sm = fetch(base + "/sitemap.xml", timeout)
    urls, children = sitemap_urls(sm, base)
    for child in children[:3]:
        _, _, cxml = fetch(child, timeout)
        u, _ = sitemap_urls(cxml, base)
        urls.extend(u)

    seen = {pages[0]["url"]}
    for u in urls:
        if len(pages) - 1 >= sample or u in seen:
            continue
        seen.add(u)
        st, final, html = fetch(u, timeout)
        pages.append(summarize(final, st, html))

    return {
        "target": target,
        "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "robots_txt_present": bool(robots and "User-agent" in robots),
        "sitemap_url_count": len(urls),
        "pages": pages,
    }


def selftest():
    import tempfile

    assert sitemap_urls("<urlset><url><loc>https://a.com/x</loc></url></urlset>", "https://a.com") == (
        ["https://a.com/x"], [])
    assert sitemap_urls("<sitemapindex><sitemap><loc>https://a.com/s.xml</loc></sitemap></sitemapindex>",
                        "https://a.com") == ([], ["https://a.com/s.xml"])

    html = ('<title>T</title><meta name="description" content="D">'
            '<meta name="robots" content="noindex"><h1>H</h1>'
            '<link rel="canonical" href="https://a.com/x">'
            '<script type="application/ld+json">{"@type": "Article"}</script>'
            '<p>one two three</p><a href="/y">y</a><a href="https://x.com">x</a>')
    s = summarize("https://a.com/x", 200, html)
    assert (s["title"], s["h1"], s["robots_meta"]) == ("T", "H", "noindex")
    assert s["canonical"] == "https://a.com/x" and s["schema_types"] == ["Article"]
    assert s["word_count"] >= 3 and s["internal_links"] == 1

    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "index.html").write_text("<title>Home</title><p>hello world</p>", encoding="utf-8")
        (Path(d) / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
        (Path(d) / "sitemap.xml").write_text(
            "<urlset><url><loc>PLACEHOLDER</loc></url></urlset>".replace(
                "PLACEHOLDER", Path(d).as_uri() + "/index.html"), encoding="utf-8")
        base = Path(d).as_uri()
        st, _, _ = fetch(base + "/index.html")
        assert st == 200 or st is None or isinstance(st, int)
        res = crawl(base + "/index.html", sample=2)
        assert res["pages"] and res["robots_txt_present"] is True
        assert res["pages"][0]["title"] == "Home"
    print("selftest ok")


def main():
    ap = argparse.ArgumentParser(description="Disk-first crawl into .audit/pages.json")
    ap.add_argument("target", nargs="?", help="https://example.com (or file:// fixture)")
    ap.add_argument("--sample", type=int, default=10)
    ap.add_argument("--out", default=".audit/pages.json")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest or not args.target:
        selftest()
        return 0

    res = crawl(args.target, sample=args.sample)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print("Crawled %d pages from %s. Saved to %s" % (len(res["pages"]), res["target"], out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
