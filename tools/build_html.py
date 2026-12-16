"""Build the guide as one browsable HTML page: user-guide-crm/index.html (uses the images/ folder).

Usage: python3 tools/build_html.py   (or keep tools/watch_html.py running to rebuild on every save)
Chapters are the *.md files listed in GROUPS; a missing file is skipped.
"""
import html
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import md2pdf  # noqa: E402

import struct

GUIDE = md2pdf.GUIDE_DIR
OUT = os.path.join(GUIDE, "index.html")

GROUPS = [
    ("Mulai", [("00-pendahuluan.md", "0", "Pendahuluan")]),
    ("Alur penjualan", [
        ("01-radar.md", "1", "Radar & Projection Plan"),
        ("02-sow-pc-sf.md", "2", "SOW, PC & SF"),
        ("03-wor-draft.md", "3", "WOR Draft"),
    ]),
    ("Eksekusi & penagihan", [
        ("04-wor.md", "4", "WOR & Project"),
        ("05-bond.md", "5", "Bond"),
        ("06-invoice.md", "6", "Invoice Plan & Penagihan"),
    ]),
    ("Logistik", [
        ("07-pi.md", "7", "Pick up Instruction (PI)"),
        ("08-di-do.md", "8", "DI & DO"),
    ]),
    ("Dokumen & pemantauan", [
        ("09-print-dokumen.md", "9", "Print Dokumen"),
        ("10-dashboard-monitoring.md", "10", "Dashboard & Monitoring"),
        ("13-monitoring-wor-sales.md", "13", "Monitoring WOR per Sales"),
        ("14-customer-survey.md", "14", "Customer Survey"),
    ]),
    ("Admin & bantuan", [
        ("11-konfigurasi.md", "11", "Konfigurasi & Master Data"),
        ("12-faq-error.md", "12", "FAQ & Pesan Error"),
    ]),
    # Disembunyikan dari index.html (hanya untuk developer / tim internal):
    # ("Demo", [
    #     ("demo/skenario-demo-crm-sales.md", "D1", "Skenario Demo CRM & Sales"),
    #     ("demo/review-akses-dev.md", "D2", "Review Akses User (dev)"),
    #     ("demo/akses-user-lokal.md", "D3", "Akses User Demo (lokal)"),
    #     ("demo/hasil-gladi-lokal.md", "D4", "Hasil Gladi (lokal)"),
    # ]),
    # ("Lampiran", [
    #     ("lampiran-rencana-video.md", "L1", "Rencana Video"),
    #     ("lampiran-catatan-temuan.md", "L2", "Catatan Temuan (IT/Admin)"),
    # ]),
]

# The real end-to-end flow, as told by the demo story in README.md
FLOW = [
    ("Projection Plan (RKAP)", "Sales", "RKAP 2026", "01-radar.md", "images/01-radar/00-projection-plan-list.png"),
    ("Radar: Prospecting → Inquiry", "Sales Engineer", "0007/RAD/1226", "01-radar.md", "images/01-radar/07-radar-form-inquiry.png"),
    ("Scope of Work", "Engineering, PPIC", "0012/SOW/1226", "02-sow-pc-sf.md", "images/02-sow-pc-sf/03-sow-form-ppic.png"),
    ("Production Cost", "Estimator, approver", "0011/PC/1226 · COGS Rp 425,6 jt", "02-sow-pc-sf.md", "images/02-sow-pc-sf/10-pc-tab-material.png"),
    ("Selling Price Form", "Sales, Manager", "0006/SF/1226 · Rp 850 jt", "02-sow-pc-sf.md", "images/02-sow-pc-sf/15-sf-after-goal-seek.png"),
    ("Quotation, SPH & Win", "Sales Engineer", "002/SPH/1226", "01-radar.md", "images/01-radar/14-radar-win.png"),
    ("WOR Draft", "Sales, Manager, PSES SPV", "26154", "03-wor-draft.md", "images/03-wor-draft/02-wor-draft-form-draft.png"),
    ("WOR & Project", "Commercial, Operasional", "WOR 26154", "04-wor.md", "images/04-wor/08-wor-in-progress.png"),
    ("Bond", "Sales, Finance", "0009/BG-SM/1226", "05-bond.md", "images/05-bond/03-bond-done.png"),
    ("Invoice", "Finance / AR", "Termin 1 · Rp 255 jt", "06-invoice.md", "images/06-invoice/03-invoice-draft.png"),
    ("Pick up Instruction", "Sales, WH Chief, Logistik", "006/PI/1226", "07-pi.md", "images/07-pi/09-pi-done.png"),
    ("Delivery Instruction & DO", "Sales, Logistik", "008/DI/1226 · 0008/DO/1226", "08-di-do.md", "images/08-di-do/10-di-done.png"),
    ("Customer Survey", "Sales Support", "Setelah WOR Closed", "14-customer-survey.md", "images/14-customer-survey/02-customer-survey-form.png"),
]

ROLES = [
    ("Sales Engineer", ["01-radar.md", "02-sow-pc-sf.md", "03-wor-draft.md", "07-pi.md", "08-di-do.md", "13-monitoring-wor-sales.md"]),
    ("Engineering / PPIC", ["02-sow-pc-sf.md"]),
    ("Estimator & approver PC/SF", ["02-sow-pc-sf.md", "00-pendahuluan.md"]),
    ("Manager Sales", ["02-sow-pc-sf.md", "03-wor-draft.md", "05-bond.md", "10-dashboard-monitoring.md", "13-monitoring-wor-sales.md"]),
    ("Commercial / Finance", ["04-wor.md", "05-bond.md", "06-invoice.md"]),
    ("WH Chief & Logistik", ["07-pi.md", "08-di-do.md"]),
    ("Sales Support", ["14-customer-survey.md", "04-wor.md"]),
    ("Admin", ["11-konfigurasi.md", "12-faq-error.md", "lampiran-catatan-temuan.md"]),
]


def chapter_id(md):
    return "bab-" + os.path.basename(md)[:-3]


def slug(text):
    """GitHub-style heading anchor, same as the links written in the .md files."""
    text = re.sub(r"<[^>]+>", "", html.unescape(text)).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def md_link(m):
    target, anchor = m.group(2), (m.group(3) or "")[1:]
    href = "#" + chapter_id(os.path.basename(target)) + ("/" + anchor if anchor else "")
    return f'<a href="{href}">{m.group(1)}</a>'


_sizes = {}


def img_size(src):
    if src not in _sizes:
        _sizes[src] = None
        path = os.path.join(GUIDE, src)
        if os.path.exists(path):
            with open(path, "rb") as f:
                head = f.read(24)
            if head[:8] == b"\x89PNG\r\n\x1a\n":  # width/height from the PNG header, no Pillow needed
                _sizes[src] = struct.unpack(">II", head[16:24])
    return _sizes[src]


def sized_img(m):
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag).group(1)
    size = img_size(src)
    extra = ' loading="lazy" decoding="async"'
    if size:
        extra += f' width="{size[0]}" height="{size[1]}"'
    return tag[:-1] + extra + ">"


def render_chapter(md, number, title):
    with open(os.path.join(GUIDE, md), encoding="utf-8") as f:
        body = md2pdf.convert(f.read())
    cid = chapter_id(md)
    toc = []

    def add_id(m):
        level, inner = m.group(1), m.group(2)
        sid = slug(inner)
        if level == "2":
            toc.append((sid, html.unescape(re.sub(r"<[^>]+>", "", inner))))
        if level == "1":
            return f'<h1 id="{cid}/{sid}">{inner}</h1>'
        return f'<h{level} id="{cid}/{sid}"><a class="anchor" href="#{cid}/{sid}" aria-label="Tautan ke bagian ini">#</a>{inner}</h{level}>'

    body = re.sub(r"<h([1-4])>(.*?)</h\1>", add_id, body)
    body = re.sub(r"<img [^>]+>", sized_img, body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return cid, toc, body


def esc(s):
    return html.escape(s, quote=True)


def build():
    md2pdf.md_link = md_link
    chapters = []  # (md, number, title, group, cid, toc, body)
    for group, items in GROUPS:
        for md, number, title in items:
            if os.path.exists(os.path.join(GUIDE, md)):
                cid, toc, body = render_chapter(md, number, title)
                chapters.append((md, number, title, group, cid, toc, body))
    known = {c[0]: c for c in chapters}

    # Sidebar
    nav = []
    for group, items in GROUPS:
        rows = [known[md] for md, _, _ in items if md in known]
        if not rows:
            continue
        nav.append(f'<div class="nav-group"><div class="nav-label">{esc(group)}</div><ul>')
        for md, number, title, _, cid, toc, _ in rows:
            subs = "".join(f'<li><a href="#{cid}/{sid}">{esc(t)}</a></li>' for sid, t in toc)
            nav.append(
                f'<li class="nav-chapter" data-chapter="{cid}"><a href="#{cid}"><span class="nav-num">{esc(number)}</span>{esc(title)}</a>'
                + (f'<ul class="nav-sub">{subs}</ul>' if subs else "") + "</li>")
        nav.append("</ul></div>")

    # Home
    with open(os.path.join(GUIDE, "README.md"), encoding="utf-8") as f:
        readme = f.read()
    story = re.search(r"## Cerita contoh.*?\n\n(>.*?)\n\n", readme, re.S)
    story_html = md2pdf.convert(story.group(1)) if story else ""
    steps = []
    for i, (title, who, doc, md, img) in enumerate(FLOW, 1):
        if md not in known:
            continue
        size = img_size(img)
        dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
        steps.append(
            f'<li class="step"><a href="#{chapter_id(md)}">'
            f'<span class="step-num">{i}</span>'
            f'<span class="step-text"><strong>{esc(title)}</strong><span class="step-who">{esc(who)}</span>'
            f'<span class="step-doc">{esc(doc)}</span><span class="step-bab">Bab {esc(known[md][1])}</span></span>'
            f'<span class="thumb"><img src="{img}" alt="" loading="lazy" decoding="async"{dims}></span></a></li>')
    roles = "".join(
        f'<tr><th scope="row">{esc(r)}</th><td>'
        + " ".join(f'<a class="chip" href="#{chapter_id(m)}">Bab {esc(known[m][1])} · {esc(known[m][2])}</a>' for m in mds if m in known)
        + "</td></tr>" for r, mds in ROLES)

    home = f"""<section class="chapter" id="home" data-title="Beranda">
<p class="kicker">PT Taka Turbomachinery Indonesia · Odoo 16</p>
<h1>User Guide CRM &amp; Sales</h1>
<p class="lead">Alur penjualan dari peluang (Radar) sampai job selesai, tertagih, barang terkirim, dan survey customer. Setiap langkah dijelaskan dengan screenshot dari sistem memakai satu cerita contoh yang sama.</p>
<div class="story">{story_html}</div>
<h2 id="home/alur">Alur end-to-end</h2>
<p>Klik langkah untuk membuka babnya. Nomor dokumen adalah data contoh yang dipakai di seluruh guide.</p>
<ol class="flow">{''.join(steps)}</ol>
<h2 id="home/peran">Mulai dari peran Anda</h2>
<div class="table-wrap"><table class="roles"><tbody>{roles}</tbody></table></div>
<p class="muted">Istilah, login, dan aturan umum (stage, Confirm, e-sign) ada di <a href="#bab-00-pendahuluan">Bab 0 Pendahuluan</a>. Kalau muncul pesan error, cari di <a href="#bab-12-faq-error">Bab 12</a>.</p>
</section>"""

    sections = [home]
    order = [("home", "Beranda")] + [(c[4], f"Bab {c[1]} · {c[2]}") for c in chapters]
    for i, (md, number, title, group, cid, toc, body) in enumerate(chapters):
        prev_id, prev_t = order[i]
        next_link = ""
        if i + 2 < len(order):
            nid, nt = order[i + 2]
            next_link = f'<a class="pager-next" href="#{nid}"><span>Berikutnya</span>{esc(nt)}</a>'
        sections.append(
            f'<section class="chapter" id="{cid}" data-title="{esc("Bab " + number + " · " + title)}" hidden>'
            f'<p class="kicker">{esc(group)}</p>{body}'
            f'<nav class="pager" aria-label="Bab lain"><a class="pager-prev" href="#{prev_id}"><span>Sebelumnya</span>{esc(prev_t)}</a>{next_link}</nav>'
            "</section>")

    page = TEMPLATE.replace("{{NAV}}", "".join(nav)).replace("{{SECTIONS}}", "\n".join(sections))
    page = page.replace("{{DATE}}", date.today().strftime("%d-%m-%Y"))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    print("HTML", OUT, f"({len(chapters)} bab)")


TEMPLATE = r"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>User Guide CRM &amp; Sales · PT Taka Turbomachinery Indonesia</title>
<style>
:root {
  --brand: #2b215f;        /* Taka logo navy */
  --brand-soft: #eceaf5;
  --ink: #1d1b26;
  --muted: #5c5a66;
  --line: #dddbe6;
  --bg: #ffffff;
  --panel: #f7f6fa;
  --note-bg: #fff7e0;      /* the one accent: notes and warnings */
  --note-line: #c98a00;
  --radius: 6px;
  --sidebar: 300px;
}
* { box-sizing: border-box; }
html { scroll-padding-top: 72px; }
body { margin: 0; font: 16px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; color: var(--ink); background: var(--bg); }
a { color: var(--brand); }
a:focus-visible, button:focus-visible, input:focus-visible { outline: 3px solid #8a7fd0; outline-offset: 2px; }

/* Top bar */
.topbar { position: sticky; top: 0; z-index: 30; display: flex; align-items: center; gap: 12px; height: 60px; padding: 0 20px; background: var(--brand); color: #fff; }
.topbar .brand { color: #fff; text-decoration: none; font-weight: 700; letter-spacing: .2px; white-space: nowrap; }
.topbar .brand span { font-weight: 400; opacity: .8; }
.menu-btn { display: none; background: none; border: 1px solid rgba(255,255,255,.5); color: #fff; border-radius: var(--radius); padding: 6px 10px; font: inherit; cursor: pointer; min-height: 40px; }
.search { margin-left: auto; position: relative; width: min(420px, 50vw); }
.search input { width: 100%; height: 40px; border-radius: var(--radius); border: 0; padding: 0 12px; font: inherit; font-size: 15px; }
.results { position: absolute; top: 46px; right: 0; width: min(560px, 92vw); max-height: 70vh; overflow: auto; background: #fff; color: var(--ink); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: 0 12px 32px rgba(29,27,38,.18); padding: 6px; }
.results a { display: block; padding: 8px 10px; border-radius: 4px; text-decoration: none; color: var(--ink); }
.results a:hover, .results a.active { background: var(--brand-soft); }
.results small { display: block; color: var(--muted); }
.results .empty { padding: 10px; color: var(--muted); }

/* Layout */
.layout { display: grid; grid-template-columns: var(--sidebar) minmax(0, 1fr); }
.sidebar { position: sticky; top: 60px; height: calc(100vh - 60px); overflow-y: auto; border-right: 1px solid var(--line); background: var(--panel); padding: 18px 12px 40px; }
.nav-home { display: block; padding: 8px 10px; margin-bottom: 8px; font-weight: 600; text-decoration: none; color: var(--ink); border-radius: var(--radius); }
.nav-group { margin-top: 14px; }
.nav-label { font-size: 12px; font-weight: 600; color: var(--muted); padding: 0 10px 4px; }
.sidebar ul { list-style: none; margin: 0; padding: 0; }
.nav-chapter > a { display: flex; gap: 10px; align-items: baseline; padding: 7px 10px; border-radius: var(--radius); text-decoration: none; color: var(--ink); min-height: 36px; }
.nav-chapter > a:hover, .nav-home:hover { background: var(--brand-soft); }
.nav-num { min-width: 22px; font-variant-numeric: tabular-nums; color: var(--muted); font-size: 14px; }
.nav-chapter.current > a, .nav-home.current { background: var(--brand); color: #fff; font-weight: 600; }
.nav-chapter.current .nav-num { color: #fff; }
.nav-sub { display: none; margin: 4px 0 8px 32px !important; border-left: 2px solid var(--line); }
.nav-chapter.current .nav-sub { display: block; }
.nav-sub a { display: block; padding: 4px 10px; font-size: 14px; color: var(--muted); text-decoration: none; }
.nav-sub a:hover { color: var(--brand); }
.nav-sub a.here { color: var(--brand); font-weight: 600; border-left: 2px solid var(--brand); margin-left: -2px; }

main { min-width: 0; padding: 32px clamp(18px, 4vw, 56px) 80px; }
.chapter { max-width: 980px; }
.kicker { margin: 0 0 4px; font-size: 14px; color: var(--muted); }
h1 { font-size: clamp(28px, 3.2vw, 38px); line-height: 1.2; margin: 0 0 18px; color: var(--brand); }
h2 { font-size: 24px; line-height: 1.3; margin: 44px 0 12px; padding-top: 16px; border-top: 1px solid var(--line); }
h3 { font-size: 19px; margin: 28px 0 8px; }
h4 { font-size: 16px; margin: 22px 0 6px; }
h2, h3, h4 { position: relative; }
.anchor { position: absolute; left: -22px; opacity: 0; text-decoration: none; color: var(--muted); font-weight: 400; }
h2:hover .anchor, h3:hover .anchor, h4:hover .anchor, .anchor:focus { opacity: 1; }
p, li { max-width: 78ch; }
.lead { font-size: 19px; color: var(--muted); max-width: 70ch; }
.muted { color: var(--muted); }
hr { border: 0; border-top: 1px solid var(--line); margin: 28px 0; }
code { background: var(--panel); border: 1px solid var(--line); border-radius: 4px; padding: 1px 5px; font-size: .88em; }
pre { background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); padding: 12px; overflow-x: auto; font-size: 13px; line-height: 1.35; }
blockquote { margin: 18px 0; padding: 12px 16px; background: var(--note-bg); border: 1px solid #f0d58a; border-radius: var(--radius); max-width: 78ch; }
.story blockquote { background: var(--brand-soft); border-color: #d3cfe8; font-size: 15.5px; }
.table-wrap { overflow-x: auto; margin: 12px 0 18px; }
table { border-collapse: collapse; width: 100%; font-size: 15px; }
th, td { border: 1px solid var(--line); padding: 7px 10px; text-align: left; vertical-align: top; }
thead th { background: var(--panel); }

figure { margin: 18px 0 26px; }
figure img { display: block; max-width: 100%; height: auto; border: 1px solid var(--line); border-radius: var(--radius); cursor: zoom-in; background: #fff; }
li img { max-width: 100%; height: auto; border: 1px solid var(--line); border-radius: var(--radius); cursor: zoom-in; margin: 8px 0; }
figcaption { margin-top: 6px; font-size: 14px; color: var(--muted); }

/* Home: flow */
.flow { list-style: none; padding: 0; margin: 18px 0 8px; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 14px; counter-reset: s; }
.step a { display: grid; grid-template-columns: 36px 1fr; grid-template-rows: auto auto; gap: 4px 12px; height: 100%; padding: 14px; border: 1px solid var(--line); border-radius: var(--radius); text-decoration: none; color: var(--ink); background: #fff; }
.step a:hover { border-color: var(--brand); }
.step-num { grid-row: 1 / 3; width: 32px; height: 32px; border-radius: 50%; background: var(--brand); color: #fff; display: grid; place-items: center; font-weight: 700; font-size: 15px; }
.step-text { display: flex; flex-direction: column; gap: 1px; }
.step-who, .step-bab { font-size: 14px; color: var(--muted); }
.step-doc { font-size: 14px; font-variant-numeric: tabular-nums; }
.thumb { grid-column: 2; display: block; height: 130px; overflow: hidden; border: 1px solid var(--line); border-radius: 4px; margin-top: 8px; background: #fff; }
.thumb img { display: block; width: 200%; max-width: none; height: auto; }   /* top-left of the screen, at a readable zoom */
.roles th { width: 30%; white-space: nowrap; background: var(--panel); }
.chip { display: inline-block; margin: 3px 4px 3px 0; padding: 3px 9px; border: 1px solid var(--line); border-radius: var(--radius); text-decoration: none; font-size: 14px; background: #fff; }
.chip:hover { border-color: var(--brand); }

.pager { display: flex; gap: 12px; justify-content: space-between; margin-top: 56px; padding-top: 20px; border-top: 1px solid var(--line); }
.pager a { flex: 1; max-width: 48%; padding: 12px 14px; border: 1px solid var(--line); border-radius: var(--radius); text-decoration: none; }
.pager a:hover { border-color: var(--brand); }
.pager span { display: block; font-size: 13px; color: var(--muted); }
.pager-next { margin-left: auto; text-align: right; }
.footer { margin-top: 40px; font-size: 13px; color: var(--muted); }

/* Lightbox */
dialog.lightbox { border: 0; padding: 0; background: transparent; max-width: 96vw; max-height: 96vh; }
dialog.lightbox::backdrop { background: rgba(20,18,30,.82); }
dialog.lightbox img { display: block; max-width: 96vw; max-height: 88vh; background: #fff; border-radius: 4px; }
dialog.lightbox p { color: #fff; margin: 8px 0 0; font-size: 14px; }
dialog.lightbox button { position: fixed; top: 14px; right: 18px; font: inherit; background: #fff; border: 0; border-radius: var(--radius); padding: 8px 14px; cursor: pointer; }

@media (max-width: 900px) {
  .layout { grid-template-columns: 1fr; }
  .menu-btn { display: inline-block; }
  .sidebar { position: fixed; z-index: 25; left: 0; top: 60px; width: min(320px, 86vw); transform: translateX(-105%); transition: transform .2s ease; box-shadow: 8px 0 24px rgba(29,27,38,.18); }
  .sidebar.open { transform: none; }
  .topbar .brand span { display: none; }
  .anchor { display: none; }
}
@media (prefers-reduced-motion: reduce) { .sidebar { transition: none; } }
@media print {
  .topbar, .sidebar, .pager, dialog { display: none !important; }
  .layout { display: block; }
  main { padding: 0; }
  .chapter[hidden] { display: block !important; }
  .chapter { break-before: page; max-width: none; }
  figure, table { break-inside: avoid; }
}
</style>
</head>
<body>
<header class="topbar">
  <button class="menu-btn" aria-expanded="false" aria-controls="sidebar">Menu</button>
  <a class="brand" href="#home">Taka CRM &amp; Sales <span>· User Guide</span></a>
  <div class="search" role="search">
    <input id="q" type="search" placeholder="Cari menu, tombol, atau pesan error…" aria-label="Cari di user guide" autocomplete="off">
    <div class="results" id="results" hidden></div>
  </div>
</header>
<div class="layout">
  <nav class="sidebar" id="sidebar" aria-label="Daftar bab">
    <a class="nav-home" href="#home">Beranda &amp; alur</a>
    {{NAV}}
  </nav>
  <main id="main" tabindex="-1">
    {{SECTIONS}}
    <p class="footer">Data contoh: PT Demo Energi Nusantara (database lokal). Dibuat dari folder user-guide-crm, versi {{DATE}}.</p>
  </main>
</div>
<dialog class="lightbox" id="lightbox" aria-label="Gambar diperbesar">
  <button type="button" id="lb-close">Tutup (Esc)</button>
  <img id="lb-img" alt="">
  <p id="lb-cap"></p>
</dialog>
<script>
(function () {
  const sections = [...document.querySelectorAll('.chapter')];
  const sidebar = document.getElementById('sidebar');
  const menuBtn = document.querySelector('.menu-btn');

  function show(hash) {
    const raw = decodeURIComponent((hash || '#home').slice(1)) || 'home';
    const chapterId = raw.split('/')[0];
    const target = document.getElementById(chapterId) ? chapterId : 'home';
    sections.forEach(s => { s.hidden = s.id !== target; });
    document.querySelectorAll('.nav-chapter').forEach(li => li.classList.toggle('current', li.dataset.chapter === target));
    document.querySelector('.nav-home').classList.toggle('current', target === 'home');
    const sec = document.getElementById(target);
    document.title = sec.dataset.title + ' · User Guide CRM & Sales Taka';
    const anchor = raw.includes('/') ? document.getElementById(raw) : null;
    if (anchor) anchor.scrollIntoView(); else window.scrollTo(0, 0);
    document.querySelectorAll('.nav-sub a').forEach(a => a.classList.toggle('here', a.getAttribute('href') === '#' + raw));
    closeMenu();
  }
  window.addEventListener('hashchange', () => { show(location.hash); spy(); });
  show(location.hash);

  // Scroll spy: highlight the section being read and keep it visible in the sidebar
  function spy() {
    const sec = sections.find(s => !s.hidden);
    if (!sec) return;
    let current = null;
    for (const h of sec.querySelectorAll('h2[id]')) {
      if (h.getBoundingClientRect().top <= 110) current = h; else break;
    }
    const target = current ? '#' + current.id : null;
    let active = null;
    document.querySelectorAll('.nav-sub a').forEach(a => {
      const on = a.getAttribute('href') === target;
      a.classList.toggle('here', on);
      if (on) active = a;
    });
    if (active) {
      const box = sidebar.getBoundingClientRect(), r = active.getBoundingClientRect();
      if (r.top < box.top + 48) sidebar.scrollTop -= box.top + 48 - r.top;
      else if (r.bottom > box.bottom - 48) sidebar.scrollTop += r.bottom - (box.bottom - 48);
    }
  }
  let spyQueued = false;
  window.addEventListener('scroll', () => {
    if (spyQueued) return;
    spyQueued = true;
    requestAnimationFrame(() => { spyQueued = false; spy(); });
  }, { passive: true });
  spy();

  // Mobile menu
  function closeMenu() { sidebar.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); }
  menuBtn.addEventListener('click', () => {
    const open = !sidebar.classList.contains('open');
    sidebar.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    if (open) sidebar.querySelector('a').focus();
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && sidebar.classList.contains('open')) { closeMenu(); menuBtn.focus(); }
  });

  // Search over headings and paragraphs of every chapter
  const index = [];
  sections.forEach(sec => {
    const chapter = sec.dataset.title;
    let anchor = sec.id, heading = chapter;
    sec.querySelectorAll('h1, h2, h3, h4, p, li, td, figcaption').forEach(el => {
      if (/^H[1-4]$/.test(el.tagName)) { anchor = el.id || anchor; heading = el.textContent.replace(/^#/, '').trim(); }
      const text = el.textContent.replace(/\s+/g, ' ').trim();
      if (text) index.push({ chapter, heading, anchor, text, isHead: /^H/.test(el.tagName) });
    });
  });
  const q = document.getElementById('q'), results = document.getElementById('results');
  let active = -1;
  function render() {
    const term = q.value.trim().toLowerCase();
    active = -1;
    if (term.length < 2) { results.hidden = true; return; }
    const seen = new Set(), hits = [];
    for (const row of index) {
      if (!row.text.toLowerCase().includes(term)) continue;
      const key = row.anchor;
      if (seen.has(key)) continue;
      seen.add(key);
      const i = row.text.toLowerCase().indexOf(term);
      const snippet = row.isHead ? '' : (i > 40 ? '…' : '') + row.text.slice(Math.max(0, i - 40), i + 80) + '…';
      hits.push({ ...row, snippet });
      if (hits.length >= 30) break;
    }
    results.innerHTML = hits.length
      ? hits.map(h => `<a href="#${h.anchor}"><strong></strong><small></small></a>`).join('')
      : '<div class="empty">Tidak ditemukan. Coba kata lain, mis. nama menu atau tombol.</div>';
    [...results.querySelectorAll('a')].forEach((a, n) => {
      a.querySelector('strong').textContent = hits[n].heading;
      a.querySelector('small').textContent = hits[n].chapter + (hits[n].snippet ? ' — ' + hits[n].snippet : '');
    });
    results.hidden = false;
  }
  q.addEventListener('input', render);
  q.addEventListener('keydown', e => {
    const links = [...results.querySelectorAll('a')];
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      active = (active + (e.key === 'ArrowDown' ? 1 : -1) + links.length) % links.length;
      links.forEach((a, n) => a.classList.toggle('active', n === active));
    } else if (e.key === 'Enter' && links.length) {
      location.hash = links[Math.max(active, 0)].getAttribute('href'); results.hidden = true; q.blur();
    } else if (e.key === 'Escape') { results.hidden = true; }
  });
  results.addEventListener('click', () => { results.hidden = true; });
  document.addEventListener('click', e => { if (!e.target.closest('.search')) results.hidden = true; });

  // Lightbox
  const lb = document.getElementById('lightbox'), lbImg = document.getElementById('lb-img'), lbCap = document.getElementById('lb-cap');
  let opener = null;
  document.addEventListener('click', e => {
    const img = e.target.closest('main figure img, main li img');
    if (!img) return;
    opener = img;
    lbImg.src = img.currentSrc || img.src; lbImg.alt = img.alt;
    lbCap.textContent = img.alt;
    lb.showModal();
  });
  document.getElementById('lb-close').addEventListener('click', () => lb.close());
  lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
  lb.addEventListener('close', () => { if (opener) opener.focus(); });
  document.querySelectorAll('main figure img, main li img').forEach(img => { img.tabIndex = 0; });
  document.addEventListener('keydown', e => {
    if (e.key === 'Enter' && document.activeElement.matches('main figure img, main li img')) document.activeElement.click();
  });
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
