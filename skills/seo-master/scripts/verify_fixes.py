#!/usr/bin/env python3
"""
verify_fixes.py — Closed-loop live verifier for seo-master fixes.json (v2).

Usage:
  python3 verify_fixes.py .audit/fixes.json
  python3 verify_fixes.py .audit/fixes.json --base-url https://preview.example.pages.dev
  python3 verify_fixes.py --selftest

Stdlib only. Runs every task's live_verify block against production
(or --base-url), writes .audit/verify_results.json, exits 1 if any
check fails so CI can gate on it, 2 on usage errors.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

DEFAULT_UA = "Mozilla/5.0 (compatible; SEOMasterVerifier/1.0)"
AI_BOTS = ["GPTBot", "OAI-SearchBot", "PerplexityBot", "ClaudeBot", "Google-Extended"]


def bot_ua(name):
    return "Mozilla/5.0 (compatible; %s/1.0)" % name


SELECTOR_RE = re.compile(
    r"^(?P<tag>[A-Za-z][A-Za-z0-9]*)(?:\[(?P<attr>[A-Za-z-]+)=[\"'](?P<val>[^\"']+)[\"']\])?$"
)


class _MatchCollector(HTMLParser):
    """Collects text of elements matching tag (+ optional attr=value)."""

    def __init__(self, tag, attr=None, val=None):
        super().__init__()
        self.wanted_tag = tag.lower()
        self.wanted_attr = attr
        self.wanted_val = val
        self.depth = 0
        self.found = False
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        if self.depth > 0:
            self.depth += 1
            return
        if tag.lower() != self.wanted_tag:
            return
        if self.wanted_attr is not None and dict(attrs).get(self.wanted_attr) != self.wanted_val:
            return
        self.found = True
        self.depth = 1

    def handle_endtag(self, tag):
        if self.depth > 0:
            self.depth -= 1

    def handle_data(self, data):
        if self.depth > 0:
            self.chunks.append(data)


def parse_selector(selector):
    m = SELECTOR_RE.match(selector.strip())
    if not m:
        raise ValueError("unsupported selector (use 'tag' or 'tag[attr=\"v\"]'): " + selector)
    return m.group("tag"), m.group("attr"), m.group("val")


def squish(s):
    return "".join(s.split())


def rewrite_url(original_url, base_url):
    if not base_url:
        return original_url
    orig = urllib.parse.urlparse(original_url)
    base = urllib.parse.urlparse(base_url)
    return urllib.parse.urlunparse(
        (base.scheme, base.netloc, orig.path, orig.params, orig.query, orig.fragment)
    )


def fetch(url, user_agent, timeout):
    """Return (status, headers, body). Raises RuntimeError on network failure."""
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read(2_000_000)
            return r.status, dict(r.headers.items()), raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace")
        except Exception:
            body = ""
        return e.code, dict(e.headers.items()), body
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise RuntimeError("request failed (%s): %s" % (user_agent, e))


def check_response(status, headers, body, rules):
    failures = []
    expected = rules.get("expected_status")
    if expected is not None and status != int(expected):
        failures.append("status %s != expected %s" % (status, expected))

    absent = rules.get("header_absent")
    if absent:
        names = [absent] if isinstance(absent, str) else list(absent)
        lower = {k.lower(): v for k, v in headers.items()}
        for h in names:
            if h and h.lower() in lower:
                failures.append("forbidden header present: %s=%s" % (h, lower[h.lower()]))

    selector = rules.get("selector")
    contains = rules.get("contains")
    if selector:
        try:
            tag, attr, val = parse_selector(selector)
        except ValueError as e:
            return [str(e)]
        col = _MatchCollector(tag, attr, val)
        try:
            col.feed(body)
        except Exception as e:
            return ["HTML parse failed for %s: %s" % (selector, e)]
        if not col.found:
            failures.append("selector not found: " + selector)
        elif contains and squish(contains) not in squish("".join(col.chunks)):
            failures.append("selector '%s' missing expected substring" % selector)
    elif contains:
        if squish(contains) not in squish(body):
            failures.append("response body missing expected substring")
    return failures


def user_agents_for(rules, url):
    """Return [(short_name, full_ua)]. Probes all AI bots for bot checks."""
    explicit = rules.get("user_agents")
    if explicit:
        names = [explicit] if isinstance(explicit, str) else list(explicit)
        return [(n, bot_ua(n) if n in AI_BOTS else n) for n in names]
    path = urllib.parse.urlparse(url).path
    if rules.get("probe_bots") is True or path.rstrip("/").endswith("/robots.txt"):
        return [(n, bot_ua(n)) for n in AI_BOTS]
    return [("default", DEFAULT_UA)]


def verify_task(task, base_url, timeout):
    task_id = task.get("id", "UNKNOWN")
    rules = task.get("live_verify") or {}
    if not rules:
        return {"id": task_id, "status": "SKIP", "reasons": ["no live_verify block"]}
    url = rewrite_url(task.get("url", ""), base_url)
    if not url:
        return {"id": task_id, "status": "FAIL", "reasons": ["task has no url"]}
    uas = user_agents_for(rules, url)
    failures = []
    for short, full in uas:
        try:
            status, headers, body = fetch(url, full, timeout)
        except RuntimeError as e:
            failures.append(str(e))
            continue
        for err in check_response(status, headers, body, rules):
            failures.append("[%s] %s" % (short, err) if len(uas) > 1 else err)
    return {"id": task_id, "url": url, "status": "PASS" if not failures else "FAIL",
            "reasons": failures}


def load_tasks(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        tasks = data.get("tasks", [])
        return tasks if isinstance(tasks, list) else []
    return []


def selftest():
    import tempfile

    assert rewrite_url("https://a.com/x?q=1", None) == "https://a.com/x?q=1"
    assert rewrite_url("https://a.com/x?q=1", "https://prev.pages.dev") == "https://prev.pages.dev/x?q=1"
    assert squish('"@type": "Organization"') == '"@type":"Organization"'

    assert parse_selector("script[type='application/ld+json']") == ("script", "type", "application/ld+json")
    try:
        parse_selector("div > p")
        raise AssertionError("should reject combinators")
    except ValueError:
        pass

    col = _MatchCollector("script", "type", "application/ld+json")
    col.feed('<script type="application/ld+json">{"@type": "Organization"}</script>')
    assert col.found and '"@type"' in "".join(col.chunks)

    # Pure response-logic checks (no network)
    assert check_response(403, {}, "", {"expected_status": 200}) != []
    assert check_response(200, {"cf-mitigated": "challenge"}, "",
                           {"header_absent": "cf-mitigated"}) != []
    assert check_response(200, {}, "hello", {"contains": "hello"}) == []

    # End-to-end through fetch() using file:// fixtures (no sockets needed)
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "index.html"
        page.write_text('<script type="application/ld+json">{"@type": "Organization"}</script>',
                        encoding="utf-8")
        robots = Path(d) / "robots.txt"
        robots.write_text("User-agent: GPTBot\nAllow: /\n", encoding="utf-8")
        ok = {"id": "T1", "url": page.as_uri(),
              "live_verify": {"selector": "script[type='application/ld+json']",
                              "contains": '"@type":"Organization"'}}
        assert verify_task(ok, None, 5)["status"] == "PASS"
        bad = {"id": "T2", "url": page.as_uri(), "live_verify": {"selector": "h1"}}
        assert verify_task(bad, None, 5)["status"] == "FAIL"
        bots = {"id": "T3", "url": robots.as_uri(),
                "live_verify": {"contains": "User-agent: GPTBot"}}
        r = verify_task(bots, None, 5)
        assert r["status"] == "PASS", r  # robots.txt URL auto-probes all 5 bot UAs
    print("selftest ok")


def main():
    parser = argparse.ArgumentParser(description="Verify seo-master fixes.json against live URLs.")
    parser.add_argument("fixes_file", nargs="?", default=".audit/fixes.json")
    parser.add_argument("--base-url", default=None, help="Override domain (e.g. preview URL)")
    parser.add_argument("--timeout", type=int, default=15)
    parser.add_argument("--out", default=".audit/verify_results.json")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()

    if args.selftest:
        selftest()
        return 0

    path = Path(args.fixes_file)
    if not path.exists():
        print("Error: %s not found." % path, file=sys.stderr)
        return 2

    results, failed = [], 0
    for task in load_tasks(path):
        res = verify_task(task if isinstance(task, dict) else {}, args.base_url, args.timeout)
        results.append(res)
        print("%s %s (%s)" % (res["status"], res["id"], res.get("url", "-")))
        for reason in res["reasons"]:
            print("   - " + reason)
        if res["status"] == "FAIL":
            failed += 1

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"results": results, "failed": failed}, indent=2), encoding="utf-8")
    print("Summary: %d/%d passed. Saved to %s" % (len(results) - failed, len(results), out))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
