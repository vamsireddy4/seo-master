#!/usr/bin/env python3
"""Google Search Console export analysis: striking distance, period comparison (rank + decay), cannibalization.

Usage:
  gsc_tools.py striking queries.csv [--target-ctr 0.11] [--brand acme]
  gsc_tools.py compare before.csv after.csv [--key page|query] [--min-clicks 20] [--capped]
  gsc_tools.py cannibal query_page.csv [--brand acme]
  gsc_tools.py --selftest

Reads GSC UI / Looker / API CSV exports. Columns are matched loosely: query ("Top queries", "Query"),
page ("Top pages", "Page", "Landing Page"), clicks, impressions, position, ctr (optional).
GSC impressions are never search volume. Results are direction, not forecasts. Stdlib only.
"""
import csv, re, statistics, sys
from collections import defaultdict

ALIASES = {"query": ("top queries", "query", "queries", "keyword"), "page": ("top pages", "page", "pages", "landing page", "url", "address"),
           "clicks": ("clicks", "url clicks"), "impressions": ("impressions",), "position": ("position", "average position", "avg. position"),
           "ctr": ("ctr", "url ctr")}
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


def striking(rows, target_ctr=None, brand=""):
    """Lift = impressions x (target_ctr - current_ctr) x position_weight, positions 4-15; 16-20 watchlist."""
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
        scored.append({**r, "lift": round(max(0.0, r["impressions"] * (target_ctr - cur) * w), 1)})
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
    print("selftest ok")


def main(a):
    opt = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    cmd = a[0]
    if cmd == "striking":
        tc = opt("--target-ctr"); s, w, t = striking(load(a[1]), float(tc) if tc else None, opt("--brand", ""))
        print(f"Target CTR used: {t:.1%}\n| Query | Page | Pos | Impr | CTR | Lift (clicks) |\n|---|---|---|---|---|---|")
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
    elif cmd == "cannibal":
        for r in cannibal(load(a[1]), opt("--brand", ""))[:40]:
            print(f"{r['class']:<40} {r['query']}  ({r['impressions']:.0f} impr): " + "; ".join(f"{p} {s}% pos {pos}" for p, s, pos in r["pages"]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest()
    elif len(sys.argv) >= 3: main(sys.argv[1:])
    else: sys.exit(__doc__)
