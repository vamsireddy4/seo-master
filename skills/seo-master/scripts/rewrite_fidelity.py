#!/usr/bin/env python3
"""Check that a rewrite changed wording only, not facts.

Usage: rewrite_fidelity.py original.md rewrite.md
       rewrite_fidelity.py --selftest

Fails (exit 1) when the rewrite: changes the first-line heading, adds or removes a link,
adds or removes a number, has fewer table rows, changes any fenced code block, or lands
outside 0.8-1.6x the original word count (only checked when the original has >= 20 words).
Numbers are read outside code and URLs; "$1,185" and "1185" count as the same number.
Rules ported from eGEOagents egeo/fidelity.py. Stdlib only.
"""
import re
import sys

MIN_RATIO, MAX_RATIO, MIN_WORDS = 0.8, 1.6, 20
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^\s)]+)")
AUTOLINK = re.compile(r"<(https?://[^>\s]+)>")
BARE = re.compile(r"https?://[^\s)>\]\"']+")
NUM = re.compile(r"(?<![\w.])[$€£]?\d[\d,]*(?:\.\d+)?%?")


def code_blocks(text):
    blocks, cur, fence = [], [], None
    for line in text.split("\n"):
        m = re.match(r"(`{3,}|~{3,})", line.strip())
        if fence is None:
            if m: fence, cur = m.group(1), [line]
            continue
        cur.append(line)
        if m and line.strip() == m.group(1) and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
            blocks.append("\n".join(cur)); fence = None
    return blocks


def facts(text):
    first = text.split("\n", 1)[0]
    blocks = code_blocks(text)
    prose = text
    for b in blocks: prose = prose.replace(b, " ")
    links = set(MD_LINK.findall(prose)) | set(AUTOLINK.findall(prose)) | {u.rstrip(".,;:") for u in BARE.findall(prose)}
    for u in sorted(links, key=len, reverse=True): prose = prose.replace(u, " ")
    return {
        "heading": first.strip() if re.match(r"#{1,6}[ \t]", first) else "",
        "links": links,
        "numbers": {re.sub(r"[$€£,]", "", n) for n in NUM.findall(prose)},
        "rows": sum(1 for ln in text.split("\n") if ln.strip().startswith("|")),
        "code": blocks,
        "words": len(re.findall(r"\w+", text)),
    }


def check(original, rewrite):
    a, b = facts(original), facts(rewrite)
    v = ["heading_changed"] if a["heading"] and a["heading"] != b["heading"] else []
    v += [f"link_removed:{u}" for u in sorted(a["links"] - b["links"])]
    v += [f"link_added:{u}" for u in sorted(b["links"] - a["links"])]
    v += [f"number_removed:{n}" for n in sorted(a["numbers"] - b["numbers"])]
    v += [f"number_added:{n}" for n in sorted(b["numbers"] - a["numbers"])]
    if b["rows"] < a["rows"]: v.append("table_rows_decreased")
    if a["code"] != b["code"]: v.append("code_block_changed")
    if a["words"] >= MIN_WORDS:
        r = b["words"] / a["words"]
        if r < MIN_RATIO: v.append(f"too_short ({r:.2f}x)")
        elif r > MAX_RATIO: v.append(f"too_long ({r:.2f}x)")
    return v


def selftest():
    orig = ("## Pricing\nPlans start at $1,185 per year and 40% of teams upgrade. "
            "See [docs](https://x.com/docs) for the full breakdown of every plan we sell today.\n"
            "| plan | price |\n| a | 1 |\n```bash\npip install x==2.0\n```\n")
    good = orig.replace("Plans start at", "Pricing begins at").replace("1,185", "1185")
    assert check(orig, orig) == [] and check(orig, good) == [], check(orig, good)
    assert check(orig, orig.replace("## Pricing", "## Costs")) == ["heading_changed"]
    assert check(orig, orig.replace("https://x.com/docs", "https://y.com")) == ["link_removed:https://x.com/docs", "link_added:https://y.com"]
    assert check(orig, orig.replace("40%", "45%")) == ["number_removed:40%", "number_added:45%"]
    assert check(orig, orig.replace("| a | 1 |\n", "")) == ["number_removed:1", "table_rows_decreased"]
    assert check(orig, orig.replace("x==2.0", "x==3.0")) == ["code_block_changed"]  # code numbers are not prose numbers
    cut = check(orig, orig.replace(orig[orig.index("See"):orig.index("| plan")], "\n"))
    assert cut[0] == "link_removed:https://x.com/docs" and cut[-1].startswith("too_short"), cut
    assert check("short one", "now much much much longer than the original ever was") == []  # < 20 words: no ratio
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) == 3:
        v = check(*(open(p, encoding="utf-8").read() for p in sys.argv[1:]))
        print("PASS" if not v else "FAIL\n" + "\n".join("  - " + x for x in v))
        sys.exit(1 if v else 0)
    else:
        sys.exit(__doc__)
