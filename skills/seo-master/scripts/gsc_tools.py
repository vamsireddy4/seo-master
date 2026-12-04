#!/usr/bin/env python3
"""Google Search Console export analysis: striking distance, period comparison (rank + decay), cannibalization.

Usage:
  gsc_tools.py striking queries.csv [--target-ctr 0.11 | --site-curve] [--brand acme]
  gsc_tools.py stepchange daily.csv          (date,clicks: did traffic step up/down, and when?)
  gsc_tools.py aiqueries queries.csv         (classify AI-agent / chat-style / operator queries)
  gsc_tools.py compare before.csv after.csv [--key page|query] [--min-clicks 20] [--capped]
  gsc_tools.py cannibal query_page.csv [--brand acme]
  gsc_tools.py --selftest

Reads GSC UI / Looker / API CSV exports. Columns are matched loosely: query ("Top queries", "Query"),
page ("Top pages", "Page", "Landing Page"), clicks, impressions, position, ctr (optional).
--site-curve: expected CTR = this site's p75 CTR at the row's position (1-10) instead of one target.
GSC impressions are never search volume. Results are direction, not forecasts. Stdlib only.
"""
import csv, re, statistics, sys
from collections import defaultdict

ALIASES = {"query": ("top queries", "query", "queries", "keyword"), "page": ("top pages", "page", "pages", "landing page", "url", "address"),
           "clicks": ("clicks", "url clicks"), "impressions": ("impressions",), "position": ("position", "average position", "avg. position"),
           "ctr": ("ctr", "url ctr")}
DEFAULT_CURVE = [.27, .15, .10, .07, .05, .035, .025, .02, .015, .012]  # positions 1-10
AI_CLASSES = [("agent_prompt", r"search the web|browse|look up"), ("tracker", r"my location is"),
              ("reply", r"^(yes|no|ok|thanks|tell me more)\b"), ("follow_up", r"^(what|how) about"),
              ("operator", r"site:|intitle:|inurl:"), ("chat", r"^(can|could|would|should) (you|i)\b")]
POS_WEIGHT = {4: 1.0, 5: .95, 6: .90, 7: .85, 8: .80, 9: .75, 10: .70}  # 11-15 -> .55


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    return normalize(rows)


def normalize(rows):
    if not rows: return []
    cols = {}
    for c in rows[0]:
        for k, names in ALIASES.items():
            if c and c.strip().lower() in names: cols[k] = c
    out = []
    for r in rows:
        num = lambda k: float(str(r.get(cols.get(k, ""), "0") or 0).replace(",", "").rstrip("%") or 0)
        out.append({"query": (r.get(cols.get("query", ""), "") or "").strip(), "page": (r.get(cols.get("page", ""), "") or "").strip(),
                    "clicks": num("clicks"), "impressions": num("impressions"), "position": num("position")})
    return out


def norm_url(u):
    u = re.sub(r"^https?://(www\.)?", "", u.strip().lower())
    u = re.sub(r"[?#].*$", "", u)  # drops tracking params and fragments
    return u.rstrip("/")


def branded(q, brand): return bool(brand) and brand.lower() in q.lower()


def site_curve(rows):
    """Site p75 CTR per rounded position 1-10 (URLs with >=30 impr; bucket needs >=1,000 impr and >=5 URLs, else default), forced non-increasing."""
    buckets = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))
    for r in rows:
        if 0 < r["position"] < 10.5:
            u = buckets[max(1, round(r["position"]))][norm_url(r["page"]) or r["query"].lower()]
            u[0] += r["clicks"]; u[1] += r["impressions"]
    curve = []
    for pos in range(1, 11):
        urls = [c / i for c, i in buckets[pos].values() if i >= 30]
        big = sum(i for _, i in buckets[pos].values() if i >= 30) >= 1000 and len(urls) >= 5
        v = statistics.quantiles(urls, n=4, method="inclusive")[2] if big else DEFAULT_CURVE[pos - 1]
        curve.append(min(v, curve[-1]) if curve else v)  # a worse position never expects a higher CTR
    return curve


def striking(rows, target_ctr=None, brand="", curve=None):
    """Lift = impressions x (target_ctr - current_ctr) x position_weight, positions 4-15; 16-20 watchlist.
    With curve (site_curve), target = curve CTR at the row's position (11-15 use position 10)."""
    rows = [r for r in rows if r["impressions"] >= 5 and 0 < r["position"] <= 100 and not branded(r["query"], brand)]
    top = [r["clicks"] / r["impressions"] for r in rows if r["position"] <= 3]
    if target_ctr is None:
        target_ctr = statistics.median(top) if len(top) >= 20 else 0.11  # 0.11 placeholder (use 0.07 for commercial sites)
    scored, watch = [], []
    for r in rows:
        p = r["position"]
        if 15 < p <= 20: watch.append(r); continue
        if not 3.5 <= p <= 15: continue
        w = POS_WEIGHT.get(round(p), .55)
        cur = r["clicks"] / r["impressions"]
        t = curve[min(round(p), 10) - 1] if curve else target_ctr
        scored.append({**r, "lift": round(max(0.0, r["impressions"] * (t - cur) * w), 1)})
    scored.sort(key=lambda r: -r["lift"])
    return scored, watch, target_ctr


def compare(before, after, key="page", min_clicks=20, capped=False):
    """Rank classes + decay severity between two equal periods."""
    def agg(rows):
        d = defaultdict(lambda: [0.0, 0.0, 0.0])  # clicks, impressions, impression-weighted position sum
        for r in rows:
            k = norm_url(r[key]) if key == "page" else r[key].lower()
            d[k][0] += r["clicks"]; d[k][1] += r["impressions"]; d[k][2] += r["position"] * r["impressions"]
        return {k: (c, i, s / i if i else 0) for k, (c, i, s) in d.items()}
    b, a = agg(before), agg(after)
    out = []
    for k in set(b) | set(a):
        if k not in a:
            out.append({"key": k, "class": "MISSING (unknown, capped export)" if capped else "LOST", "decay": "needs_validation" if capped else "-"}); continue
        if k not in b:
            out.append({"key": k, "class": "NEW", "decay": "-"}); continue
        (c0, i0, p0), (c1, i1, p1) = b[k], a[k]
        move = p0 - p1  # positive = improved
        cls = ("BIG WIN" if move >= 3 or (p0 > 10 >= p1) else "BIG SLIP" if move <= -3 or (p0 <= 10 < p1)
               else "WIN" if move >= 1 else "SLIP" if move <= -1 else "FLAT")
        drop = (c0 - c1) / c0 if c0 else 0
        decay = "-" if c0 < min_clicks else "critical" if drop >= .6 else "high" if drop >= .4 else "warning" if drop >= .2 else "-"
        out.append({"key": k, "class": cls, "decay": decay, "clicks": f"{c0:.0f}->{c1:.0f}", "position": f"{p0:.1f}->{p1:.1f}",
                    "impressions": f"{i0:.0f}->{i1:.0f}", "lost_clicks": c0 - c1})
    out.sort(key=lambda r: -r.get("lost_clicks", 0))
    return out


def cannibal(rows, brand=""):
    """Query x page export -> TRUE / SECONDARY DRAG / DOMINANT per query (>=2 pages with >=10 impressions)."""
    by_q = defaultdict(list)
    for r in rows:
        if r["impressions"] >= 10 and r["query"] and not branded(r["query"], brand) and not re.search(r"[?&](page|sort)=", r["page"]):
            by_q[r["query"].lower()].append(r)
    out = []
    for q, rs in by_q.items():
        if len({norm_url(r["page"]) for r in rs}) < 2: continue
        tot = sum(r["impressions"] for r in rs); rs.sort(key=lambda r: -r["impressions"])
        share = rs[0]["impressions"] / tot
        if share >= .9: continue  # one page owns it
        top20 = [r for r in rs if r["position"] <= 20]
        if len(top20) >= 2 and share <= .7: cls = "TRUE"
        elif rs[0]["position"] <= 10 and any(15 <= r["position"] <= 50 for r in rs[1:]): cls = "SECONDARY DRAG"
        else: cls = "REVIEW (check intent: may be harmless)"
        out.append({"query": q, "class": cls, "impressions": tot, "pages": [(r["page"], round(r["impressions"] / tot * 100), round(r["position"], 1)) for r in rs]})
    out.sort(key=lambda r: -r["impressions"])
    return out


def stepchange(daily, window=7, min_windows=3):
    """daily = [(iso_date, clicks)]. Sum into 7-day windows, cap at 5/95 quantiles, try every split;
    best split's |median(after) - median(before)| in pooled SDs. -> (effect_sd, split_date, before_med, after_med) or None."""
    daily = sorted(daily)
    w = [(daily[i][0], sum(c for _, c in daily[i:i + window])) for i in range(0, len(daily) - window + 1, window)]
    if len(w) < 2 * min_windows: return None
    vals = [v for _, v in w]
    q = statistics.quantiles(vals, n=20, method="inclusive")
    vals = [min(max(v, q[0]), q[-1]) for v in vals]
    best = None
    for k in range(min_windows, len(vals) - min_windows + 1):
        a, b = vals[:k], vals[k:]
        pooled = (((len(a) - 1) * statistics.variance(a) + (len(b) - 1) * statistics.variance(b)) / (len(vals) - 2)) ** .5
        diff = statistics.median(b) - statistics.median(a)
        eff = abs(diff) / pooled if pooled else (float("inf") if diff else 0.0)
        if best is None or eff > best[0]: best = (eff, w[k][0], statistics.median(a), statistics.median(b))
    return best


def load_daily(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [{k.strip().lower(): v for k, v in r.items() if k} for r in csv.DictReader(f)]
    return [(r.get("date") or r.get("day"), float((r.get("clicks") or "0").replace(",", ""))) for r in rows if r.get("date") or r.get("day")]


def ai_class(q):
    """First matching class wins; 'long' = 10+ words; None = ordinary search query."""
    q = q.strip().lower()
    return next((c for c, pat in AI_CLASSES if re.search(pat, q)), "long" if len(q.split()) >= 10 else None)


def selftest():
    rows = normalize([{"Top queries": "a", "Clicks": "10", "Impressions": "1,000", "Position": "5"},
                      {"Top queries": "b", "Clicks": "50", "Impressions": "100", "Position": "4"},
                      {"Top queries": "c", "Clicks": "1", "Impressions": "300", "Position": "18"},
                      {"Top queries": "acme d", "Clicks": "0", "Impressions": "900", "Position": "6"}])
    s, w, t = striking(rows, brand="acme")
    assert t == 0.11 and s[0]["query"] == "a" and s[0]["lift"] == round(1000 * (.11 - .01) * .95, 1)
    assert [r["lift"] for r in s if r["query"] == "b"] == [0.0] and [r["query"] for r in w] == ["c"]
    before = normalize([{"Page": "https://www.x.com/a/?utm=1", "Clicks": "100", "Impressions": "1000", "Position": "4"},
                        {"Page": "https://x.com/b", "Clicks": "30", "Impressions": "500", "Position": "9"}])
    after = normalize([{"Page": "http://x.com/a", "Clicks": "35", "Impressions": "900", "Position": "8"}])
    c = {r["key"]: r for r in compare(before, after)}
    assert c["x.com/a"]["class"] == "BIG SLIP" and c["x.com/a"]["decay"] == "critical" and c["x.com/b"]["class"] == "LOST"
    assert {r["key"]: r for r in compare(before, after, capped=True)}["x.com/b"]["decay"] == "needs_validation"
    qp = normalize([{"Query": "crm", "Page": "/a", "Impressions": "60", "Position": "8"},
                    {"Query": "crm", "Page": "/b", "Impressions": "40", "Position": "12"},
                    {"Query": "erp", "Page": "/a", "Impressions": "95", "Position": "3"},
                    {"Query": "erp", "Page": "/c", "Impressions": "5", "Position": "30"}])
    k = cannibal(qp)
    assert len(k) == 1 and k[0]["query"] == "crm" and k[0]["class"] == "TRUE"
    # site curve: one bucket with enough data uses p75; the rest fall back, all forced non-increasing
    pos3 = normalize([{"Page": f"/p{i}", "Query": "q", "Clicks": str(c), "Impressions": "300", "Position": "3"} for i, c in enumerate([30, 60, 90, 120, 150])])
    cv = site_curve(pos3)
    assert len(cv) == 10 and cv[0] == .27 and cv[2] == .15 and cv[3] == .07  # p75 .40 capped to pos 2 (.15)
    good3 = normalize([{"Page": f"/p{i}", "Clicks": str(c), "Impressions": "300", "Position": "3"} for i, c in enumerate([3, 6, 9, 12, 15])])
    assert abs(site_curve(good3)[2] - .04) < 1e-9 and site_curve(good3)[3] == .04  # p75 = .04, pos 4 forced down to it
    assert site_curve(good3[:4])[2] == .10  # 4 URLs (< 5): default
    s2, _, _ = striking(rows, brand="acme", curve=DEFAULT_CURVE)
    assert [r["lift"] for r in s2 if r["query"] == "a"] == [round(1000 * (.05 - .01) * .95, 1)]
    # step change: flat ~100/day for 6 weeks, then ~150/day for 6 weeks
    days = [(f"2026-{1 + d // 28:02d}-{1 + d % 28:02d}", 100 + (50 if d >= 42 else 0) + (d % 3)) for d in range(84)]
    eff, when, b, a = stepchange(days)
    assert eff >= 2 and when == days[42][0] and a - b > 300, (eff, when)
    flat = [(f"2026-{1 + d // 28:02d}-{1 + d % 28:02d}", 100 + (d * 7) % 13) for d in range(84)]
    assert stepchange(flat)[0] < 2 and stepchange(days[:30]) is None
    # AI-style queries: first match wins
    assert ai_class("Search the web for site:x.com") == "agent_prompt" and ai_class("site:x.com crm") == "operator"
    assert ai_class("my location is Austin, best pizza") == "tracker" and ai_class("thanks") == "reply" and ai_class("thanksgiving recipes") is None
    assert ai_class("how about cheaper ones") == "follow_up" and ai_class("can you compare hubspot and salesforce") == "chat"
    assert ai_class("best crm for a small plumbing business with two vans and no office") == "long" and ai_class("best crm") is None
    print("selftest ok")


def main(a):
    opt = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    cmd = a[0]
    if cmd == "striking":
        tc = opt("--target-ctr"); rows = load(a[1]); cv = site_curve(rows) if "--site-curve" in a else None
        s, w, t = striking(rows, float(tc) if tc else None, opt("--brand", ""), cv)
        print(("Expected CTR by position 1-10 (site p75): " + " ".join(f"{x:.1%}" for x in cv)) if cv else f"Target CTR used: {t:.1%}")
        print(f"| Query | Page | Pos | Impr | CTR | Lift (clicks) |\n|---|---|---|---|---|---|")
        for r in s[:30]:
            print(f"| {r['query']} | {r['page']} | {r['position']:.1f} | {r['impressions']:.0f} | {r['clicks'] / r['impressions']:.1%} | {r['lift']} |")
        by_page = defaultdict(float)
        for r in s: by_page[r["page"] or "(no page column)"] += r["lift"]
        print("\nTop pages by summed lift: " + "; ".join(f"{p} {v:.0f}" for p, v in sorted(by_page.items(), key=lambda x: -x[1])[:10]))
        print(f"Watchlist (positions 16-20): {len(w)} rows")
    elif cmd == "compare":
        rs = compare(load(a[1]), load(a[2]), opt("--key", "page"), int(opt("--min-clicks", 20)), "--capped" in a)
        print("| Key | Class | Decay | Clicks | Position | Impressions |\n|---|---|---|---|---|---|")
        for r in rs[:50]:
            print(f"| {r['key']} | {r['class']} | {r['decay']} | {r.get('clicks', '-')} | {r.get('position', '-')} | {r.get('impressions', '-')} |")
    elif cmd == "stepchange":
        r = stepchange(load_daily(a[1]))
        if not r: sys.exit("need at least 6 full 7-day windows (42+ days) of date,clicks")
        eff, when, b, af = r
        print(f"Best split: week starting {when}; weekly clicks median {b:.0f} -> {af:.0f} ({eff:.1f} pooled SD)")
        print("STEP CHANGE: check deploys, migrations, core updates around that week" if eff >= 2 else "No clear step change (< 2 SD): treat as noise/trend")
    elif cmd == "aiqueries":
        rows, agg = load(a[1]), defaultdict(lambda: [0, 0.0, 0.0, []])
        for r in rows:
            g = agg[ai_class(r["query"]) or "search"]; g[0] += 1; g[1] += r["clicks"]; g[2] += r["impressions"]; g[3].append(r["query"])
        print("| Class | Queries | Clicks | Impressions | Examples |\n|---|---|---|---|---|")
        for c, (n, cl, im, ex) in sorted(agg.items(), key=lambda x: -x[1][2]):
            print(f"| {c} | {n} ({n / len(rows):.0%}) | {cl:.0f} | {im:.0f} | {'; '.join(ex[:3])[:90]} |")
    elif cmd == "cannibal":
        for r in cannibal(load(a[1]), opt("--brand", ""))[:40]:
            print(f"{r['class']:<40} {r['query']}  ({r['impressions']:.0f} impr): " + "; ".join(f"{p} {s}% pos {pos}" for p, s, pos in r["pages"]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest()
    elif len(sys.argv) >= 3: main(sys.argv[1:])
    else: sys.exit(__doc__)
