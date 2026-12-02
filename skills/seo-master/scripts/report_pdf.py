#!/usr/bin/env python3
"""Turn the Markdown audit report into a PDF and print a clickable link to it.

Usage: report_pdf.py report.md [--out report.pdf]
       report_pdf.py --selftest

Renders Markdown -> styled HTML -> PDF with headless Chrome / Chromium / Edge when one is installed
(tables, colors, page breaks). With no browser it falls back to a plain-text PDF built with the
stdlib. Every page carries the watermark "@vamsireddy4" centered at the bottom in 1px text.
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
th { background: #f0f3f6; } tr { break-inside: avoid; }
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


def text_pdf(md, out):
    """Fallback: plain-text A4 PDF, Helvetica, wrapped, watermark on every page. Pure stdlib."""
    W, H, M, FS, LH = 595, 842, 50, 10, 14
    txt = re.sub(r"[*`#>]|\[([^\]]+)\]\([^)]*\)", lambda m: m.group(1) or "", md)
    lines = []
    for raw in txt.splitlines():
        raw = raw.encode("latin-1", "replace").decode("latin-1")
        while len(raw) > 95:
            cut = raw.rfind(" ", 0, 95); cut = cut if cut > 20 else 95
            lines.append(raw[:cut]); raw = raw[cut:].lstrip()
        lines.append(raw)
    per = (H - 2 * M) // LH
    pages = [lines[k:k + per] for k in range(0, max(len(lines), 1), per)] or [[]]
    esc = lambda s: s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    wm_pt = WM_PX * 0.75
    objs = ["<< /Type /Catalog /Pages 2 0 R >>", None, "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"]
    kids = []
    for pg in pages:
        body = "".join(f"BT /F1 {FS} Tf {M} {H - M - n * LH} Td ({esc(t)}) Tj ET\n" for n, t in enumerate(pg))
        wm_w = len(WATERMARK) * wm_pt * 0.55
        body += f"BT /F1 {wm_pt} Tf {(W - wm_w) / 2:.2f} 24 Td ({WATERMARK}) Tj ET\n"
        objs.append(f"<< /Length {len(body.encode('latin-1'))} >>\nstream\n{body}endstream")
        objs.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 3 0 R >> >> /Contents {len(objs)} 0 R >>")
        kids.append(f"{len(objs)} 0 R")
    objs[1] = f"<< /Type /Pages /Kids [{' '.join(kids)}] /Count {len(kids)} >>"
    buf, offs = bytearray(b"%PDF-1.4\n"), []
    for n, o in enumerate(objs, 1):
        offs.append(len(buf)); buf += f"{n} 0 obj\n{o}\nendobj\n".encode("latin-1")
    x = len(buf)
    buf += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode() + "".join(f"{o:010d} 00000 n \n" for o in offs).encode()
    buf += f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{x}\n%%EOF\n".encode()
    out.write_bytes(bytes(buf))
    return len(pages)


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
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "r.pdf"
        n = text_pdf("# Report\n" + "line (with parens) é\n" * 120, p)
        data = p.read_bytes()
        assert data.startswith(b"%PDF-1.4") and data.rstrip().endswith(b"%%EOF") and n == 3
        assert data.count(f"/F1 0.75 Tf".encode()) == n and data.count(f"({WATERMARK})".encode()) == n  # 1px mark on every page
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]: selftest()
    elif a and not a[0].startswith("--"):
        sys.exit(main(a[0], a[a.index("--out") + 1] if "--out" in a else None))
    else: sys.exit(__doc__)
