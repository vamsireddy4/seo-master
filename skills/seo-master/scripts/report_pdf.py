#!/usr/bin/env python3
"""Turn the Markdown audit report into a PDF and print a clickable link to it.

Usage: report_pdf.py report.md [--out report.pdf]
       report_pdf.py --selftest

Renders Markdown -> styled HTML -> PDF with headless Chrome / Chromium / Edge when one is installed
(tables, colors, page breaks). With no browser it falls back to a styled PDF built with the
stdlib (headings, real grid tables kept whole on one page, bullets, watermark).
Every page carries the watermark "@vamsireddy4" centered at the bottom in 1px text.
Prints file:// link (also as a terminal hyperlink) to the finished PDF. Stdlib only.
"""
import html, os, re, shutil, subprocess, sys, tempfile, zlib
from pathlib import Path

WATERMARK = "@vamsireddy4"
WM_PX = 1  # watermark size requested: 1px (0.75pt in PDF units)

CSS = """
@page { size: A4; margin: 16mm 14mm 18mm;
  @bottom-center { content: "{MARK}"; font-size: {WM}px; color: #6a737d; vertical-align: bottom; padding-bottom: 6mm; } }
body { font: 10.5pt/1.5 -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; color: #1b1f24; }
h1 { font-size: 21pt; margin: 0 0 4pt; letter-spacing: -.01em; }
h2 { font-size: 14pt; margin: 18pt 0 6pt; padding-bottom: 3pt; border-bottom: 1.5pt solid #1b1f24; break-after: avoid; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; break-after: avoid; }
p, li { margin: 3pt 0; } ul, ol { padding-left: 16pt; margin: 4pt 0; }
table { width: 100%; border-collapse: collapse; margin: 6pt 0 10pt; font-size: 9pt; break-inside: auto; }
th, td { border: .6pt solid #c9d1d9; padding: 4pt 6pt; text-align: left; vertical-align: top; }
th { background: #f0f3f6; } table { break-inside: avoid; } tr { break-inside: avoid; }
code { font: 8.8pt "SF Mono", Menlo, Consolas, monospace; background: #f0f3f6; padding: 0 2pt; border-radius: 2pt; }
pre { background: #f6f8fa; border: .6pt solid #d8dee4; padding: 7pt; white-space: pre-wrap; word-break: break-word; font-size: 8.5pt; }
pre code { background: none; padding: 0; }
a { color: #0b5cad; text-decoration: none; } hr { border: 0; border-top: .6pt solid #c9d1d9; margin: 12pt 0; }
blockquote { border-left: 3pt solid #c9d1d9; margin: 6pt 0; padding: 0 0 0 9pt; color: #4a5560; }
""".replace("{WM}", str(WM_PX)).replace("{MARK}", WATERMARK)


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t


def md_to_html(md):
    """Small Markdown subset: headings, paragraphs, lists, tables, fenced code, quotes, hr."""
    out, lines, i = [], md.splitlines(), 0
    # ponytail: subset converter, no nested lists or HTML passthrough; enough for the report template
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>"); i = j + 1; continue
        if m := re.match(r"(#{1,6})\s+(.*)", ln):
            n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); i += 1; continue
        if re.match(r"\s*(-{3,}|\*{3,})\s*$", ln): out.append("<hr>"); i += 1; continue
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"\s*\|?\s*:?-+", lines[i + 1]):
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            rows = ["<tr>" + "".join(f"<th>{inline(c)}</th>" for c in cells(ln)) + "</tr>"]
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(lines[i])) + "</tr>"); i += 1
            out.append("<table>" + "".join(rows) + "</table>"); continue
        if m := re.match(r"\s*([-*+]|\d+[.)])\s+", ln):
            tag = "ol" if m.group(1)[0].isdigit() else "ul"; items = []
            while i < len(lines) and (m := re.match(r"\s*([-*+]|\d+[.)])\s+(.*)", lines[i])):
                items.append(f"<li>{inline(m.group(2))}</li>"); i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>"); continue
        if ln.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"): q.append(lines[i][1:].strip()); i += 1
            out.append(f"<blockquote>{inline(' '.join(q))}</blockquote>"); continue
        if not ln.strip(): i += 1; continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#{1,6}\s|```|\s*([-*+]|\d+[.)])\s|\s*\||>)", lines[i]):
            para.append(lines[i].strip()); i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def page_html(md, title):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f"<style>{CSS}</style></head><body>{md_to_html(md)}</body></html>")


def find_browser():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"]
    paths = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Chromium.app/Contents/MacOS/Chromium",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
    return next((p for p in [shutil.which(n) for n in names] + paths if p and os.path.exists(p)), None)


def chrome_pdf(browser, md, title, out):
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "report.html"; src.write_text(page_html(md, title), encoding="utf-8")
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-sandbox", f"--user-data-dir={d}/profile",
                        "--no-pdf-header-footer", f"--print-to-pdf={out}", src.as_uri()],
                       capture_output=True, timeout=120)
    return out.exists() and out.stat().st_size > 0


F_REG, F_BOLD, F_MONO = "F1", "F2", "F3"
PG_W, PG_H, MG_X, MG_TOP, MG_BOT = 595, 842, 50, 50, 62
CW = PG_W - 2 * MG_X  # content width
FS = {"h1": 18, "h2": 13, "h3": 11, "body": 10, "table": 9}
LH = {"h1": 24, "h2": 18, "h3": 15, "body": 13.5, "table": 12}
PAD = 5  # table cell padding

WINANSI_EXTRA = {"—": "\x97", "–": "\x96", "\u2018": "\x91", "\u2019": "\x92",
                 "\u201c": "\x93", "\u201d": "\x94", "•": "\x95", "…": "\x85",
                 "€": "\x80", "→": "->", "✓": "v", "✗": "x", "·": "\xb7"}
_NARROW = set("iljtfI.,;:!'\"|()[] ")
_WIDE = set("mwMW@%")


def pdf_text(s):
    out = []
    for ch in s:
        if ch in "()\\":
            out.append("\\" + ch)
        elif ord(ch) < 128:
            out.append(ch)
        elif ch in WINANSI_EXTRA:
            out.append(WINANSI_EXTRA[ch])
        else:
            try:
                ch.encode("latin-1"); out.append(ch)
            except UnicodeEncodeError:
                out.append("?")
    return "".join(out)


def str_width(s, size, bold=False):
    w = sum(0.32 if c in _NARROW else 0.62 if c in _WIDE else 0.50 for c in s)
    return w * size * (1.04 if bold else 1.0)


def inline_runs(t):
    t = re.sub(r"\[([^\]]+)\]\((?:https?://[^)\s]+)\)", r"\1", t)
    parts, i = [], 0
    for m in re.finditer(r"(\*\*.+?\*\*|`[^`]+`)", t):
        if m.start() > i and t[i:m.start()]:
            parts.append((t[i:m.start()].replace("*", ""), F_REG))
        tok = m.group(0)
        parts.append((tok[2:-2], F_BOLD) if tok.startswith("**") else (tok[1:-1], F_MONO))
        i = m.end()
    if i < len(t) and t[i:]:
        parts.append((t[i:].replace("*", ""), F_REG))
    return [(s, f) for s, f in parts if s]


def parse_blocks(md):
    """Markdown -> blocks: h, p, list, table, pre, hr. ponytail: flat lists only."""
    blocks, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            blocks.append(("pre", "\n".join(lines[i + 1:j]))); i = j + 1; continue
        if m := re.match(r"(#{1,3})\s+(.*)", ln):
            blocks.append(("h", len(m.group(1)), inline_runs(m.group(2)))); i += 1; continue
        if re.match(r"\s*(-{3,}|\*{3,})\s*$", ln): blocks.append(("hr",)); i += 1; continue
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"\s*\|?\s*:?-+", lines[i + 1]):
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            head = [inline_runs(c) for c in cells(ln)]; i += 2; rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append([inline_runs(c) for c in cells(lines[i])]); i += 1
            blocks.append(("table", head, rows)); continue
        if m := re.match(r"\s*([-*+]|\d+[.)])\s+(.*)", ln):
            items = []
            while i < len(lines) and (m := re.match(r"\s*([-*+]|\d+[.)])\s+(.*)", lines[i])):
                tag = m.group(1)
                items.append((None if tag in "-*+" else tag, inline_runs(m.group(2)))); i += 1
            blocks.append(("list", items)); continue
        if ln.lstrip().startswith(">"):
            q = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                q.append(lines[i].lstrip()[1:].strip()); i += 1
            blocks.append(("p", inline_runs(" ".join(q)))); continue
        if not ln.strip(): i += 1; continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#{1,3}\s|```|\s*([-*+]|\d+[.)])\s|\s*\||>)", lines[i]):
            para.append(lines[i].strip()); i += 1
        blocks.append(("p", inline_runs(" ".join(para))))
    return blocks


def runs_width(runs, size):
    return sum(str_width(t, size, f == F_BOLD) + str_width(" ", size) for t, f in runs)


def wrap_runs(runs, size, max_w):
    words = [(w, f) for t, f in runs for w in t.split(" ") if w]
    lines, cur, cur_w = [], [], 0.0
    sp = str_width(" ", size)
    for w, f in words:
        ww = str_width(w, size, f == F_BOLD)
        if cur and cur_w + sp + ww > max_w:
            lines.append(cur); cur, cur_w = [(w, f)], ww
        else:
            if cur: cur_w += sp
            cur.append((w, f)); cur_w += ww
    if cur: lines.append(cur)
    return lines


def table_geom(head, rows):
    """Column widths, row heights, total height. ponytail: proportional shrink, no spans."""
    size = FS["table"]
    n = len(head)
    nat = [0.0] * n
    for r in [head] + rows:
        for c in range(min(n, len(r))):
            nat[c] = max(nat[c], runs_width(r[c], size))
    scale = min(1.0, CW / max(1.0, sum(nat) + 2 * PAD * n))
    widths = [w * scale for w in nat]
    slack = CW - sum(widths) - 2 * PAD * n
    if slack > 0 and n:  # spread leftover evenly
        widths = [w + slack / n for w in widths]
    wrapped, heights = [], []
    for r in [head] + rows:
        wl = [wrap_runs(r[c] if c < len(r) else [], size, max(20.0, widths[c] - 2 * PAD)) for c in range(n)]
        wrapped.append(wl)
        heights.append(max(1, max(len(L) for L in wl)) * LH["table"] + 2 * PAD)
    return widths, wrapped, heights, sum(heights)


def block_height(b):
    kind = b[0]
    if kind == "h": return LH[{1: "h1", 2: "h2", 3: "h3"}[b[1]]] + 6
    if kind == "hr": return 14
    if kind == "table": return table_geom(b[1], b[2])[3] + 8
    if kind == "pre":
        return max(1, sum(len(wrap_runs([(ln, F_MONO)], 8.5, CW)) for ln in b[1].splitlines())) * 12 + 10
    if kind == "list":
        return sum(max(1, len(wrap_runs(r, FS["body"], CW - 18))) * LH["body"] + 2 for _, r in b[1]) + 4
    if kind == "p":
        return max(1, len(wrap_runs(b[1], FS["body"], CW))) * LH["body"] + 4
    return 0


def paginate(blocks):
    """Whole blocks stay on one page; oversized tables split with repeated header."""
    usable = PG_H - MG_TOP - MG_BOT
    pages, cur, left = [], [], usable
    for b in blocks:
        h = block_height(b)
        if b[0] == "table" and h > usable:  # oversized: split rows, repeat header
            if cur:
                pages.append(cur); cur = []
            _, _, heights, _ = table_geom(b[1], b[2])
            chunk, ch = [], heights[0]
            for r, rh in zip(b[2], heights[1:]):
                if ch + rh > usable and chunk:
                    pages.append([("table", b[1], chunk)])
                    chunk, ch = [], heights[0]
                chunk.append(r); ch += rh
            if chunk:
                cur = [("table", b[1], chunk)]
                left = usable - block_height(cur[0])
            else:
                left = usable
            continue
        if h > left and cur:
            pages.append(cur); cur, left = [], usable
        cur.append(b); left -= h
        if b[0] == "h" and left < 30 and b is not blocks[-1]:
            pages.append(cur); cur, left = [], usable  # no orphan heading at page foot
    if cur: pages.append(cur)
    return pages


def text_pdf(md, out):
    """Fallback: styled A4 PDF (headings, real tables, bullets, watermark). Pure stdlib."""
    ops, y = [], PG_H - MG_TOP
    show = lambda font, size, x, yy, t: ops.append(
        f"BT /{font} {size} Tf 1 0 0 1 {x:.1f} {yy:.1f} Tm ({pdf_text(t)}) Tj ET")
    rect = lambda x, yy, w, h, g, fill: ops.append(
        f"{g:.2f} {'g' if fill else 'G'} {x:.1f} {yy:.1f} {w:.1f} {h:.1f} re {'f' if fill else 'S'}")

    def draw_runs(runs, size, x, yy, max_w):
        for line in wrap_runs(runs, size, max_w):
            xx = x
            for t, f in line:
                show(f, size, xx, yy, t + " ")
                xx += str_width(t + " ", size, f == F_BOLD)
            yy -= LH["body"] if size == FS["body"] else LH["table"]
        return yy

    def draw_table(head, rows):
        nonlocal y
        widths, wrapped, heights, _ = table_geom(head, rows)
        size = FS["table"]
        for ri, (cells, rh, header) in enumerate(zip(wrapped, heights, [True] + [False] * len(rows))):
            if header:
                rect(MG_X, y - rh, CW, rh, 0.93, True)
            xx = MG_X
            for c in range(len(widths)):
                yy = y - PAD - size
                for line in cells[c] if c < len(cells) else []:
                    xxx = xx + PAD
                    for t, f in line:
                        show(f if not header else F_BOLD, size, xxx, yy, t + " ")
                        xxx += str_width(t + " ", size, True if header else f == F_BOLD)
                    yy -= LH["table"]
                # verticals
                ops.append(f"0.75 G 0.6 w {xx:.1f} {y - rh:.1f} m {xx:.1f} {y:.1f} l S")
                xx += widths[c] + 2 * PAD
            ops.append(f"0.75 G 0.6 w {MG_X:.1f} {y - rh:.1f} m {MG_X + CW:.1f} {y - rh:.1f} l S")
            y -= rh
        ops.append(f"0 G 0.75 G 0.6 w {MG_X:.1f} {y:.1f} m {MG_X + CW:.1f} {y:.1f} l S")
        ops.append("0 G 0 g")

    for page in paginate(parse_blocks(md)):
        for b in page:
            kind = b[0]
            if kind == "h":
                size = FS[{1: "h1", 2: "h2", 3: "h3"}[b[1]]]
                for line in wrap_runs(b[2], size, CW):
                    xx = MG_X
                    for t, f in line:
                        show(F_BOLD, size, xx, y, t + " ")
                        xx += str_width(t + " ", size, True)
                    y -= LH[{1: "h1", 2: "h2", 3: "h3"}[b[1]]]
                if b[1] == 2:  # h2 rule
                    ops.append(f"0 G 1.2 w {MG_X:.1f} {y + 2:.1f} m {MG_X + CW:.1f} {y + 2:.1f} l S")
                    y -= 4
                y -= 6
            elif kind == "p":
                y = draw_runs(b[1], FS["body"], MG_X, y, CW) - 4
            elif kind == "list":
                for marker, runs in b[1]:
                    if marker is None:
                        show(F_REG, FS["body"], MG_X, y, "• ")
                    else:
                        show(F_REG, FS["body"], MG_X, y, marker + " ")
                    for line in wrap_runs(runs, FS["body"], CW - 18):
                        xx = MG_X + 18
                        for t, f in line:
                            show(f, FS["body"], xx, y, t + " ")
                            xx += str_width(t + " ", FS["body"], f == F_BOLD)
                        y -= LH["body"]
                    y -= 2
                y -= 4
            elif kind == "table":
                y -= 4
                draw_table(b[1], b[2])
                y -= 4
            elif kind == "pre":
                for ln in b[1].splitlines():
                    for line in wrap_runs([(ln, F_MONO)], 8.5, CW):
                        xx = MG_X
                        for t, f in line:
                            show(F_MONO, 8.5, xx, y, t + " ")
                            xx += str_width(t + " ", 8.5)
                        y -= 12
                y -= 10
            elif kind == "hr":
                ops.append(f"0.75 G 0.8 w {MG_X:.1f} {y:.1f} m {MG_X + CW:.1f} {y:.1f} l S")
                ops.append("0 G")
                y -= 14
        y = PG_H - MG_TOP
        ops.append("@@PAGE@@")

    streams, kids, objs = [], [], [
        "<< /Type /Catalog /Pages 2 0 R >>", None,
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>"]
    chunks = "".join(ops).split("@@PAGE@@")
    wm_pt = WM_PX * 0.75
    for ch in chunks:
        if not ch.strip() and len(chunks) > 1: continue
        body = ch + f"BT /F1 {wm_pt} Tf 1 0 0 1 {(PG_W - len(WATERMARK) * wm_pt * 0.55) / 2:.2f} 24 Tm ({WATERMARK}) Tj ET\n"
        objs.append(f"<< /Length {len(body.encode('latin-1'))} >>\nstream\n{body}endstream")
        objs.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PG_W} {PG_H}] /Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> /Contents {len(objs)} 0 R >>")
        kids.append(f"{len(objs)} 0 R")
    if not kids:  # empty doc guard
        objs.append("<< /Length 0 >>\nstream\nendstream")
        objs.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PG_W} {PG_H}] /Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> /Contents {len(objs)} 0 R >>")
        kids.append(f"{len(objs)} 0 R")
    objs[1] = f"<< /Type /Pages /Kids [{' '.join(kids)}] /Count {len(kids)} >>"
    buf, offs = bytearray(b"%PDF-1.4\n"), []
    for n, o in enumerate(objs, 1):
        offs.append(len(buf)); buf += f"{n} 0 obj\n{o}\nendobj\n".encode("latin-1")
    x = len(buf)
    buf += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode() + "".join(f"{o:010d} 00000 n \n" for o in offs).encode()
    buf += f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{x}\n%%EOF\n".encode()
    out.write_bytes(bytes(buf))
    return len(kids)


def main(src, out=None):
    md = Path(src).read_text(encoding="utf-8")
    out = Path(out or Path(src).with_suffix(".pdf")).resolve()
    title = next((l.lstrip("# ").strip() for l in md.splitlines() if l.startswith("# ")), out.stem)
    browser = find_browser()
    how = "Chrome/Chromium" if browser and chrome_pdf(browser, md, title, out) else None
    if not how:
        text_pdf(md, out); how = "plain-text fallback (install Chrome or Chromium for the styled version)"
    url = out.as_uri()
    print(f"PDF ready ({how}): {out}")
    print(f"Download: \033]8;;{url}\033\\{url}\033]8;;\033\\")
    return 0


def selftest():
    h = md_to_html("# T\n\nHello **b** and `c` [l](https://a.b)\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\n- x\n- y\n\n```\n<x>\n```")
    assert "<h1>T</h1>" in h and "<strong>b</strong>" in h and "<code>c</code>" in h and 'href="https://a.b"' in h
    assert "<th>A</th>" in h and "<td>2</td>" in h and "<ul><li>x</li><li>y</li></ul>" in h and "&lt;x&gt;" in h
    page = page_html("# T", "T")
    assert f'@bottom-center {{ content: "{WATERMARK}"; font-size: 1px' in page
    # fallback engine: headings bold, tables drawn as grids (never raw pipes), keep-together
    blocks = parse_blocks("# T\n\n| A — B | C |\n|---|---|\n| 1 | 2 |\n| 3 | 4 |\n\n- x\n")
    assert blocks[0][0] == "h" and blocks[1][0] == "table" and blocks[2][0] == "list"
    pages = paginate(blocks)
    tbl = next(b for b in blocks if b[0] == "table")
    assert sum(any(b is tbl for b in pg) for pg in pages) == 1  # whole table, one page
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "r.pdf"
        md = "# Report\n\n## Sub — title\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\n" + "line (with parens) é\n" * 120
        n = text_pdf(md, p)
        data = p.read_bytes()
        assert data.startswith(b"%PDF-1.4") and data.rstrip().endswith(b"%%EOF")
        assert b"(| A | B |)" not in data  # no raw markdown pipes
        assert b"\x97" in data  # em dash renders, never "?"
        assert b"/F2" in data  # bold used for headings + table header
        assert b" re f" in data  # header fill drawn
        assert data.count(f"/F1 0.75 Tf".encode()) == n and data.count(f"({WATERMARK})".encode()) == n
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]: selftest()
    elif a and not a[0].startswith("--"):
        sys.exit(main(a[0], a[a.index("--out") + 1] if "--out" in a else None))
    else: sys.exit(__doc__)
