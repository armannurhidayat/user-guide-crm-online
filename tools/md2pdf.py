"""Convert guide chapters (Markdown subset used in this guide) to one HTML file for PDF printing.

Usage: python3 md2pdf.py out.html "Document title" "Subtitle" chapter1.md [chapter2.md ...]
Then: node pdf.js out.html out.pdf
Links to other chapters (*.md) are rendered as plain text, since they don't resolve inside a PDF.
"""
import html
import os
import re
import sys
from datetime import date

GUIDE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def md_link(m):
    """Link to another chapter: plain text in the PDF (build_html.py overrides this)."""
    return m.group(1)


def inline(text):
    text = html.escape(text, quote=False).replace("&amp;lt;", "&lt;").replace("&amp;gt;", "&gt;")
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)#]*\.md)(#[^)]*)?\)", lambda m: md_link(m), text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    return text


def figure(line):
    m = re.fullmatch(r"\s*!\[([^\]]*)\]\(([^)]+)\)\s*", line)
    if not m:
        return None
    return f'<figure><img src="{m.group(2)}" alt="{html.escape(m.group(1))}"><figcaption>{inline(m.group(1))}</figcaption></figure>'


def convert(md):
    out, lines, i = [], md.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        if s.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>")
            i = j + 1
            continue
        if re.fullmatch(r"-{3,}", s):
            out.append("<hr>")
            i += 1
            continue
        m = re.match(r"(#{1,4})\s+(.*)", s)
        if m:
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        fig = figure(s)
        if fig:
            out.append(fig)
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            body = [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table>")
            continue
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote>" + inline(" ".join(buf)) + "</blockquote>")
            continue
        m = re.match(r"(\d+\.|[-*])\s+(.*)", s)
        if m:
            base = len(line) - len(line.lstrip())
            tag = "ol" if m.group(1)[0].isdigit() else "ul"
            start = int(m.group(1)[:-1]) if tag == "ol" else 1
            items = []  # each item: list of raw lines, first one without its marker
            while i < len(lines):
                cur = lines[i]
                indent = len(cur) - len(cur.lstrip())
                mm = re.match(r"(\d+\.|[-*])\s+(.*)", cur.strip())
                if mm and indent - base < 2 and ("ol" if mm.group(1)[0].isdigit() else "ul") == tag:
                    items.append([mm.group(2)])
                elif cur.strip() and indent >= base + 2 and items:
                    items[-1].append(cur)
                elif not cur.strip() and items:
                    nxt = next((x for x in lines[i + 1:] if x.strip()), "")
                    nxt_indent = len(nxt) - len(nxt.lstrip())
                    nxt_item = re.match(r"(\d+\.|[-*])\s", nxt.strip()) and nxt_indent - base < 2
                    if not (nxt_indent >= base + 2 or nxt_item):
                        break
                    items[-1].append("")
                else:
                    break
                i += 1
            html_items = []
            for it in items:
                rest = [x for x in it[1:]]
                pad = min((len(x) - len(x.lstrip()) for x in rest if x.strip()), default=0)
                body = convert("\n".join([it[0]] + [x[pad:] for x in rest]))
                if body.count("<p>") == 1 and body.startswith("<p>") and body.endswith("</p>"):
                    body = body[3:-4]  # a plain item stays compact
                html_items.append("<li>" + body + "</li>")
            start_attr = f' start="{start}"' if tag == "ol" and start != 1 else ""
            out.append(f"<{tag}{start_attr}>" + "".join(html_items) + f"</{tag}>")
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#{1,4}\s|\||>|!\[|```|\d+\.\s|[-*]\s|-{3,}$)", lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


CSS = """
@page { size: A4; margin: 18mm 14mm 18mm 14mm; }
body { font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1f2328; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; page-break-after: always; }
.cover .co { color: #714B67; font-weight: 600; letter-spacing: .5px; }
.cover h1 { font-size: 28pt; border: 0; margin: 8px 0 6px; color: #1f2328; }
.cover .sub { font-size: 13pt; color: #57606a; }
.cover .meta { margin-top: 40px; color: #57606a; font-size: 10pt; }
h1 { font-size: 20pt; color: #714B67; border-bottom: 2px solid #714B67; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 14.5pt; color: #714B67; margin-top: 22px; page-break-after: avoid; }
h3 { font-size: 12pt; margin-top: 16px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 9.5pt; page-break-inside: avoid; }
th, td { border: 1px solid #d0d7de; padding: 4px 7px; vertical-align: top; text-align: left; }
th { background: #f3eef2; }
figure { margin: 8px 0 14px; page-break-inside: avoid; }
figure img, li img { max-width: 100%; border: 1px solid #d0d7de; border-radius: 3px; }
figcaption { font-size: 9pt; color: #57606a; margin-top: 3px; font-style: italic; }
blockquote { margin: 10px 0; padding: 8px 12px; background: #fff8e6; border-left: 4px solid #d4a72c; page-break-inside: avoid; }
code { background: #f6f8fa; padding: 1px 4px; border-radius: 3px; font-size: 9pt; }
pre { background: #f6f8fa; padding: 8px; font-size: 8.5pt; overflow: hidden; }
.chapter { page-break-before: always; }
@page wide { size: A4 landscape; margin: 14mm; }
figure.wide { page: wide; }
figure.wide img { max-height: 160mm; }
"""


def main():
    out_html, title, subtitle, *mds = sys.argv[1:]
    parts = []
    for n, md in enumerate(mds):
        with open(md, encoding="utf-8") as f:
            parts.append(f'<section class="{"chapter" if n else ""}">{convert(f.read())}</section>')
    today = date.today().strftime("%d-%m-%Y")
    doc = f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><base href="file://{GUIDE_DIR}/">
<title>{html.escape(title)}</title><style>{CSS}</style></head><body>
<div class="cover"><div class="co">PT Taka Turbomachinery Indonesia · Odoo 16</div><h1>{html.escape(title)}</h1>
<div class="sub">{html.escape(subtitle)}</div><div class="meta">User Guide CRM · Versi {today}</div></div>
{''.join(parts)}</body></html>"""
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(doc)


if __name__ == "__main__":
    main()
