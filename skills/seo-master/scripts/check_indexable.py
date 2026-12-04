#!/usr/bin/env python3
"""Check the two things that quietly kill search traffic: noindex and robots.txt blocks.

Usage: check_indexable.py <url> [<url> ...]
Exit code 1 if any URL is blocked.
"""
import os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ai_crawl_check import blocked_bots  # RFC 9309 longest-match parser, shared
from urllib.parse import urlsplit

BOTS = ["Googlebot", "Bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot"]  # search bots only; training-bot blocks are a policy choice (see ai_crawl_check.py)
UA = "Mozilla/5.0 (compatible; seo-fundamentals-check)"

def _blocks(directives):
    d = directives.lower()
    return "noindex" in d or re.search(r"(^|[\s,])none($|[\s,])", d) is not None  # "none" = noindex, nofollow


def noindex_in(html, header):
    # X-Robots-Tag may be scoped: "otherbot: noindex" doesn't apply to Google
    for part in re.split(r",(?=\s*[\w-]+\s*:)", header or ""):
        scope, _, rest = part.rpartition(":") if re.match(r"\s*[\w-]+\s*:", part) and not part.strip().lower().startswith("unavailable_after") else ("", "", part)
        if scope.strip().lower() in ("", "googlebot", "bingbot") and _blocks(rest):
            return "X-Robots-Tag header"
    for tag in re.findall(r"<meta[^>]+>", html, re.I):
        if re.search(r'name=["\']?(robots|googlebot)', tag, re.I):
            m = re.search(r'content=["\']([^"\']*)', tag, re.I)
            if m and _blocks(m.group(1)):
                return "meta robots tag"
    return None


def check(url):
    problems = []
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        html = r.read(2_000_000).decode("utf-8", "ignore")
        where = noindex_in(html, r.headers.get("X-Robots-Tag"))
    if where:
        problems.append(f"noindex via {where}")
    p = urlsplit(url)
    # Fetch robots.txt ourselves with a browser-like UA: a WAF 403 on Python's default UA would read as "disallow all".
    try:
        req = urllib.request.Request(f"{p.scheme}://{p.netloc}/robots.txt", headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                body = r.read(512_000).decode("utf-8", "ignore")  # Google reads only the first 500 KiB
                got = f"robots.txt HTTP {r.status}, {len(body)} bytes"
        except urllib.error.HTTPError as e:
            if e.code >= 500 or e.code == 429:
                raise  # Google treats 429 and 5xx as "crawling paused", not allow-all
            body, got = "", f"robots.txt HTTP {e.code}"  # other 4xx = no restrictions (RFC 9309)
        blocked = blocked_bots(body, url, BOTS)
        if blocked:
            # show what was received so a WAF/edge glitch can be told apart from a real rule; re-run before reporting
            problems.append(f"robots.txt disallows {', '.join(blocked)} ({got}; confirm with a second fetch)")
    except Exception as e:
        problems.append(f"robots.txt unreadable ({e})")
    return problems

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--selftest":
        assert noindex_in('<meta name="robots" content="noindex,follow">', None)
        assert noindex_in("", "noindex")
        assert not noindex_in('<meta name="description" content="noindex tips">', None)
        assert noindex_in('<meta name="robots" content="none">', None)
        assert not noindex_in("", "otherbot: noindex") and noindex_in("", "googlebot: noindex")
        assert noindex_in("", "noindex, nofollow") and not noindex_in('<meta name="robots" content="index, follow">', None)
        sys.exit(print("selftest ok"))
    bad = False
    for u in sys.argv[1:]:
        try:
            probs = check(u)
        except Exception as e:
            probs = [f"fetch failed ({e})"]
        bad |= bool(probs)
        print(f"{'BLOCKED' if probs else 'INDEXABLE'}  {u}" + "".join(f"\n  - {x}" for x in probs))
    sys.exit(1 if bad else 0)
