#!/usr/bin/env python3
"""Turn an audit checklist into the 0.0-10.0 Executive Scorecard.

Usage: score.py checks.csv
       score.py --selftest

checks.csv columns: pillar,check,severity,status[,evidence]
  pillar   technical | onpage | authority | aeo | geo
  severity critical | high | medium | low
  status   pass | partial | fail | na      (na = not measured: excluded, never scored as a fail)

Pillar score = 10 x sum(weight x result) / sum(weight of measured checks), result pass=1 partial=0.5 fail=0.
Composite = pillar-weighted mean over measured pillars. Any failed critical check caps the composite at 4.0.
A pillar with < 50% of its checklist weight measured is "provisional"; an unmeasured pillar is "not measured".
Stdlib only.
"""
import csv, sys

PILLARS = {"technical": ("Technical SEO", 0.25), "onpage": ("On-Page & Content", 0.25),
           "authority": ("Backlinks & Authority", 0.20), "aeo": ("AEO Readiness", 0.15),
           "geo": ("GEO Citability", 0.15)}
SEV = {"critical": 4, "high": 3, "medium": 2, "low": 1}
RESULT = {"pass": 1.0, "partial": 0.5, "fail": 0.0}
CAP = 4.0  # ponytail: flat cap for any critical blocker; a graded cap per blocker type if users find it too blunt


def score(rows):
    agg = {p: [0.0, 0.0, 0.0] for p in PILLARS}  # earned, measured weight, total weight
    blockers = []
    for r in rows:
        p, sev, st = r["pillar"].strip().lower(), r["severity"].strip().lower(), r["status"].strip().lower()
        if p not in PILLARS or sev not in SEV or st not in (*RESULT, "na"):
            raise ValueError(f"bad row: {r}")
        w = SEV[sev]
        agg[p][2] += w
        if st == "na":
            continue
        agg[p][0] += w * RESULT[st]; agg[p][1] += w
        if sev == "critical" and st == "fail":
            blockers.append(r["check"].strip())
    out, num, den = {}, 0.0, 0.0
    for p, (earned, measured, total) in agg.items():
        if not measured:
            out[p] = (None, "not measured"); continue
        s = round(10 * earned / measured, 1)
        out[p] = (s, "provisional" if measured / total < 0.5 else "measured")
        num += s * PILLARS[p][1]; den += PILLARS[p][1]
    comp = round(num / den, 1) if den else None
    if comp is not None and blockers:
        comp = min(comp, CAP)
    coverage = round(100 * sum(a[1] for a in agg.values()) / max(1, sum(a[2] for a in agg.values())))
    return comp, out, blockers, coverage


def report(comp, out, blockers, coverage):
    lines = ["| Pillar | Weight | Score /10 | Basis |", "|---|---|---|---|"]
    for p, (name, w) in PILLARS.items():
        s, basis = out[p]
        lines.append(f"| {name} | {int(w*100)}% | {'-' if s is None else s} | {basis} |")
    conf = "high" if coverage >= 80 else "medium" if coverage >= 50 else "low"
    lines.append(f"| **Composite** | | **{'-' if comp is None else comp}** | coverage {coverage}%, confidence {conf} |")
    if blockers:
        lines.append(f"\nComposite capped at {CAP}: critical blocker(s): {'; '.join(blockers)}")
    if any(b != "measured" for _, b in out.values()):
        lines.append("Unmeasured pillars are excluded and re-weighted, not scored as zero.")
    return "\n".join(lines)


def selftest():
    row = lambda p, s, st, c="x": {"pillar": p, "check": c, "severity": s, "status": st}
    comp, out, bl, cov = score([row("technical", "high", "pass"), row("technical", "low", "fail"),
                                row("geo", "medium", "partial"), row("aeo", "low", "na")])
    assert out["technical"] == (7.5, "measured") and out["geo"] == (5.0, "measured")
    assert out["aeo"] == (None, "not measured") and out["authority"] == (None, "not measured")
    assert comp == round((7.5 * .25 + 5.0 * .15) / .40, 1) and not bl and cov == 86
    comp, _, bl, _ = score([row("technical", "critical", "fail", "noindex on home"), row("onpage", "low", "pass")])
    assert comp == 4.0 and bl == ["noindex on home"]  # uncapped would be 5.0
    assert score([row("onpage", "high", "pass")] * 3)[0] == 10.0
    try: score([row("seo", "high", "pass")]); raise AssertionError
    except ValueError: pass
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) == 2:
        with open(sys.argv[1], newline="") as f:
            print(report(*score(list(csv.DictReader(f)))))
    else:
        sys.exit(__doc__)
