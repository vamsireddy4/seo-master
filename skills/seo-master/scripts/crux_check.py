#!/usr/bin/env python3
"""Core Web Vitals field data (Chrome UX Report) for a URL, with a trend.

Usage: crux_check.py URL [--key KEY]      (or set CRUX_API_KEY)
       crux_check.py --selftest

Queries the CrUX API for phone users: the URL first, the origin if the URL has too little
traffic (404), and says "no field data" if neither has any (then use lab data / RUM).
Prints p75 and the good / needs-improvement / poor split for LCP, INP and CLS, LCP subparts
when present, and a trend from the History API: weeks with null/NaN are dropped, at least
8 weeks are needed, mean of the first 4 vs the last 4, within +-5% = stable.
Exit 1 if any p75 is not "good". Stdlib only; a free API key from Google Cloud is required.
"""
import json
import math
import os
import sys
import urllib.error
import urllib.request
from urllib.parse import urlsplit

API = "https://chromeuxreport.googleapis.com/v1/records:"
METRICS = {"largest_contentful_paint": ("LCP", 2500, 4000, "ms"),
           "interaction_to_next_paint": ("INP", 200, 500, "ms"),
           "cumulative_layout_shift": ("CLS", 0.1, 0.25, "")}
SUBPARTS = ["largest_contentful_paint_image_time_to_first_byte", "largest_contentful_paint_image_resource_load_delay",
            "largest_contentful_paint_image_resource_load_duration", "largest_contentful_paint_image_element_render_delay"]
FORM_FACTOR = "PHONE"  # ponytail: phone only (Google indexes mobile-first), add a flag if desktop is needed


def query(method, key, body):
    """Return parsed JSON, or None on 404 (not enough traffic)."""
    req = urllib.request.Request(API + method + "?key=" + key, json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise SystemExit(f"CrUX API HTTP {e.code}: {e.read()[:300].decode('utf-8', 'replace')}")


def num(v):
    """CrUX sends CLS p75 as a string and history gaps as null or "NaN"."""
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(f) else f


def rating(name, p75):
    _, good, poor, _ = METRICS[name]
    return "good" if p75 <= good else "poor" if p75 > poor else "needs improvement"


def summarize(record):
    rows = []
    m = record["record"]["metrics"]
    for name, (label, _, _, unit) in METRICS.items():
        if name not in m: continue
        p75 = num(m[name]["percentiles"]["p75"])
        split = [num(b.get("density")) or 0 for b in m[name]["histogram"]]
        rows.append((label, p75, unit, rating(name, p75), split))
    subs = {s.replace("largest_contentful_paint_image_", ""): num(m[s]["percentiles"]["p75"]) for s in SUBPARTS if s in m}
    return rows, subs


def trend(p75s):
    vals = [v for v in map(num, p75s) if v is not None]
    if len(vals) < 8: return "not enough history"
    first, last = sum(vals[:4]) / 4, sum(vals[-4:]) / 4
    change = (last - first) / first if first else 0
    word = "stable" if abs(change) <= 0.05 else "worse" if change > 0 else "better"  # lower is better for all three
    return f"{word} ({change:+.0%})"


def main(url, key):
    origin = "{0.scheme}://{0.netloc}".format(urlsplit(url))
    for scope, body in (("URL", {"url": url}), ("origin", {"origin": origin})):
        body["formFactor"] = FORM_FACTOR
        rec = query("queryRecord", key, body)
        if rec: break
    else:
        print(f"{url}: no field data in CrUX (too little Chrome traffic). Use lab data (PSI/Lighthouse) or RUM.")
        return 0
    hist = query("queryHistoryRecord", key, dict(body, metrics=list(METRICS)))
    hm = hist["record"]["metrics"] if hist else {}
    rows, subs = summarize(rec)
    print(f"CrUX {FORM_FACTOR.lower()} field data, {scope} level ({body.get('url') or body.get('origin')})")
    for label, p75, unit, verdict, split in rows:
        name = next(k for k, v in METRICS.items() if v[0] == label)
        t = trend(hm[name]["percentilesTimeseries"]["p75s"]) if name in hm else "no history"
        print(f"  {label:4} p75 {p75:g}{unit:3} {verdict:18} good/NI/poor {'/'.join(f'{d:.0%}' for d in split)}  trend: {t}")
    if subs:
        print("  LCP subparts p75: " + ", ".join(f"{k} {v:g}ms" for k, v in subs.items() if v is not None))
    return 1 if any(r[3] != "good" for r in rows) else 0


def selftest():
    h = lambda a, b, c: [{"start": 0, "density": a}, {"start": 1, "density": b}, {"start": 2, "density": c}]
    rec = {"record": {"metrics": {
        "largest_contentful_paint": {"histogram": h(0.7, 0.2, 0.1), "percentiles": {"p75": 2600}},
        "interaction_to_next_paint": {"histogram": h(0.9, 0.08, 0.02), "percentiles": {"p75": 150}},
        "cumulative_layout_shift": {"histogram": h(0.6, 0.1, 0.3), "percentiles": {"p75": "0.30"}},
        "largest_contentful_paint_image_time_to_first_byte": {"percentiles": {"p75": 800}}}}}
    rows, subs = summarize(rec)
    assert [(r[0], r[1], r[3]) for r in rows] == [("LCP", 2600, "needs improvement"), ("INP", 150, "good"), ("CLS", 0.3, "poor")]
    assert rows[2][4] == [0.6, 0.1, 0.3] and subs == {"time_to_first_byte": 800}
    assert rating("cumulative_layout_shift", num("0.10")) == "good" and rating("interaction_to_next_paint", 501) == "poor"
    assert trend([100] * 7 + [None, "NaN"]) == "not enough history"
    assert trend([None, 100, 100, 100, 100, "NaN", 120, 120, 120, 120]) == "worse (+20%)"
    assert trend([100, 100, 100, 100, 90, 90, 90, 90]) == "better (-10%)"
    assert trend(["0.10", "0.10", "0.10", "0.10", "0.104", "0.104", "0.104", "0.104"]).startswith("stable")
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        selftest()
    elif a and not a[0].startswith("-"):
        key = a[a.index("--key") + 1] if "--key" in a else os.environ.get("CRUX_API_KEY")
        if not key: sys.exit("need --key KEY or CRUX_API_KEY (free key: Google Cloud console, enable Chrome UX Report API)")
        sys.exit(main(a[0], key))
    else:
        sys.exit(__doc__)
