#!/usr/bin/env python3
"""AEO gap analysis without Ahrefs: where do AI answers name competitors but not you?

Usage: aeo_gaps.py answers.csv --brand nike [--domain nike.com] [--top 30]
       aeo_gaps.py --selftest

answers.csv columns: query,engine,brands   (brands = names in that AI answer, ';'-separated)
optional: answer_text (brand also counts when named in it, whole word; a capitalised --brand
          only matches capitalised text, so "Notion" != "notion"; an empty answer_text = no AI answer,
          counted separately and left out of every rate), citations (URLs, ';' or space separated;
          counted when the host is --domain or a subdomain of it; google.com/url?url= is unwrapped)
Log one row per query per engine (ChatGPT, Perplexity, AI Overview, ...); repeat runs
are fine (each row counts). Prints share of voice per engine and the gap queries,
ranked by how many competitors appear. Stdlib only.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from urllib.parse import parse_qs, urlsplit


def mentions(brand, names, text):
    """Brand in the brands list (any case) or named in answer_text as a whole word."""
    if brand.lower() in names: return True
    flags = 0 if brand[:1].isupper() else re.I  # capitalised brand: "Notion" is the product, "notion" is a word
    return bool(text) and bool(re.search(rf"(?<!\w){re.escape(brand)}(?!\w)", text, flags))


def cited(citations, domain):
    """True when any cited URL's host is domain or a subdomain of it (Google redirect links unwrapped)."""
    domain = domain.lower().removeprefix("www.")
    for u in re.split(r"[;\s]+", citations or ""):
        if not u: continue
        sp = urlsplit(u if "//" in u else "//" + u)
        if sp.hostname and re.fullmatch(r"(www\.)?google\.[a-z.]+", sp.hostname) and sp.path == "/url":
            q = parse_qs(sp.query)
            sp = urlsplit((q.get("url") or q.get("q") or [""])[0])
        h = (sp.hostname or "").lower()
        if domain and (h == domain or h.endswith("." + domain)): return True
    return False


def analyze(rows, brand, domain=""):
    """rows: (query, engine, brands[, answer_text, citations]); answer_text None = column absent.
    -> (sov per engine, gaps, stats per engine {n, named, cited, no_ai_answer})."""
    brand = brand.strip()
    stats = defaultdict(lambda: {"n": 0, "named": 0, "cited": 0, "no_ai_answer": 0})
    gaps, covered = defaultdict(set), set()     # query -> competitors named where you weren't
    for query, engine, brands, *rest in rows:
        text, cites = (rest + [None, ""])[:2]
        st = stats[engine]
        if text is not None and not text.strip():
            st["no_ai_answer"] += 1; continue   # no AI answer shown: not a loss, keep it out of the rates
        names = {b.strip().lower() for b in brands.split(";") if b.strip()}
        st["n"] += 1
        st["cited"] += cited(cites, domain)
        if mentions(brand, names, text):
            st["named"] += 1; covered.add(query)
        elif names:
            gaps[query] |= names - {brand.lower()}
    # a query is only a gap if you never appeared for it on any engine/run
    gaps = {q: c for q, c in gaps.items() if q not in covered}
    sov = {e: (st["named"] / st["n"] if st["n"] else 0.0) for e, st in stats.items()}
    return sov, sorted(gaps.items(), key=lambda kv: (-len(kv[1]), kv[0])), dict(stats)


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        missing = {"query", "engine", "brands"} - {c.strip().lower() for c in r.fieldnames or []}
        if missing:
            raise SystemExit(f"missing columns: {', '.join(sorted(missing))}")
        norm = {c.strip().lower(): c for c in r.fieldnames}
        has_text = "answer_text" in norm
        return [(row[norm["query"]].strip(), row[norm["engine"]].strip() or "?", row[norm["brands"]] or "",
                 (row[norm["answer_text"]] or "") if has_text else None, row.get(norm.get("citations"), "") or "")
                for row in r if row[norm["query"]].strip()]


def selftest():
    rows = [("best trail running shoes for beginners", "AIO", "Hoka; Brooks"),
            ("best trail running shoes for beginners", "ChatGPT", "Hoka"),
            ("running shoes for plantar fasciitis", "AIO", "Asics;New Balance;Nike"),
            ("sustainable running shoe brands", "Perplexity", "Allbirds;On;Veja"),
            ("how to clean suede shoes", "AIO", "Nike")]
    sov, gaps, _ = analyze(rows, "Nike")
    assert sov == {"AIO": 2 / 3, "ChatGPT": 0.0, "Perplexity": 0.0}, sov
    assert [q for q, _ in gaps] == ["sustainable running shoe brands", "best trail running shoes for beginners"], gaps
    assert gaps[1][1] == {"hoka", "brooks"}
    # answer_text + citations: whole-word, case rule, empty answer = no_ai_answer (not in n), subdomain citations
    assert mentions("Notion", set(), "Try Notion for docs") and not mentions("Notion", set(), "a notion of docs")
    assert not mentions("Notion", set(), "NotionX is new") and mentions("hoka", set(), "HOKA shoes")
    assert cited("https://blog.acme.com/x; https://other.com", "acme.com") and not cited("https://notacme.com/", "acme.com")
    assert cited("https://www.google.com/url?url=https%3A%2F%2Fwww.acme.com%2Fp&sa=U", "acme.com")
    rows2 = [("crm", "AIO", "", "Acme and Zoho lead.", "https://docs.acme.com/a"),
             ("crm", "AIO", "", "", ""),
             ("erp", "AIO", "SAP", "SAP is common; acme is a word here.", "https://sap.com")]
    sov2, gaps2, st = analyze(rows2, "Acme", "acme.com")
    assert st["AIO"] == {"n": 2, "named": 1, "cited": 1, "no_ai_answer": 1} and sov2["AIO"] == 0.5, st
    assert gaps2 == [("erp", {"sap"})]
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        sys.exit()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--brand", required=True)
    ap.add_argument("--domain", default="", help="your site, for citation rate (needs a citations column)")
    ap.add_argument("--top", type=int, default=30)
    a = ap.parse_args()
    sov, gaps, stats = analyze(load(a.csv), a.brand, a.domain)
    print("Share of voice (answers naming you)" + (", citation rate" if a.domain else "") + ":")
    for e, s in sorted(sov.items()):
        st = stats[e]
        cite = f"   cited {st['cited'] / st['n'] if st['n'] else 0:6.1%} (n={st['n']})" if a.domain else ""
        print(f"  {e:<14} {s:6.1%} (n={st['n']}){cite}" + (f"   no AI answer: {st['no_ai_answer']}" if st["no_ai_answer"] else ""))
    print(f"\n{len(gaps)} gap quer{'y' if len(gaps) == 1 else 'ies'} (competitors named, you never):")
    for q, comps in gaps[:a.top]:
        print(f"  [{len(comps)}] {q}  <- {', '.join(sorted(comps))}")
