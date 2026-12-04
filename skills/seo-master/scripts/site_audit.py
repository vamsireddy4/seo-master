#!/usr/bin/env python3
"""AI-friendly SEO technical audit of a live site (the checks that found real bugs in the source video).

Usage: site_audit.py https://example.com [--sample 10]
       site_audit.py --selftest

Checks: robots.txt AI bots (blocked / named explicitly), llms.txt, canonical host (www vs non-www),
temporary (302/307) vs permanent redirects on sitemap URLs, soft 404s, sitemap size and lastmod,
raw-HTML text (JS-only pages), duplicate titles / meta descriptions, canonical tags pointing at
another host, multiple / out-of-<head> canonicals, templated descriptions (start with the title),
bot-challenge pages (Cloudflare, PerimeterX, DataDome, Imperva, Akamai: reported, not audited),
TLS certificate expiry, robots.txt 429/5xx (Google pauses crawling), and schema logo/image URLs
that do not resolve. Stdlib only; read-only GETs.
"""
import json, re, socket, ssl, sys, time, uuid
import urllib.error, urllib.request
from collections import Counter
from urllib.parse import urlsplit, urljoin

sys.path.insert(0, __import__("os").path.dirname(__file__))
from ai_crawl_check import AI_BOTS, TRAINING_BOTS, blocked_bots, visible_words, MIN_WORDS  # reuse, don't rewrite

UA = "Mozilla/5.0 (compatible; ai-seo-audit/1.0)"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url, follow=True):
    """-> (status, final_url, location_header, body). Response headers land in fetch.headers."""
    # ponytail: headers via a function attribute (last response only); fine single-threaded, return them if this goes concurrent
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(_NoRedirect)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    fetch.headers = {}
    try:
        with opener.open(req, timeout=20) as r:
            fetch.headers = r.headers
            return r.status, r.geturl(), r.headers.get("Location", ""), r.read(3_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        fetch.headers = e.headers
        try: body = e.read(3_000_000).decode("utf-8", "replace")  # challenge pages arrive as 403/503 bodies
        except OSError: body = ""
        return e.code, url, e.headers.get("Location", ""), body
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return 0, url, "", str(e)


def sitemap_entries(xml):
    """-> (page_urls, child_sitemaps, n_with_lastmod)."""
    locs = lambda tag: re.findall(rf"<{tag}\b[^>]*>.*?<loc>\s*([^<\s]+)\s*</loc>", xml, re.S | re.I)
    return locs("url"), locs("sitemap"), len(re.findall(r"<lastmod>", xml, re.I))


def page_meta(html):
    def first(pat):
        m = re.search(pat, html, re.I | re.S)
        return m.group(1).strip() if m else ""
    return {
        "title": first(r"<title[^>]*>(.*?)</title>"),
        "description": first(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)')
                       or first(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]+name=["\']description'),
        "canonical": first(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)')
                     or first(r'<link[^>]+href=["\']([^"\']+)["\'][^>]+rel=["\']canonical'),
    }


CHALLENGE_MARKERS = ("_cf_chl_opt", "cf-chl-", "px-captcha", "_pxappid", "captcha-delivery.com", "_incapsula_resource", "sec-if-cpt")
CHALLENGE_TITLES = ("just a moment...", "attention required! | cloudflare", "pardon our interruption", "access to this page has been denied")


def challenged(headers, html):
    """True when a WAF/bot wall served a challenge instead of the page (so nothing else about it is real)."""
    if (headers.get("cf-mitigated") or "").lower() == "challenge": return True
    low = html.lower()
    title = re.search(r"<title[^>]*>(.*?)</title>", low, re.S)
    hit = any(m in low for m in CHALLENGE_MARKERS) or (title and title.group(1).strip() in CHALLENGE_TITLES)
    return bool(hit) and visible_words(html) < 150  # real pages can embed the PX/CF script; only a near-empty page is a wall


def canonical_issues(html):
    """Multiple canonicals with different targets; canonical outside <head> (Google ignores both)."""
    out, head_end = [], re.search(r"</head\s*>|<body\b", html, re.I)
    tags = [(m.start(), m.group(0)) for m in re.finditer(r"<link\b[^>]*>", html, re.I) if re.search(r'rel=["\']?canonical', m.group(0), re.I)]
    hrefs = {h.group(1).strip() for _, t in tags if (h := re.search(r'href=["\']([^"\']+)', t, re.I))}
    if len(hrefs) > 1: out.append(f"{len(tags)} canonical tags with different targets ({', '.join(sorted(hrefs))}); Google may ignore all of them")
    if head_end and any(pos > head_end.start() for pos, _ in tags): out.append("canonical tag outside <head>; Google ignores it there")
    return out


def templated(metas):
    """Pages whose description just starts with their own title (template fill)."""
    return [u for u, m in metas.items() if m["title"] and m["description"].lower().startswith(m["title"].lower())]


def tls_finding(days_left):
    if days_left < 0: return ("HIGH", "TLS certificate has EXPIRED; browsers and crawlers refuse the site")
    if days_left <= 14: return ("HIGH", f"TLS certificate expires in {days_left:.0f} days; renew now (check auto-renew)")
    return None


def cert_days_left(host):
    """Days until the served certificate expires; -1 if verification fails because it already expired."""
    try:
        with socket.create_connection((host, 443), timeout=10) as sock, ssl.create_default_context().wrap_socket(sock, server_hostname=host) as s:
            return (ssl.cert_time_to_seconds(s.getpeercert()["notAfter"]) - time.time()) / 86400
    except ssl.SSLCertVerificationError as e:
        return -1 if "expired" in str(e).lower() else None
    except OSError:
        return None


def schema_asset_urls(html, base):
    """Logo/image URLs declared in JSON-LD blocks."""
    out = []
    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k in ("logo", "image"):
                    for item in v if isinstance(v, list) else [v]:
                        u = item.get("url") if isinstance(item, dict) else item
                        if isinstance(u, str): out.append(urljoin(base, u))
                walk(v)
        elif isinstance(node, list):
            for x in node: walk(x)
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try: walk(json.loads(block))
        except ValueError: out.append("!invalid JSON-LD block")
    return sorted(set(out))


def audit(site, sample=10):
    f = []  # (severity, message)
    add = lambda sev, msg: f.append((sev, msg))
    status, home, _, home_html = fetch(site)
    if challenged(fetch.headers, home_html):
        return [("HIGH", f"homepage {home} challenged by a bot wall (HTTP {status}), not audited; allowlist the audit UA/IP or verify in a browser, and check search/AI bots are not challenged too")]
    if status != 200:
        return [("HIGH", f"homepage returned HTTP {status} ({home_html[:120]})")]
    host = urlsplit(home).netloc
    base = f"{urlsplit(home).scheme}://{host}"
    print(f"Site resolves to {base}")
    if base.startswith("https://") and (days := cert_days_left(urlsplit(home).hostname)) is not None and (t := tls_finding(days)): add(*t)

    other = host[4:] if host.startswith("www.") else "www." + host
    s, _, loc, _ = fetch(f"{urlsplit(home).scheme}://{other}/", follow=False)
    if s in (302, 303, 307): add("HIGH", f"{other} -> {host} uses a temporary {s} redirect; make it 301")
    elif s == 200: add("HIGH", f"both {host} and {other} serve 200; pick one and 301 the other")

    code, _, _, robots = fetch(base + "/robots.txt")
    if code == 429 or 500 <= code < 600: add("HIGH", f"robots.txt returned HTTP {code}: Google treats this like 5xx and pauses crawling the site (crawling paused); serve 200 or 404")
    elif code != 200: add("MEDIUM", f"robots.txt returned HTTP {code}")
    else:
        blocked = blocked_bots(robots, base + "/")
        if search := [b for b in blocked if b not in TRAINING_BOTS]: add("HIGH", f"robots.txt blocks AI search/user bots: {', '.join(search)}")
        if training := [b for b in blocked if b in TRAINING_BOTS]: add("LOW", f"robots.txt blocks training bots {', '.join(training)}: fine if deliberate (does not block search bots)")
        named = [b for b in ("OAI-SearchBot", "GPTBot", "ClaudeBot", "PerplexityBot") if b.lower() in robots.lower()]
        if len(named) < 4: add("LOW", f"robots.txt does not name {', '.join(sorted(set(['OAI-SearchBot','GPTBot','ClaudeBot','PerplexityBot']) - set(named)))} explicitly (OpenAI recommends allowing OAI-SearchBot by name)")
        if "sitemap:" not in robots.lower(): add("LOW", "robots.txt has no Sitemap: line")
    if fetch(base + "/llms.txt")[0] != 200: add("LOW", "no /llms.txt (optional, a small AI-discovery signal)")

    rnd = f"{base}/this-page-should-not-exist-{uuid.uuid4().hex[:8]}"
    if fetch(rnd)[0] == 200: add("HIGH", "soft 404: a nonexistent URL returns HTTP 200; return a real 404")

    m = re.search(r"(?im)^sitemap:\s*(\S+)", robots or "")
    sm_url = m.group(1) if m else base + "/sitemap.xml"
    s, _, _, xml = fetch(sm_url)
    urls, children, lastmods = sitemap_entries(xml) if s == 200 else ([], [], 0)
    for child in children[:5]:
        u, _, lm = sitemap_entries(fetch(child)[3]); urls += u; lastmods += lm
    if not urls: add("HIGH", f"no sitemap URLs found at {sm_url} (HTTP {s})")
    else:
        print(f"Sitemap: {len(urls)} URLs, {lastmods} with <lastmod>")
        if lastmods < len(urls): add("LOW", f"{len(urls) - lastmods} sitemap URLs lack <lastmod>")
        wrong = [u for u in urls if urlsplit(u).netloc != host]
        if wrong: add("HIGH", f"{len(wrong)}/{len(urls)} sitemap URLs use another host (e.g. {wrong[0]}); list only {host}")

    pages = [home] + [u for u in urls if u.rstrip("/") != home.rstrip("/")][:sample]
    metas, thin, walled = {}, [], []
    for u in pages:
        s, final, loc, html = fetch(u, follow=False)
        if s in (301, 302, 303, 307, 308):
            add("HIGH" if s != 301 and s != 308 else "MEDIUM", f"sitemap URL {u} redirects ({s}) to {loc}; list the final URL")
            s, final, _, html = fetch(u)
        if challenged(fetch.headers, html): walled.append(final); continue
        if s != 200: add("HIGH", f"{u} returns HTTP {s}"); continue
        meta = metas[final] = page_meta(html)
        for msg in canonical_issues(html): add("HIGH", f"{final}: {msg}")
        if meta["canonical"] and urlsplit(urljoin(final, meta["canonical"])).netloc != host:
            add("HIGH", f"{final} canonical points to another host: {meta['canonical']}")
        if visible_words(html) < MIN_WORDS: thin.append(final)
    if walled: add("HIGH", f"{len(walled)} sampled page(s) challenged by a bot wall, not audited: {', '.join(walled[:3])}")
    if thin: add("HIGH", f"{len(thin)}/{len(metas)} pages have under {MIN_WORDS} words in raw HTML (rendering test: content likely needs JS, add SSR/prerender; not a thin-content verdict): {', '.join(thin[:3])}")
    for field in ("title", "description"):
        dup = [v for v, n in Counter(m[field] for m in metas.values() if m[field]).items() if n > 1]
        missing = sum(1 for m in metas.values() if not m[field])
        if dup: add("MEDIUM", f"duplicate {field} on several pages: {dup[0][:70]!r}")
        if missing: add("MEDIUM", f"{missing} pages have no {field}")
    tpl = templated(metas)
    if len(tpl) >= 3 and len(tpl) >= 0.3 * len(metas):
        add("MEDIUM", f"templated meta descriptions: {len(tpl)}/{len(metas)} start with the page title (e.g. {tpl[0]}); write a real summary")

    for u in schema_asset_urls(home_html, home):
        if u.startswith("!"): add("MEDIUM", "homepage has an invalid JSON-LD block")
        elif fetch(u)[0] != 200: add("MEDIUM", f"schema logo/image URL does not load: {u}")
    if "application/ld+json" not in home_html: add("MEDIUM", "no JSON-LD schema in the homepage raw HTML")
    return f


def selftest():
    xml = "<urlset><url><loc>https://a.com/</loc><lastmod>2026-01-01</lastmod></url><url><loc> https://a.com/b </loc></url></urlset>"
    assert sitemap_entries(xml) == (["https://a.com/", "https://a.com/b"], [], 1)
    idx = "<sitemapindex><sitemap><loc>https://a.com/s1.xml</loc></sitemap></sitemapindex>"
    assert sitemap_entries(idx) == ([], ["https://a.com/s1.xml"], 0)
    html = ('<title>Home</title><meta content="Desc" name="description"><link rel="canonical" href="https://www.a.com/">'
            '<script type="application/ld+json">{"@type":"Organization","logo":"/logo.png","founder":{"image":{"url":"https://a.com/f.jpg"}}}</script>')
    assert page_meta(html) == {"title": "Home", "description": "Desc", "canonical": "https://www.a.com/"}
    assert schema_asset_urls(html, "https://a.com/") == ["https://a.com/f.jpg", "https://a.com/logo.png"]
    assert schema_asset_urls('<script type="application/ld+json">{bad</script>', "https://a.com/") == ["!invalid JSON-LD block"]
    # bot challenge: header alone, or marker/title on a near-empty page; a real page embedding the PX script passes
    assert challenged({"cf-mitigated": "challenge"}, "")
    assert challenged({}, "<title>Just a moment...</title><script>window._cf_chl_opt={}</script>")
    assert challenged({}, "<html><title>Access to this page has been denied</title></html>")
    assert not challenged({}, "<script>window._pxAppId='x'</script><p>" + "word " * 200 + "</p>")
    assert not challenged({}, "<title>Home</title><p>hi</p>")
    # canonicals
    two = '<head><link rel="canonical" href="/a"><link rel="canonical" href="/b"></head><body></body>'
    assert len(canonical_issues(two)) == 1 and "different targets" in canonical_issues(two)[0]
    assert canonical_issues('<head><link rel="canonical" href="/a"><link rel=canonical href="/a"></head>') == []
    assert "outside <head>" in canonical_issues('<head></head><body><link rel="canonical" href="/a"></body>')[0]
    # templated descriptions
    ms = {"/a": {"title": "Red Shoes", "description": "Red Shoes - buy red shoes online"}, "/b": {"title": "B", "description": "Other"}}
    assert templated(ms) == ["/a"]
    # TLS
    assert tls_finding(-1)[0] == "HIGH" and "EXPIRED" in tls_finding(-1)[1]
    assert tls_finding(10)[0] == "HIGH" and tls_finding(30) is None
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest(); sys.exit()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args or not args[0].startswith(("http://", "https://")):
        sys.exit(__doc__)
    n = int(sys.argv[sys.argv.index("--sample") + 1]) if "--sample" in sys.argv else 10
    found = audit(args[0], n)
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    for sev, msg in sorted(found, key=lambda x: order[x[0]]):
        print(f"[{sev}] {msg}")
    print(f"\n{len(found)} finding(s); fix HIGH first (domain consistency, real 404s, SSR).")
    sys.exit(1 if any(s == "HIGH" for s, _ in found) else 0)
