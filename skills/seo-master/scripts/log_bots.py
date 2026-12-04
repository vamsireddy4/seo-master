#!/usr/bin/env python3
"""Who crawls the site, and does it work for them? Search and AI bots from an access log.

Usage: log_bots.py access.log [--sitemap URLs.txt] [--verify-dns]
       log_bots.py --selftest

Reads combined / nginx default log lines. Groups bots as search (Googlebot, Bingbot, Applebot),
AI-search, user-fetch (ChatGPT-User etc.), training, other. Per bot: hits, status mix,
crawl waste % (parameter URLs + 3xx + 4xx) and a verdict:
  BLOCKED >= 50% 401/403 (WAF / bot challenge), THROTTLED >= 10% 429, SERVER ERROR >= 5% 5xx,
  else HEALTHY; known bots absent from the log are NOT OBSERVED.
--sitemap: one URL per line; lists sitemap URLs no search/AI bot ever requested.
--verify-dns: reverse + forward DNS for Googlebot/Bingbot IPs (spoofed UAs are common).
IPs are printed masked to /24. Stdlib only.
"""
import collections
import os
import re
import socket
import sys
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ai_crawl_check import AI_BOTS, TRAINING_BOTS  # one bot list for the whole skill

LINE = re.compile(r'^(\S+) \S+ \S+ \[[^\]]*\] "(?:\S+) (\S+)[^"]*" (\d{3}) \S+(?: "[^"]*" "([^"]*)")?')
SEARCH = ["Googlebot", "Bingbot", "Applebot"]
UA_TOKENS = [b for b in AI_BOTS if b not in ("Google-Extended", "Applebot-Extended")]  # robots.txt tokens, never sent as a UA
DNS_SUFFIX = {"Googlebot": (".googlebot.com", ".google.com"), "Bingbot": (".search.msn.com",)}


def group(bot):
    if bot in SEARCH: return "search"
    if bot in TRAINING_BOTS: return "training"
    return "user-fetch" if bot.endswith("-User") else "AI-search"


def classify(ua):
    low = ua.lower()
    for bot in sorted(SEARCH + UA_TOKENS, key=len, reverse=True):
        if bot.lower() in low: return bot
    m = re.search(r"([\w.-]*(?:bot|crawler|spider)[\w.-]*)", ua, re.I)
    return ("other:" + m.group(1)) if m else None


def mask(ip):
    return ".".join(ip.split(".")[:3]) + ".0/24" if ip.count(".") == 3 else ip.rsplit(":", 1)[0] + ":*"


def verdict(st):
    n = sum(st.values())
    share = lambda f: sum(c for s, c in st.items() if f(s)) / n
    if share(lambda s: s in (401, 403)) >= 0.5: return "BLOCKED"
    if share(lambda s: s == 429) >= 0.10: return "THROTTLED"
    if share(lambda s: s >= 500) >= 0.05: return "SERVER ERROR"
    return "HEALTHY"


def verify(bot, ip, rev=socket.gethostbyaddr, fwd=socket.gethostbyname_ex):
    try:
        host = rev(ip)[0]
        return host.endswith(DNS_SUFFIX[bot]) and ip in fwd(host)[2]
    except OSError:
        return False


def analyse(lines):
    stats = collections.defaultdict(collections.Counter)
    waste, ips, paths = collections.Counter(), collections.defaultdict(set), set()
    for line in lines:
        m = LINE.match(line)
        if not m or not m.group(4): continue
        ip, path, status, ua = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        bot = classify(ua)
        if not bot: continue
        stats[bot][status] += 1
        waste[bot] += "?" in path or 300 <= status < 500
        ips[bot].add(ip)
        if not bot.startswith("other:"): paths.add(urlsplit(path).path or "/")
    return stats, waste, ips, paths


def report(stats, waste, ips, paths, sitemap=None, dns=False):
    out = []
    for bot in SEARCH + UA_TOKENS + sorted(b for b in stats if b.startswith("other:")):
        g = "other" if bot.startswith("other:") else group(bot)
        st = stats.get(bot)
        if not st:
            out.append(f"{g:10} {bot:18} NOT OBSERVED"); continue
        n = sum(st.values())
        mix = " ".join(f"{s}:{c}" for s, c in sorted(st.items()))
        line = f"{g:10} {bot:18} {verdict(st):12} hits {n:<6} waste {waste[bot] / n:.0%}  [{mix}]"
        if dns and bot in DNS_SUFFIX:
            fake = sorted({mask(ip) for ip in ips[bot] if not verify(bot, ip)})
            line += f"  DNS: spoofed from {', '.join(fake[:5])}" if fake else "  DNS: all verified"
        out.append(line)
    if sitemap is not None:
        missed = [u for u in sitemap if (urlsplit(u).path or "/") not in paths]
        out.append(f"sitemap URLs never requested by a search/AI bot: {len(missed)} of {len(sitemap)}")
        out += ["  " + u for u in missed[:20]]
    return out


def selftest():
    L = lambda ip, path, st, ua: f'{ip} - - [01/Dec/2026:10:00:00 +0000] "GET {path} HTTP/1.1" {st} 512 "-" "{ua}"'
    G = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
    lines = [L("66.249.66.1", "/", 200, G), L("66.249.66.1", "/a?sort=x", 200, G), L("66.249.66.2", "/old", 301, G),
             L("1.2.3.4", "/", 403, "Mozilla/5.0 GPTBot/1.1"), L("1.2.3.4", "/b", 403, "Mozilla/5.0 GPTBot/1.1"),
             L("5.6.7.8", "/", 429, "OAI-SearchBot/1.0"), L("5.6.7.8", "/", 200, "OAI-SearchBot/1.0"),
             L("9.9.9.9", "/", 500, "Mozilla/5.0 (compatible; ChatGPT-User/1.0)"), L("9.9.9.9", "/", 200, "AhrefsBot/7.0"),
             L("8.8.8.8", "/", 200, "Mozilla/5.0 (Macintosh) Safari/605"), "garbage line"]
    stats, waste, ips, paths = analyse(lines)
    assert set(stats) == {"Googlebot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "other:AhrefsBot"}
    assert verdict(stats["GPTBot"]) == "BLOCKED" and verdict(stats["OAI-SearchBot"]) == "THROTTLED"
    assert verdict(stats["ChatGPT-User"]) == "SERVER ERROR" and verdict(stats["Googlebot"]) == "HEALTHY"
    assert waste["Googlebot"] == 2 and paths == {"/", "/a", "/old", "/b"}
    assert [group(b) for b in ("Bingbot", "GPTBot", "OAI-SearchBot", "Claude-User")] == ["search", "training", "AI-search", "user-fetch"]
    assert classify("Applebot/0.1") == "Applebot" and classify("Claude-SearchBot") == "Claude-SearchBot"
    assert mask("66.249.66.1") == "66.249.66.0/24"
    rep = report(stats, waste, ips, paths, ["https://x.com/", "https://x.com/never"])
    assert any("Bingbot" in r and "NOT OBSERVED" in r for r in rep) and rep[-1] == "  https://x.com/never"
    assert not any("66.249.66.1" in r or "1.2.3.4" in r for r in rep)  # IPs never printed raw
    rev = lambda ip: ("crawl-66-249-66-1.googlebot.com" if ip == "66.249.66.1" else "evil.example.com", [], [ip])
    fwd = lambda host: (host, [], ["66.249.66.1"])
    assert verify("Googlebot", "66.249.66.1", rev, fwd) and not verify("Googlebot", "1.2.3.4", rev, fwd)
    print("selftest ok")


def main(argv):
    with open(argv[0], encoding="utf-8", errors="replace") as f:
        res = analyse(f)
    sm = None
    if "--sitemap" in argv:
        sm = [u.strip() for u in open(argv[argv.index("--sitemap") + 1]) if u.strip()]
    rep = report(*res, sitemap=sm, dns="--verify-dns" in argv)
    print("\n".join(rep))
    return 1 if any(v in r for r in rep for v in ("BLOCKED", "THROTTLED", "SERVER ERROR")) else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) > 1:
        sys.exit(main(sys.argv[1:]))
    else:
        sys.exit(__doc__)
