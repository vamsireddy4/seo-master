#!/usr/bin/env python3
"""
score.py — Deterministic SEO / AEO / GEO scorer for skills/seo-master.

Reads checks.csv, computes weighted 0-10 pillar scores + composite score,
tracks measurement/verification coverage, and applies scoped 4.0 critical-fail caps.

Usage: score.py checks.csv [--out scores.json]
       score.py --selftest
"""

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

STATUS_SCORE = {
    "pass": 1.0,
    "warn": 0.5,
    "fail": 0.0,
}

SEVERITY_WEIGHT = {
    "critical": 3.0,
    "high": 2.0,
    "medium": 1.0,
    "low": 0.5,
}

CATEGORY_WEIGHTS = {
    "SEO": {
        "crawl": 0.25,
        "arch": 0.15,
        "onpage": 0.20,
        "eeat": 0.20,
        "cwv": 0.10,
        "schema": 0.10,
    },
    "AEO": {
        "extract": 0.45,
        "schema": 0.25,
        "onpage": 0.20,
        "cwv": 0.10,
    },
    "GEO": {
        "bots": 0.20,
        "entity": 0.25,
        "offsite": 0.25,
        "visibility": 0.30,
    },
}

COMPOSITE_WEIGHTS = {
    "SEO": 0.45,
    "AEO": 0.25,
    "GEO": 0.30,
}

CRITICAL_CAP = 4.0
FALLBACK_CATEGORY_WEIGHT = 0.10


def load_checks(csv_path: Path) -> list[dict]:
    if not csv_path.exists():
        sys.exit(f"Error: {csv_path} not found.")
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [{k.strip(): (v or "").strip() for k, v in row.items()} for row in reader]


def score_pillar(pillar: str, rows: list[dict]) -> dict:
    total_checks = len(rows)
    measured_rows = [r for r in rows if r.get("status", "").lower() in STATUS_SCORE]
    verified_rows = [
        r for r in measured_rows if r.get("confidence", "").lower() == "verified"
    ]

    coverage_pct = round((len(measured_rows) / total_checks) * 100, 1) if total_checks else 0.0
    verified_pct = round((len(verified_rows) / total_checks) * 100, 1) if total_checks else 0.0

    # Group measured rows by category
    by_category = defaultdict(list)
    for r in measured_rows:
        cat = r.get("category", "").lower()
        by_category[cat].append(r)

    # Calculate per-category score (0.0 - 1.0)
    cat_scores = {}
    for cat, cat_rows in by_category.items():
        num = 0.0
        den = 0.0
        for r in cat_rows:
            sev = SEVERITY_WEIGHT.get(r.get("severity", "").lower(), 1.0)
            st = STATUS_SCORE[r["status"].lower()]
            num += sev * st
            den += sev
        if den > 0:
            cat_scores[cat] = num / den

    # Weighted average across measured categories (re-normalized if some categories are unmeasured)
    pillar_weights = CATEGORY_WEIGHTS.get(pillar, {})
    weighted_sum = 0.0
    weight_total = 0.0
    for cat, score in cat_scores.items():
        w = pillar_weights.get(cat, FALLBACK_CATEGORY_WEIGHT)
        weighted_sum += score * w
        weight_total += w

    raw_score = round((weighted_sum / weight_total) * 10.0, 2) if weight_total > 0 else None

    # Identify critical failures in this pillar
    critical_fails = [
        {
            "check_id": r.get("check_id", ""),
            "check_name": r.get("check_name", ""),
            "scope": r.get("scope", "").lower(),
            "evidence": r.get("evidence", ""),
        }
        for r in measured_rows
        if r.get("severity", "").lower() == "critical" and r.get("status", "").lower() == "fail"
    ]

    capped = False
    final_score = raw_score
    if raw_score is not None and critical_fails and raw_score > CRITICAL_CAP:
        final_score = CRITICAL_CAP
        capped = True

    return {
        "pillar": pillar,
        "score": final_score,
        "raw_score": raw_score,
        "capped": capped,
        "total_checks": total_checks,
        "measured_checks": len(measured_rows),
        "coverage_pct": coverage_pct,
        "verified_pct": verified_pct,
        "category_scores": {k: round(v * 10.0, 2) for k, v in sorted(cat_scores.items())},
        "critical_fails": critical_fails,
    }


def compute_audit_scores(rows: list[dict]) -> dict:
    by_pillar = defaultdict(list)
    for r in rows:
        p = r.get("pillar", "").upper()
        if p in COMPOSITE_WEIGHTS:
            by_pillar[p].append(r)

    pillars = {p: score_pillar(p, by_pillar[p]) for p in ("SEO", "AEO", "GEO")}

    # Composite score (re-normalized if a pillar has 0 measured checks)
    comp_num = 0.0
    comp_den = 0.0
    for p, w in COMPOSITE_WEIGHTS.items():
        if pillars[p]["score"] is not None:
            comp_num += pillars[p]["score"] * w
            comp_den += w

    raw_composite = round(comp_num / comp_den, 2) if comp_den > 0 else None

    # Sitewide SEO critical fail also caps Composite at 4.0
    sitewide_seo_blockers = [
        cf for cf in pillars["SEO"]["critical_fails"] if cf["scope"] == "sitewide"
    ]
    composite_capped = False
    final_composite = raw_composite
    if raw_composite is not None and sitewide_seo_blockers and raw_composite > CRITICAL_CAP:
        final_composite = CRITICAL_CAP
        composite_capped = True

    return {
        "composite": {
            "score": final_composite,
            "raw_score": raw_composite,
            "capped": composite_capped,
            "cap_reason": [b["check_id"] for b in sitewide_seo_blockers],
        },
        "pillars": pillars,
    }


def print_scorecard(result: dict) -> None:
    comp = result["composite"]
    comp_str = f"{comp['score']:.1f}/10" if comp["score"] is not None else "N/A"
    cap_note = f" (CAPPED from {comp['raw_score']:.1f} by {', '.join(comp['cap_reason'])})" if comp["capped"] else ""

    print("=" * 56)
    print(f"  COMPOSITE SCORE: {comp_str}{cap_note}")
    print("=" * 56)

    for name in ("SEO", "AEO", "GEO"):
        p = result["pillars"][name]
        s_str = f"{p['score']:.1f}/10" if p["score"] is not None else "N/A"
        p_cap = f" [CAPPED from {p['raw_score']:.1f}]" if p["capped"] else ""
        print(
            f"  {name:<4} {s_str:<8}{p_cap} | "
            f"Coverage: {p['coverage_pct']:>5.1f}% | Verified: {p['verified_pct']:>5.1f}%"
        )
        for cf in p["critical_fails"]:
            print(f"       ! BLOCKER [{cf['check_id']}] ({cf['scope']}): {cf['check_name']}")
    print("=" * 56)


def selftest() -> None:
    def row(cid, pillar, cat, sev, st, conf="verified", scope="page"):
        return {
            "check_id": cid, "pillar": pillar, "category": cat,
            "check_name": cid, "severity": sev, "status": st,
            "confidence": conf, "data_source": "crawler", "scope": scope,
            "affected_count": "0", "evidence": "test",
            "fix_effort": "S", "fix_impact": "H",
        }

    # Basic scoring: SEO crawl pass + fail mix
    rows = [
        row("SEO-01", "SEO", "crawl", "critical", "pass", scope="sitewide"),
        row("SEO-02", "SEO", "crawl", "high", "fail"),
        row("GEO-06", "GEO", "visibility", "high", "fail"),
    ]
    res = compute_audit_scores(rows)
    assert res["pillars"]["SEO"]["score"] is not None
    assert res["pillars"]["AEO"]["score"] is None  # unmeasured pillar
    assert res["composite"]["score"] is not None

    # Scoped cap: GEO critical fail caps GEO only, not composite via sitewide SEO
    rows2 = [
        row("GEO-01", "GEO", "bots", "critical", "fail", scope="sitewide"),
        row("GEO-03", "GEO", "entity", "high", "pass", scope="page"),
        row("SEO-01", "SEO", "crawl", "critical", "pass", scope="sitewide"),
    ]
    res2 = compute_audit_scores(rows2)
    assert res2["pillars"]["GEO"]["capped"] is True
    assert res2["pillars"]["GEO"]["score"] == CRITICAL_CAP
    assert res2["composite"]["capped"] is False  # GEO-only fail must not cap composite

    # Sitewide SEO critical fail caps composite
    rows3 = [
        row("SEO-01", "SEO", "crawl", "critical", "fail", scope="sitewide"),
        row("SEO-07", "SEO", "onpage", "high", "pass", scope="page"),
        row("SEO-09", "SEO", "eeat", "high", "pass", scope="page"),
        row("GEO-01", "GEO", "bots", "critical", "pass", scope="sitewide"),
    ]
    res3 = compute_audit_scores(rows3)
    assert res3["composite"]["capped"] is True
    assert res3["composite"]["score"] == CRITICAL_CAP

    # not_measured excluded
    rows4 = [
        row("SEO-01", "SEO", "crawl", "critical", "pass", scope="sitewide"),
        dict(row("SEO-06", "SEO", "cwv", "medium", "pass"), status="not_measured"),
    ]
    res4 = compute_audit_scores(rows4)
    assert res4["pillars"]["SEO"]["measured_checks"] == 1
    print("selftest ok")


def main() -> None:
    parser = argparse.ArgumentParser(description="Score SEO/AEO/GEO checks.csv")
    parser.add_argument("csv_path", nargs="?", default=".audit/checks.csv", help="Path to checks.csv")
    parser.add_argument("--out", default=".audit/scores.json", help="Path to write JSON output")
    parser.add_argument("--selftest", action="store_true", help="Run built-in checks")
    args = parser.parse_args()

    if args.selftest:
        selftest()
        return

    rows = load_checks(Path(args.csv_path))
    result = compute_audit_scores(rows)
    print_scorecard(result)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
