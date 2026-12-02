#!/usr/bin/env python3
"""AEO + GEO block-level check for one page: is each section answer-first and quotable out of context?

Usage: citability_check.py <url | file.html | file.md>
       citability_check.py --selftest

Per H2/H3 section it reports:
  question heading        heading phrased as a question (AEO / PAA match)
  answer-first            first paragraph is 40-60 words and does not open with a pronoun
  block length            section body words (130-170 is the citable-passage sweet spot; a heuristic, not a rule)
  evidence                numbers/stats per 100 words, and outbound source links in the section
Warns when under half the sections are answer-first (Google prescribes no passage length, so this never fails);
exit 1 only when no sections are readable in raw HTML. Uses the raw HTML (what AI crawlers that skip JS see). Stdlib only.
"""
import re, sys, urllib.request
from html.parser import HTMLParser

PRONOUN = re.compile(r"^(it|this|that|these|those|they|here|there)\b", re.I)
QUESTION = re.compile(r"(\?$)|^(how|what|which|why|when|where|who|is|are|can|does|do|should|will)\b", re.I)
NUMBER = re.compile(r"\b\d[\d,.]*\s*(%|percent|x\b|k\b|m\b|million|billion)?", re.I)
# ponytail: regex sectioning, not a DOM; good enough for article/service pages, wrong on heavy app shells


class Sections(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.tag = None; self.skip = 0; self.buf = ""
    def handle_starttag(self, t, a):
        if t in ("script", "style", "noscript", "nav", "footer", "svg"): self.skip += 1
        elif t in ("h2", "h3", "p", "li", "td"): self.flush(); self.tag = t
        elif t == "a" and self.out and not self.skip:
            href = dict(a).get("href") or ""
            if href.startswith("http"): self.out[-1]["links"] += 1
    def handle_endtag(self, t):
        if t in ("script", "style", "noscript", "nav", "footer", "svg"): self.skip = max(0, self.skip - 1)
        elif t == self.tag: self.flush()
    def handle_data(self, d):
        if not self.skip and self.tag: self.buf += d
    def flush(self):
        text = " ".join(self.buf.split()); self.buf = ""
        if not text or not self.tag: self.tag = None; return
        if self.tag in ("h2", "h3"): self.out.append({"h": text, "paras": [], "links": 0})
        elif self.out: self.out[-1]["paras"].append(text)
        self.tag = None


def from_markdown(md):
    out = []
    for line in md.splitlines():
        if m := re.match(r"#{2,3}\s+(.*)", line): out.append({"h": m.group(1).strip(), "paras": [], "links": 0})
        elif line.strip() and out and not line.startswith("#"):
            out[-1]["paras"].append(line.strip()); out[-1]["links"] += len(re.findall(r"\]\(https?://", line))
    return out


def analyze(sections):
    rows = []
    for s in sections:
        if not s["paras"]: continue
        first = s["paras"][0]; fw = len(first.split())
        body = " ".join(s["paras"]); bw = len(body.split())
        rows.append({"heading": s["h"][:60], "question": bool(QUESTION.search(s["h"])),
                     "answer_first": 40 <= fw <= 60 and not PRONOUN.match(first), "first_words": fw,
                     "block_words": bw, "stats_per_100": round(100 * len(NUMBER.findall(body)) / max(bw, 1), 1),
                     "source_links": s["links"]})
    return rows


def load(src):
    if src.startswith(("http://", "https://")):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0 (compatible; citability-check/1.0)"})
        with urllib.request.urlopen(req, timeout=20) as r: return r.read(3_000_000).decode("utf-8", "replace"), "html"
    text = open(src, encoding="utf-8").read()
    return text, "md" if src.endswith((".md", ".markdown", ".txt")) else "html"


def main(src):
    text, kind = load(src)
    if kind == "md": secs = from_markdown(text)
    else: p = Sections(); p.feed(text); p.flush(); secs = p.out
    rows = analyze(secs)
    if not rows:
        print("No H2/H3 sections with text in the raw HTML. If the page renders with JS, AI crawlers that skip JS see nothing here."); return 1
    print("| Section | Q? | Answer-first (words) | Block words | Stats/100w | Source links |\n|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['heading']} | {'Y' if r['question'] else '-'} | {'Y' if r['answer_first'] else 'N'} ({r['first_words']}) "
              f"| {r['block_words']} | {r['stats_per_100']} | {r['source_links']} |")
    n = len(rows); af = sum(r["answer_first"] for r in rows); q = sum(r["question"] for r in rows)
    sweet = sum(130 <= r["block_words"] <= 170 for r in rows); ev = sum(r["stats_per_100"] >= 1 for r in rows)
    print(f"\n{n} sections | answer-first {af}/{n} | question headings {q}/{n} | 130-170w blocks {sweet}/{n} | with stats {ev}/{n}")
    if af * 2 < n: print("WARN: under half the sections open with a direct answer (a heuristic, not a Google rule).")
    return 0


def selftest():
    ans = " ".join(["word"] * 45)
    html = (f"<h2>What is GEO?</h2><p>GEO is {ans} grows 37% yearly.</p><p>More text here.</p>"
            f"<h2>Our story</h2><p>It began small.</p><script><h2>x</h2></script>")
    p = Sections(); p.feed(html); p.flush(); rows = analyze(p.out)
    assert [r["question"] for r in rows] == [True, False], rows
    assert rows[0]["answer_first"] and not rows[1]["answer_first"]  # 2nd: pronoun opener + too short
    assert rows[0]["stats_per_100"] > 0 and len(rows) == 2
    md = f"## How does it work?\n{ans} see [src](https://a.org)\n## Pricing\nThis costs 5 dollars.\n"
    m = analyze(from_markdown(md))
    assert m[0]["source_links"] == 1 and m[0]["question"] and not m[1]["answer_first"]
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest()
    elif len(sys.argv) == 2: sys.exit(main(sys.argv[1]))
    else: sys.exit(__doc__)
