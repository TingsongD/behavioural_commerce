#!/usr/bin/env python3
"""Build Amazon KDP 6x9 Paperback Interior PDF + exact-spine Full-Wrap Cover PDF.

Usage:
  python3 scripts/build_paperback.py [--paper white|cream|premium_color] [--pages N]

Outputs (in book/paperback/):
  - hijacking-free-will-interior-6x9.pdf   (6.0" x 9.0", mirrored KDP gutter margins, <= 828 pp, even pages)
  - hijacking-free-will-cover-6x9.pdf      (300 DPI full-wrap cover PDF: Back + Spine + Front + 0.125" bleed)
  - cover-preview-6x9.png                  (Flat visual preview of the full-wrap cover)
"""
import argparse
import base64
import html as html_mod
import io
import json
import os
import posixpath
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from PIL import Image, ImageFilter, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPUB_PATH = os.path.join(ROOT, "book", "ebook", "build", "hijacking-free-will.epub")
COVER_SRC = os.path.join(ROOT, "book", "ebook", "cover.jpg")
SETTINGS_PATH = os.path.join(ROOT, "book", "ebook", "settings.json")
OUT_DIR = os.path.join(ROOT, "book", "paperback")
TMP_DIR = os.path.join(OUT_DIR, "_tmp")

# Official Amazon KDP 2026 paperback per-page thickness constants (inches/page)
KDP_PAPER_THICKNESS = {
    "white": 0.002252,         # B&W White / Standard Color (max 828 pp B&W, 600 pp std color)
    "cream": 0.002500,         # B&W Cream (max 776 pp)
    "premium_color": 0.002347, # Premium Color (max 828 pp)
}
KDP_MAX_PAGES = {"white": 828, "cream": 776, "premium_color": 828}
CHROME = "/usr/bin/google-chrome"


def extract_epub_content(epub_path):
    """Read spine XHTML sections, TOC, and media directly from the verified final EPUB."""
    files = {}
    with zipfile.ZipFile(epub_path, "r") as z:
        for name in z.namelist():
            files[name] = z.read(name)

    opf = ET.fromstring(files["EPUB/content.opf"].decode("utf-8"))
    ns = {"opf": "http://www.idpf.org/2007/opf"}
    manifest = {
        el.attrib["id"]: el.attrib["href"]
        for el in opf.findall(".//opf:manifest/opf:item", ns)
    }

    sections = []
    for itemref in opf.findall(".//opf:spine/opf:itemref", ns):
        href = manifest.get(itemref.attrib["idref"], "")
        full_path = posixpath.normpath(posixpath.join("EPUB", href))
        if full_path not in files or full_path in ("EPUB/nav.xhtml", "EPUB/text/cover.xhtml"):
            continue
        raw = files[full_path].decode("utf-8", errors="replace")
        body_m = re.search(r"<body[^>]*>(.*)</body>", raw, re.S | re.I)
        body = body_m.group(1) if body_m else raw
        base_dir = posixpath.dirname(full_path)

        # Inline all images cleanly via file:// paths written into TMP_DIR/media
        def repl_src(m):
            val = m.group(2)
            if val.startswith(("http://", "https://", "data:")):
                return m.group(0)
            resolved = posixpath.normpath(posixpath.join(base_dir, val))
            if resolved in files:
                out_img = os.path.join(TMP_DIR, "media", os.path.basename(resolved))
                os.makedirs(os.path.dirname(out_img), exist_ok=True)
                if not os.path.exists(out_img):
                    open(out_img, "wb").write(files[resolved])
                return f'src="file://{out_img}"'
            return m.group(0)

        body = re.sub(r'\bsrc=(["\'])([^"\']+)\1', repl_src, body)

        # Separate body prose from Pandoc EPUB3 footnote <aside epub:type="footnote"> blocks
        asides = re.findall(r'<aside\b[^>]*epub:type="footnote"[^>]*>.*?</aside>', body, re.S | re.I)
        body_no_notes = re.sub(r'<aside\b[^>]*epub:type="footnote"[^>]*>.*?</aside>', "", body, flags=re.S | re.I)
        # Remove backlink anchors from footnotes for clean print endnotes
        notes_html = ""
        if asides:
            items = []
            for a in asides:
                inner = re.sub(r"^<aside[^>]*>|</aside>$", "", a, flags=re.S | re.I).strip()
                inner = re.sub(r'<a[^>]*class="footnote-back"[^>]*>(.*?)</a>', r"<strong>\1</strong>", inner, flags=re.S | re.I)
                items.append(f'<div class="endnote-item">{inner}</div>')
            notes_html = (
                '<div class="chapter-notes">'
                '<div class="chapter-notes-title">Chapter Notes &amp; References</div>'
                + "\n".join(items)
                + "</div>"
            )

        # Convert footnote-ref links into crisp superscript numbers without blue link underlines
        body_no_notes = re.sub(
            r'<a[^>]*class="footnote-ref"[^>]*>(.*?)</a>',
            r'<sup class="fn-num">\1</sup>',
            body_no_notes,
            flags=re.S | re.I,
        )

        # Strip external anchor styling while keeping readable text
        title_m = re.search(r"<h1[^>]*>(.*?)</h1>", body_no_notes, re.S | re.I)
        title = html_mod.unescape(re.sub(r"<[^>]+>", "", title_m.group(1))).strip() if title_m else os.path.basename(href)
        is_part = title.startswith("Part ")
        is_titlepage = "title_page.xhtml" in href
        is_copyright = "ch001.xhtml" in href and ("Copyright" in raw or "©" in raw)

        # Place chapter notes cleanly inside the section
        if notes_html:
            if "</section>" in body_no_notes:
                idx = body_no_notes.rfind("</section>")
                combined = body_no_notes[:idx] + notes_html + body_no_notes[idx:]
            else:
                combined = body_no_notes + notes_html
        else:
            combined = body_no_notes

        sections.append({
            "href": href,
            "title": title,
            "html": combined,
            "is_part": is_part,
            "is_titlepage": is_titlepage,
            "is_copyright": is_copyright,
        })

    return sections


def render_interior_pdf(sections, settings, body_pt=9.1, line_height=1.34, notes_pt=6.8, add_trailing_blank=False):
    """Build print-ready 6x9 interior HTML and compile via Chrome 158 CSS Paged Media."""
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(TMP_DIR, exist_ok=True)

    # Build clean print TOC from chapters & parts
    toc_rows = []
    for s in sections:
        if s["is_titlepage"] or s["is_copyright"]:
            continue
        cls = "toc-part" if s["is_part"] else "toc-ch"
        toc_rows.append(f'<div class="{cls}">{html_mod.escape(s["title"])}</div>')

    front_html = f"""
    <section class="front-page half-title">
      <div class="ht-title">{html_mod.escape(settings['title'])}</div>
    </section>
    <section class="front-page full-title">
      <div class="ft-title">{html_mod.escape(settings['title'])}</div>
      <div class="ft-rule"></div>
      <div class="ft-sub">{html_mod.escape(settings['subtitle'])}</div>
      <div class="ft-author">{html_mod.escape(settings['author'].upper())}</div>
      <div class="ft-pub">{html_mod.escape(settings.get('publisher', settings['author']))} · {settings.get('year', 2026)}</div>
    </section>
    <section class="front-page copyright-page">
      <div class="cp-block">
        <p><strong>{html_mod.escape(settings['title'])}</strong><br/>{html_mod.escape(settings['subtitle'])}</p>
        <p>Copyright © {settings.get('year', 2026)} by {html_mod.escape(settings['author'])}. All rights reserved.</p>
        <p>No part of this publication may be reproduced, distributed, or transmitted in any form or by any means without prior written permission of the publisher, except in the case of brief quotations embodied in critical reviews and certain other noncommercial uses permitted by copyright law.</p>
        <p>First Paperback Edition, {settings.get('year', 2026)}.</p>
        <p>Published by {html_mod.escape(settings.get('publisher', settings['author']))}.</p>
        <p>Every study, replication, meta-analysis, and regulatory citation in this volume has been verified against published scholarly and official records. This book is for informational and educational purposes and does not constitute legal, medical, or financial advice.</p>
      </div>
    </section>
    <section class="toc-page">
      <h1 class="toc-heading">Contents</h1>
      <div class="toc-cols">{''.join(toc_rows)}</div>
    </section>
    """

    body_parts = []
    for s in sections:
        if s["is_titlepage"] or s["is_copyright"]:
            continue
        if s["is_part"]:
            body_parts.append(
                f'<section class="part-divider"><div class="part-label">{html_mod.escape(s["title"])}</div></section>'
            )
        else:
            body_parts.append(f'<div class="chapter-wrap">{s["html"]}</div>')

    if add_trailing_blank:
        body_parts.append('<section class="trailing-blank">&nbsp;</section>')

    book_title_css = settings["title"].upper().replace('"', '\\"')
    author_css = settings["author"].upper().replace('"', '\\"')

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>{html_mod.escape(settings['title'])}</title>
<style>
  @page {{
    size: 6in 9in;
    margin-top: 0.58in;
    margin-bottom: 0.58in;
    @bottom-center {{
      content: counter(page);
      font-family: "Liberation Serif", serif;
      font-size: 8.5pt;
      color: #222;
    }}
  }}
  /* KDP 701-828 pages requires >= 0.875in inside gutter; using 0.90in inside, 0.48in outside */
  @page :right {{
    margin-left: 0.90in;
    margin-right: 0.48in;
    @top-right {{
      content: "{book_title_css}";
      font-family: "Liberation Sans", sans-serif;
      font-size: 7.2pt;
      letter-spacing: 0.12em;
      color: #555;
    }}
  }}
  @page :left {{
    margin-left: 0.48in;
    margin-right: 0.90in;
    @top-left {{
      content: "{author_css}";
      font-family: "Liberation Sans", sans-serif;
      font-size: 7.2pt;
      letter-spacing: 0.12em;
      color: #555;
    }}
  }}
  @page front {{
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}
  @page partpage {{
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 0;
    font-family: "Liberation Serif", serif;
    font-size: {body_pt}pt;
    line-height: {line_height};
    color: #111;
    text-align: justify;
    hyphens: auto;
    -webkit-hyphens: auto;
  }}

  .front-page {{ page: front; break-after: page; }}
  .half-title {{ display: flex; align-items: center; justify-content: center; height: 7.5in; text-align: center; }}
  .ht-title {{ font-size: 20pt; font-weight: bold; letter-spacing: 0.04em; }}

  .full-title {{ display: flex; flex-direction: column; align-items: center; justify-content: center; height: 7.5in; text-align: center; padding: 0 0.3in; }}
  .ft-title {{ font-size: 26pt; font-weight: bold; letter-spacing: 0.03em; line-height: 1.15; }}
  .ft-rule {{ width: 1.2in; height: 1.5pt; background: #111; margin: 0.22in 0; }}
  .ft-sub {{ font-size: 12pt; font-style: italic; line-height: 1.4; color: #333; max-width: 3.8in; }}
  .ft-author {{ margin-top: 1.2in; font-family: "Liberation Sans", sans-serif; font-size: 11pt; font-weight: bold; letter-spacing: 0.22em; }}
  .ft-pub {{ margin-top: 1.8in; font-size: 8.5pt; color: #444; }}

  .copyright-page {{ display: flex; flex-direction: column; justify-content: flex-end; height: 7.6in; text-align: left; hyphens: none; }}
  .cp-block {{ font-size: 8pt; line-height: 1.45; color: #333; }}
  .cp-block p {{ margin: 0 0 8pt; }}

  .toc-page {{ page: front; break-after: page; text-align: left; hyphens: none; }}
  .toc-heading {{ font-size: 17pt; font-weight: bold; border-bottom: 1pt solid #222; padding-bottom: 5pt; margin: 0 0 12pt; }}
  .toc-cols {{ column-count: 1; }}
  .toc-part {{ font-family: "Liberation Sans", sans-serif; font-size: 7.8pt; font-weight: bold; text-transform: uppercase; letter-spacing: 0.08em; color: #444; margin-top: 9pt; margin-bottom: 2pt; }}
  .toc-ch {{ font-size: 9pt; line-height: 1.38; margin-bottom: 2pt; padding-left: 8pt; }}

  .part-divider {{
    page: partpage;
    break-before: page;
    break-after: page;
    display: flex;
    align-items: center;
    justify-content: center;
    height: 7.4in;
    text-align: center;
    hyphens: none;
  }}
  .part-label {{
    font-size: 19pt;
    font-weight: bold;
    letter-spacing: 0.04em;
    border-top: 1pt solid #222;
    border-bottom: 1pt solid #222;
    padding: 14pt 18pt;
  }}

  .chapter-wrap {{ break-before: page; }}
  h1 {{
    font-size: 16pt;
    line-height: 1.2;
    font-weight: bold;
    text-align: left;
    hyphens: none;
    margin: 0.12in 0 0.16in;
    padding-bottom: 6pt;
    border-bottom: 0.75pt solid #333;
    break-after: avoid;
  }}
  h2 {{
    font-size: 11.2pt;
    line-height: 1.25;
    font-weight: bold;
    text-align: left;
    hyphens: none;
    margin: 11pt 0 3.5pt;
    break-after: avoid;
  }}
  h3 {{
    font-size: 9.8pt;
    font-weight: bold;
    text-align: left;
    hyphens: none;
    margin: 8pt 0 2.5pt;
    break-after: avoid;
  }}
  p {{
    margin: 0 0 4.5pt;
    orphans: 2;
    widows: 2;
  }}
  ul, ol {{
    margin: 3pt 0 5pt 15pt;
    padding: 0;
  }}
  li {{ margin-bottom: 2pt; }}
  a {{ color: #111; text-decoration: none; }}
  .fn-num {{
    font-family: "Liberation Sans", sans-serif;
    font-size: 6.2pt;
    vertical-align: super;
    line-height: 0;
    margin-left: 0.5pt;
  }}
  blockquote {{
    margin: 6pt 10pt;
    padding: 4pt 8pt;
    border-left: 1.5pt solid #555;
    font-style: italic;
  }}

  figure, .float {{
    margin: 8pt 0;
    padding: 5pt;
    border: 0.5pt solid #bbb;
    text-align: center;
    break-inside: avoid;
  }}
  figure img, img {{
    max-width: 100%;
    max-height: 3.15in;
    width: auto;
    height: auto;
    display: block;
    margin: 0 auto;
  }}
  figcaption {{
    font-family: "Liberation Sans", sans-serif;
    font-size: 7.2pt;
    line-height: 1.3;
    color: #333;
    text-align: left;
    margin-top: 4pt;
    hyphens: none;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 7pt 0;
    font-family: "Liberation Sans", sans-serif;
    font-size: 7.1pt;
    line-height: 1.25;
    text-align: left;
    hyphens: none;
  }}
  thead {{ display: table-header-group; }}
  tr {{ break-inside: avoid; }}
  th, td {{
    border: 0.5pt solid #888;
    padding: 3pt 4pt;
    vertical-align: top;
  }}
  th {{
    background: #ececec;
    font-weight: bold;
  }}

  .chapter-notes {{
    margin-top: 10pt;
    padding-top: 6pt;
    border-top: 0.75pt solid #444;
    column-count: 2;
    column-gap: 0.18in;
    font-family: "Liberation Sans", sans-serif;
    font-size: {notes_pt}pt;
    line-height: 1.22;
    text-align: left;
    hyphens: none;
    overflow-wrap: anywhere;
    color: #222;
  }}
  .chapter-notes-title {{
    column-span: all;
    font-weight: bold;
    font-size: 8pt;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 4pt;
  }}
  .endnote-item {{ margin-bottom: 2.2pt; }}
  .endnote-item p {{ margin: 0; }}

  .trailing-blank {{ page: front; break-before: page; }}
</style>
</head>
<body>
{front_html}
{''.join(body_parts)}
</body>
</html>"""

    html_path = os.path.join(TMP_DIR, "interior.html")
    pdf_path = os.path.join(OUT_DIR, "hijacking-free-will-interior-6x9.pdf")
    open(html_path, "w", encoding="utf-8").write(full_html)

    cmd = [
        CHROME,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    info = subprocess.check_output(["pdfinfo", pdf_path], text=True)
    m = re.search(r"Pages:\s+(\d+)", info)
    pages = int(m.group(1))
    return pdf_path, pages


def build_front_panel_png(dpi=300):
    """Prepare the crisp 300 DPI front cover image sized to 6.125" x 9.25" (6x9 + 0.125" bleed on top/bottom/right)."""
    im = Image.open(COVER_SRC).convert("RGB")
    w, h = im.size  # 1600 x 2560 (ebook 1:1.6 padded from original 1:1.4906)
    # Trim excess top/bottom ebook-ratio padding (~96px top, ~68px bottom) back to clean 6x9 proportions (~1600x2396)
    im_6x9 = im.crop((0, 96, w, h - 68))
    # Target front panel width = 6.0" + 0.125" right bleed = 6.125" = 1838 px
    # Target front panel height = 9.0" + 0.25" top/bot bleed = 9.25" = 2775 px
    # Add 0.125" (38 px) mirrored bleed on top, bottom, and right while keeping left edge flush at spine fold!
    trim_w = int(round(6.0 * dpi))      # 1800 px
    trim_h = int(round(9.0 * dpi))      # 2700 px
    bleed_px = int(round(0.125 * dpi))  # 38 px

    front_trim = im_6x9.resize((trim_w, trim_h), Image.LANCZOS).filter(
        ImageFilter.UnsharpMask(radius=1.0, percent=45, threshold=2)
    )
    panel = Image.new("RGB", (trim_w + bleed_px, trim_h + 2 * bleed_px))
    panel.paste(front_trim, (0, bleed_px))
    # Top bleed (mirrored seamless turquoise)
    panel.paste(ImageOps.flip(front_trim.crop((0, 0, trim_w, bleed_px))), (0, 0))
    # Bottom bleed (mirrored seamless forest green)
    panel.paste(ImageOps.flip(front_trim.crop((0, trim_h - bleed_px, trim_w, trim_h))), (0, bleed_px + trim_h))
    # Right bleed (mirrored horizontally seamless edge)
    right_strip = ImageOps.mirror(panel.crop((trim_w - bleed_px, 0, trim_w, panel.height)))
    panel.paste(right_strip, (trim_w, 0))

    out_png = os.path.join(TMP_DIR, "front_panel_300dpi.png")
    panel.save(out_png, "PNG")
    return out_png


def build_cover_pdf(page_count, paper_type, settings):
    """Build exact-dimension 300 DPI Amazon KDP 6x9 full-wrap paperback cover PDF."""
    thickness = KDP_PAPER_THICKNESS[paper_type]
    bleed = 0.125
    trim_w = 6.0
    trim_h = 9.0
    spine_w = round(page_count * thickness, 4)
    full_w = round(bleed + trim_w + spine_w + trim_w + bleed, 4)
    full_h = round(bleed + trim_h + bleed, 4)  # 9.25 in

    front_png = build_front_panel_png(dpi=300)

    # KDP Barcode clear zone: 2.0" x 1.2", 0.25" up from bottom trim and 0.25" left of spine fold
    # In back-cover panel coordinates (0 .. 6.125 in wide, 0 .. 9.25 in tall):
    # Spine left edge is at x = 6.125 in; bottom trim is at y = 9.125 in.
    # Barcode box: right = 6.125 - 0.25 = 5.875 in (so left = 3.875 in), bottom = 9.125 - 0.25 = 8.875 in (top = 7.675 in)

    # Spine typography sizing adapts cleanly to spine width
    spine_title_pt = min(23.0, max(11.0, spine_w * 14.5))
    spine_author_pt = min(13.0, max(8.5, spine_w * 8.5))

    cover_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>
  @page {{
    size: {full_w}in {full_h}in;
    margin: 0;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {full_w}in;
    height: {full_h}in;
    overflow: hidden;
    background: #73e3e7;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  .wrap {{
    position: relative;
    width: {full_w}in;
    height: {full_h}in;
    overflow: hidden;
  }}

  /* Seamless Wonderland Turquoise sky + storybook forest-green base across Back + Spine */
  .back-and-spine-bg {{
    position: absolute;
    left: 0;
    top: 0;
    width: {bleed + trim_w + spine_w + 0.02:.4f}in;
    height: {full_h}in;
    background: linear-gradient(180deg,
      #77e6ea 0%,
      #73e3e7 85.4%,
      #1a4f30 85.9%,
      #144226 92%,
      #1a5430 100%);
  }}
  /* Subtle vintage cotton paper grain over back & spine */
  .paper-grain {{
    position: absolute;
    left: 0;
    top: 0;
    width: {bleed + trim_w + spine_w}in;
    height: {full_h}in;
    opacity: 0.045;
    background-image: radial-gradient(#000 0.6px, transparent 0.6px);
    background-size: 6px 6px;
  }}

  /* Front Cover (Right Panel: starts at x = 0.125 + 6.0 + spine_w) */
  .front-panel {{
    position: absolute;
    left: {bleed + trim_w + spine_w:.4f}in;
    top: 0;
    width: {trim_w + bleed:.4f}in;
    height: {full_h}in;
  }}
  .front-panel img {{
    width: 100%;
    height: 100%;
    display: block;
    object-fit: fill;
  }}

  /* Back Cover (Left Panel: trim area x = 0.125..6.125, y = 0.125..9.125; safe text area x = 0.625..5.625) */
  .back-frame {{
    position: absolute;
    left: 0.44in;
    top: 0.44in;
    width: 5.37in;
    height: 6.96in;
    border: 1.1pt solid rgba(20, 20, 20, 0.34);
    border-radius: 3pt;
    pointer-events: none;
  }}
  .back-content {{
    position: absolute;
    left: 0.66in;
    top: 0.68in;
    width: 4.93in;
    height: 6.52in;
    font-family: "Liberation Serif", serif;
    color: #141414;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .back-kicker {{
    font-family: "Liberation Sans", sans-serif;
    font-size: 7.2pt;
    font-weight: bold;
    letter-spacing: 0.11em;
    text-transform: uppercase;
    color: #b8291d;
    margin-bottom: 0.14in;
    white-space: nowrap;
  }}
  .back-headline {{
    font-size: 17pt;
    font-weight: bold;
    line-height: 1.24;
    color: #111;
    margin-bottom: 0.18in;
  }}
  .back-body {{
    font-size: 10.4pt;
    line-height: 1.50;
    margin-bottom: 0.14in;
    color: #181818;
  }}
  .back-bullets-hdr {{
    font-family: "Liberation Sans", sans-serif;
    font-size: 8.8pt;
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 0.10em;
    color: #111;
    margin: 0.12in 0 0.10in;
  }}
  .back-bullets {{
    list-style: none;
    margin: 0 0 0.14in 0;
    padding: 0;
  }}
  .back-bullets li {{
    position: relative;
    padding-left: 0.18in;
    font-size: 9.8pt;
    line-height: 1.44;
    margin-bottom: 0.10in;
    color: #161616;
  }}
  .back-bullets li::before {{
    content: "◆";
    position: absolute;
    left: 0;
    top: 0.02in;
    font-size: 7.5pt;
    color: #cc3123;
  }}
  .back-divider {{
    width: 1.4in;
    height: 1pt;
    background: rgba(20, 20, 20, 0.45);
    margin: 0.06in 0 0.14in;
  }}
  .back-bio {{
    font-size: 9.4pt;
    line-height: 1.45;
    color: #1d1d1d;
  }}

  /* Bottom Forest-Green Footer Strip on Back Cover (left of KDP barcode zone) */
  .back-footer-meta {{
    position: absolute;
    left: 0.52in;
    top: 8.15in;
    width: 3.15in;
    font-family: "Liberation Sans", sans-serif;
    font-size: 7.5pt;
    line-height: 1.48;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: #eaf7ee;
  }}
  .back-footer-meta strong {{
    display: block;
    color: #ffffff;
    font-size: 8.2pt;
    margin-bottom: 2pt;
  }}

  /* Clean white rounded KDP ISBN Barcode Box (2.0" x 1.2" at exact KDP coordinates) */
  .kdp-barcode-zone {{
    position: absolute;
    left: {bleed + trim_w - 0.25 - 2.0:.4f}in;
    top: {full_h - bleed - 0.25 - 1.2:.4f}in;
    width: 2.0in;
    height: 1.2in;
    background: #ffffff;
    border-radius: 3pt;
    border: 0.6pt solid rgba(20, 20, 20, 0.28);
  }}

  /* Spine Panel (Center: x = bleed + 6.0 .. bleed + 6.0 + spine_w) */
  .spine-upper {{
    position: absolute;
    left: {bleed + trim_w:.4f}in;
    top: 0.68in;
    width: {spine_w:.4f}in;
    height: 6.90in;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
  }}
  .spine-title-wrap {{
    writing-mode: vertical-rl;
    text-orientation: mixed;
    font-family: "Liberation Serif", serif;
    font-weight: bold;
    font-size: {spine_title_pt:.1f}pt;
    letter-spacing: 0.06em;
    line-height: 1;
    white-space: nowrap;
    color: #111111;
  }}
  .spine-title-wrap .red {{
    color: #d63224;
  }}
  .spine-diamond {{
    font-size: 11pt;
    color: #d63224;
  }}
  .spine-author-wrap {{
    writing-mode: vertical-rl;
    text-orientation: mixed;
    font-family: "Liberation Serif", serif;
    font-weight: bold;
    font-size: {spine_author_pt:.1f}pt;
    letter-spacing: 0.16em;
    color: #111111;
    white-space: nowrap;
  }}
  /* Crisp horizontal publisher/colophon emblem centered inside dark forest-green spine base */
  .spine-colophon {{
    position: absolute;
    left: {bleed + trim_w:.4f}in;
    top: 8.20in;
    width: {spine_w:.4f}in;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: "Liberation Sans", sans-serif;
    color: #ffffff;
  }}
  .spine-colophon-box {{
    border-top: 1pt solid rgba(255,255,255,0.65);
    border-bottom: 1pt solid rgba(255,255,255,0.65);
    padding: 3pt 6pt;
    text-align: center;
    font-size: 9pt;
    font-weight: bold;
    letter-spacing: 0.14em;
    color: #ffffff;
  }}
  .spine-colophon-sub {{
    font-size: 6.2pt;
    letter-spacing: 0.14em;
    margin-top: 3pt;
    color: #d8efe0;
    text-transform: uppercase;
  }}
</style>
</head>
<body>
<div class="wrap">
  <div class="back-and-spine-bg"></div>
  <div class="paper-grain"></div>

  <!-- Back Cover -->
  <div class="back-frame"></div>
  <div class="back-content">
    <div>
      <div class="back-kicker">Behavioral Economics · Consumer Psychology · Neuroscience</div>
      <div class="back-headline">
        Why does $9.99 feel cheaper than $10—and who really decided what’s in your cart?
      </div>
      <p class="back-body">
        <em>Hijacking Free Will</em> is an evidence-first exposé of the hidden architecture of buying—built on peer-reviewed research rather than marketing folklore. Across <strong>twenty chapters</strong>, <strong>23 summary tables</strong>, and <strong>22 original charts</strong>, it audits <strong>317 psychological triggers and myths</strong> from psychology, behavioral economics, marketing science, and consumer neuroscience.
      </p>
      <div class="back-bullets-hdr">Inside, you will discover:</div>
      <ul class="back-bullets">
        <li><strong>The real levers behind everyday spending:</strong> anchoring, charm pricing, drip fees, mental accounting, social proof, defaults, scarcity, loss aversion, and subscription inertia.</li>
        <li><strong>What actually holds up—and what collapsed:</strong> every single trigger is tested against replications, field trials, and meta-analyses, with plain verdicts from <em>Strong</em> to <em>Didn’t hold up</em>.</li>
        <li><strong>The myths business books still repeat:</strong> retracted classics, overhyped fMRI brain-scan claims, oxytocin “trust spray” lore, and single-gene “shopper DNA” pitches.</li>
        <li><strong>Playbooks for both sides of the counter:</strong> concrete habits to reclaim your judgment—and honest, non-manipulative alternatives to dark patterns.</li>
      </ul>
    </div>
    <div>
      <div class="back-divider"></div>
      <p class="back-bio">
        <strong>Tingsong Dai</strong> writes on behavioral economics, consumer psychology, and evidence-based decision making. <em>Hijacking Free Will</em> brings 317 peer-reviewed consumer effects and myths into a single fact-checked field guide for everyday shoppers and ethical builders.
      </p>
    </div>
  </div>

  <div class="back-footer-meta">
    <strong>Nonfiction · Business &amp; Psychology</strong>
    Consumer Behavior · Cognitive Science<br/>
    317 Fact-Checked Effects &amp; Myths
  </div>
  <div class="kdp-barcode-zone"></div>

  <!-- Spine -->
  <div class="spine-upper">
    <div class="spine-title-wrap">HIJACKING <span class="red">FREE WILL</span></div>
    <div class="spine-diamond">◆</div>
    <div class="spine-author-wrap">TINGSONG DAI</div>
  </div>
  <div class="spine-colophon">
    <div class="spine-colophon-box">317</div>
    <div class="spine-colophon-sub">Triggers</div>
  </div>

  <!-- Front Cover -->
  <div class="front-panel">
    <img src="file://{front_png}" alt="Front Cover" />
  </div>
</div>
</body>
</html>"""

    html_path = os.path.join(TMP_DIR, "cover_6x9.html")
    raw_pdf = os.path.join(TMP_DIR, "cover_6x9_raw.pdf")
    flat_png = os.path.join(TMP_DIR, "cover_6x9_300dpi.png")
    pdf_path = os.path.join(OUT_DIR, "hijacking-free-will-cover-6x9.pdf")
    preview_png = os.path.join(OUT_DIR, "cover-preview-6x9.png")
    open(html_path, "w", encoding="utf-8").write(cover_html)

    cmd = [
        CHROME,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={raw_pdf}",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Flatten completely at 300 DPI (eliminates all Chrome/Skia transparency, SMask, Group, Pattern, Shading, and Tag trees)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-singlefile", raw_pdf, os.path.splitext(flat_png)[0]],
        check=True,
    )

    # Exact KDP cover size in points (72 pt/in) and exact 300 DPI pixel canvas
    exact_w_in = bleed + trim_w + (page_count * thickness) + trim_w + bleed
    exact_h_in = bleed + trim_h + bleed
    w_pt = exact_w_in * 72.0
    h_pt = exact_h_in * 72.0
    bleed_pt = bleed * 72.0  # 9.00 pt

    px_w = int(round(exact_w_in * 300.0))
    px_h = int(round(exact_h_in * 300.0))

    im_flat = Image.open(flat_png).convert("RGB")
    if im_flat.size != (px_w, px_h):
        im_flat = im_flat.resize((px_w, px_h), Image.LANCZOS)

    # Save crisp 150 DPI flat preview PNG
    im_flat.resize((px_w // 2, px_h // 2), Image.LANCZOS).save(preview_png, "PNG", optimize=True)

    # Encode as high-quality baseline (non-progressive) RGB JPEG for universal PDF 1.4 /DCTDecode KDP RIP compatibility
    jpg_buf = io.BytesIO()
    im_flat.save(jpg_buf, "JPEG", quality=96, subsampling=0, progressive=False, optimize=True)
    jpg_bytes = jpg_buf.getvalue()

    # Write a clean, minimal, 100% opaque single-page PDF 1.4 with exact MediaBox/CropBox/BleedBox/TrimBox
    content_stream = f"q\n{w_pt:.4f} 0 0 {h_pt:.4f} 0 0 cm\n/Im0 Do\nQ\n".encode("ascii")
    box_full = f"[0 0 {w_pt:.4f} {h_pt:.4f}]"
    box_trim = f"[{bleed_pt:.4f} {bleed_pt:.4f} {w_pt - bleed_pt:.4f} {h_pt - bleed_pt:.4f}]"

    objs = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        (
            f"3 0 obj\n<< /Type /Page /Parent 2 0 R "
            f"/MediaBox {box_full} /CropBox {box_full} /BleedBox {box_full} /TrimBox {box_trim} "
            f"/Resources << /XObject << /Im0 4 0 R >> /ProcSet [/PDF /ImageC] >> "
            f"/Contents 5 0 R >>\nendobj\n"
        ).encode("ascii"),
        (
            f"4 0 obj\n<< /Type /XObject /Subtype /Image /Width {px_w} /Height {px_h} "
            f"/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length {len(jpg_bytes)} >>\nstream\n"
        ).encode("ascii") + jpg_bytes + b"\nendstream\nendobj\n",
        (
            f"5 0 obj\n<< /Length {len(content_stream)} >>\nstream\n"
        ).encode("ascii") + content_stream + b"endstream\nendobj\n",
        (
            f"6 0 obj\n<< /Title ({settings['title']} - KDP 6x9 Paperback Cover) "
            f"/Author ({settings['author']}) /Creator (build_paperback.py) >>\nendobj\n"
        ).encode("ascii"),
    ]

    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for obj in objs:
        offsets.append(len(out))
        out.extend(obj)
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R /Info 6 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
    )
    open(pdf_path, "wb").write(out)

    return pdf_path, preview_png, {
        "trim_in": "6.0 x 9.0",
        "paper": paper_type,
        "page_count": page_count,
        "spine_width_in": round(page_count * thickness, 4),
        "full_width_in": round(exact_w_in, 4),
        "full_height_in": round(exact_h_in, 4),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", choices=["white", "cream", "premium_color"], default="white")
    ap.add_argument("--pages", type=int, default=0, help="Skip interior build and generate cover for exact page count")
    args = ap.parse_args()

    settings = json.load(open(SETTINGS_PATH, encoding="utf-8"))
    max_pages = KDP_MAX_PAGES[args.paper]

    if args.pages > 0:
        pages = args.pages
        if pages % 2 == 1:
            print(f"WARN: KDP requires even page count; rounding {pages} -> {pages + 1}")
            pages += 1
        print(f"Using explicit page count: {pages} ({args.paper})")
    else:
        sections = extract_epub_content(EPUB_PATH)
        print(f"Loaded {len(sections)} print sections from {os.path.relpath(EPUB_PATH, ROOT)}")

        # Try comfortable readable typography first; step down only if above KDP max_pages
        candidates = [
            (9.5, 1.36, 7.0),
            (9.2, 1.33, 6.8),
            (8.9, 1.30, 6.6),
            (8.6, 1.27, 6.4),
            (8.3, 1.24, 6.2),
        ]
        chosen = None
        for bpt, lh, npt in candidates:
            pdf_path, pages = render_interior_pdf(sections, settings, body_pt=bpt, line_height=lh, notes_pt=npt)
            print(f"  Trial body={bpt}pt lh={lh} notes={npt}pt -> {pages} pages (KDP max {max_pages})")
            if pages <= max_pages - 1:
                chosen = (bpt, lh, npt, pages, pdf_path)
                break
        if not chosen:
            print(f"ERROR: Could not fit interior under {max_pages} pages!", file=sys.stderr)
            sys.exit(1)

        bpt, lh, npt, pages, pdf_path = chosen
        if pages % 2 == 1:
            pdf_path, pages = render_interior_pdf(
                sections, settings, body_pt=bpt, line_height=lh, notes_pt=npt, add_trailing_blank=True
            )
            print(f"  Added trailing blank page for even KDP count -> {pages} pages")
        size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
        print(f"Built interior PDF: {os.path.relpath(pdf_path, ROOT)} ({pages} pages, {size_mb:.2f} MB)")

    cover_pdf, preview_png, spec = build_cover_pdf(pages, args.paper, settings)
    c_mb = os.path.getsize(cover_pdf) / (1024 * 1024)
    print(
        f"Built KDP full-wrap cover PDF: {os.path.relpath(cover_pdf, ROOT)} "
        f"({spec['full_width_in']:.4f}\" x {spec['full_height_in']:.3f}\", spine={spec['spine_width_in']:.4f}\", {c_mb:.2f} MB)"
    )
    print(f"Preview PNG: {os.path.relpath(preview_png, ROOT)}")


if __name__ == "__main__":
    main()
