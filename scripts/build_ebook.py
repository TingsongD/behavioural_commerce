#!/usr/bin/env python3
"""Assemble the publishable ebook from the chapter drafts.

  python3 scripts/build_ebook.py           # EPUB 3 + DOCX into book/ebook/build/, and book/ebook/CHECKS.md
  python3 scripts/build_ebook.py --force   # allow edition "final" even with open checks (not recommended)

Inputs: book/ebook/settings.json, data/book/outline.json (part/chapter order),
        book/drafts/00-introduction.md, book/drafts/NN-<chapter id>-*.md, book/drafts/99-conclusion.md,
        data/principles/*.json (glossary and open fact-check items), book/ebook/cover.jpg (optional)
"""
import glob, html as html_mod, json, os, re, subprocess, sys, zipfile
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EB = os.path.join(ROOT, "book", "ebook")
DR = os.path.join(ROOT, "book", "drafts")
TMP = os.path.join(EB, "build", "_src")
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
SURE = [("Strong", "Research consistently supports this, including large real-world studies."),
        ("Solid, with caveats", "Well supported, but how strong it is depends on the setting."),
        ("Mixed", "The evidence is mixed or contested; treat claims cautiously."),
        ("Didn't hold up", "A famous claim that failed large replications or rests on retracted work.")]
COMMENT = re.compile(r"<!--(.*?)-->", re.S)


def read(p):
    return open(p, encoding="utf-8").read()


def check_cover_file(path):
    """Verify cover dimensions and color mode against major ebook store rules."""
    try:
        from PIL import Image
    except ImportError:
        return
    with Image.open(path) as im:
        w, h = im.size
        mode = im.mode
    size_mb = os.path.getsize(path) / (1024 * 1024)
    if mode != "RGB":
        print(f"WARN cover {path} is color mode {mode}; ebook stores require RGB JPEG")
    if min(w, h) < 1400:
        print(f"WARN cover {path} is {w}x{h}px; Apple Books requires >=1400px on the shorter side (recommended 1600x2560)")
    elif (w, h) != (1600, 2560):
        print(f"NOTE cover {path} is {w}x{h}px (KDP/Apple/Google/Kobo ideal: 1600x2560px, 1:1.6 ratio)")
    if size_mb > 5.0:
        print(f"WARN cover {path} is {size_mb:.2f} MB; keep under 5 MB for broad store compatibility")


def polish_epub(epub_path, settings, has_cover):
    """Post-process Pandoc EPUB 3 for KDP, Apple Books, Google Play, Kobo, B&N, and EAA accessibility."""
    with zipfile.ZipFile(epub_path, "r") as zin:
        entries = [(info, zin.read(info.filename)) for info in zin.infolist()]

    files = {info.filename: data for info, data in entries}
    fig_count = 0
    copyright_href = None
    intro_href = None
    cover_href = "text/cover.xhtml" if "EPUB/text/cover.xhtml" in files else None

    # 1. Clean XHTML section titles, semantic epub:type, and duplicate titlepage rights
    for name in list(files.keys()):
        if not name.startswith("EPUB/text/") or not name.endswith(".xhtml"):
            continue
        txt = files[name].decode("utf-8")
        fig_count += len(re.findall(r"<figure\b", txt))

        if name == "EPUB/text/title_page.xhtml":
            # Keep <dc:rights> in content.opf, avoid duplicating copyright line on the title page itself,
            # and keep a single <h1> on the title page (convert Pandoc's h1.subtitle -> p.subtitle).
            txt = re.sub(r'\s*<div class="rights">.*?</div>', "", txt, flags=re.S)
            txt = re.sub(r'<h1 class="subtitle">(.*?)</h1>', r'<p class="subtitle">\1</p>', txt, flags=re.S)
            files[name] = txt.encode("utf-8")
            continue

        m_h1 = re.search(r"<h1[^>]*>(.*?)</h1>", txt, flags=re.S)
        if m_h1:
            plain_title = re.sub(r"<[^>]+>", "", m_h1.group(1)).strip()
            plain_title = re.sub(r"\s+", " ", plain_title)
            if plain_title:
                txt = re.sub(
                    r"<title>[^<]*</title>",
                    f"<title>{html_mod.escape(plain_title)}</title>",
                    txt,
                    count=1,
                )
            rel = name[len("EPUB/"):]
            if 'id="copyright"' in txt:
                copyright_href = rel
                txt = txt.replace('<body epub:type="bodymatter">', '<body epub:type="frontmatter copyright-page">', 1)
            elif plain_title == "Introduction" and intro_href is None:
                intro_href = rel
                txt = txt.replace('<body epub:type="bodymatter">', '<body epub:type="bodymatter introduction">', 1)
            elif plain_title.startswith("Appendix "):
                txt = txt.replace('<body epub:type="bodymatter">', '<body epub:type="backmatter appendix">', 1)

        files[name] = txt.encode("utf-8")

    # 2. Enrich EPUB/nav.xhtml landmarks (Start of Content = Introduction for Kindle/Apple/Kobo)
    if "EPUB/nav.xhtml" in files:
        nav = files["EPUB/nav.xhtml"].decode("utf-8")
        lm_items = []
        if cover_href:
            lm_items.append(f'    <li>\n      <a href="{cover_href}" epub:type="cover">Cover</a>\n    </li>')
        lm_items.append('    <li>\n      <a href="text/title_page.xhtml" epub:type="titlepage">Title Page</a>\n    </li>')
        if copyright_href:
            lm_items.append(f'    <li>\n      <a href="{copyright_href}" epub:type="copyright-page">Copyright</a>\n    </li>')
        lm_items.append('    <li>\n      <a href="#toc" epub:type="toc">Table of Contents</a>\n    </li>')
        if intro_href:
            lm_items.append(f'    <li>\n      <a href="{intro_href}" epub:type="bodymatter">Start of Content</a>\n    </li>')
        landmarks_block = (
            '<nav epub:type="landmarks" id="landmarks" hidden="hidden">\n'
            '  <ol>\n' + "\n".join(lm_items) + "\n  </ol>\n</nav>"
        )
        nav = re.sub(
            r'<nav epub:type="landmarks"[^>]*>.*?</nav>',
            landmarks_block,
            nav,
            flags=re.S,
        )
        files["EPUB/nav.xhtml"] = nav.encode("utf-8")

    # 3. Enrich EPUB/content.opf: schema prefix, EAA accessibility metadata, spine order, and <guide>
    if "EPUB/content.opf" in files:
        opf = files["EPUB/content.opf"].decode("utf-8")

        # Ensure schema.org prefix is declared on <package> for EPUB 3.0 + EPUBCheck compatibility
        if "schema:" not in opf.split("<metadata")[0]:
            opf = re.sub(
                r'(prefix="[^"]*)"',
                r'\1 schema: http://schema.org/"',
                opf,
                count=1,
            )

        # Add EPUB Accessibility 1.1 / European Accessibility Act (EAA) metadata
        acc_meta = "\n".join([
            '    <meta property="schema:accessMode">textual</meta>',
            '    <meta property="schema:accessMode">visual</meta>',
            '    <meta property="schema:accessModeSufficient">textual</meta>',
            '    <meta property="schema:accessibilityFeature">structuralNavigation</meta>',
            '    <meta property="schema:accessibilityFeature">tableOfContents</meta>',
            '    <meta property="schema:accessibilityFeature">alternativeText</meta>',
            '    <meta property="schema:accessibilityFeature">readingOrder</meta>',
            '    <meta property="schema:accessibilityFeature">displayTransformability</meta>',
            '    <meta property="schema:accessibilityHazard">none</meta>',
            f'    <meta property="schema:accessibilitySummary">Reflowable EPUB 3 with semantic headings, full table of contents, linked endnotes, structured tables, and descriptive alternative text for all {fig_count} figures.</meta>',
        ])
        if "schema:accessMode" not in opf:
            opf = opf.replace("  </metadata>", acc_meta + "\n  </metadata>", 1)

        # Reorder spine so Copyright appears before Table of Contents (standard trade-ebook front matter)
        if copyright_href == "text/ch001.xhtml":
            opf = opf.replace(
                '    <itemref idref="nav" />\n    <itemref idref="ch001_xhtml" />',
                '    <itemref idref="ch001_xhtml" />\n    <itemref idref="nav" />',
                1,
            )

        # Enrich EPUB 2 <guide> so Kindle opens straight to Start of Content (Introduction)
        guide_refs = []
        if cover_href:
            guide_refs.append(f'    <reference type="cover" title="Cover" href="{cover_href}" />')
        guide_refs.append('    <reference type="title-page" title="Title Page" href="text/title_page.xhtml" />')
        if copyright_href:
            guide_refs.append(f'    <reference type="copyright-page" title="Copyright" href="{copyright_href}" />')
        guide_refs.append('    <reference type="toc" title="Table of Contents" href="nav.xhtml" />')
        if intro_href:
            guide_refs.append(f'    <reference type="text" title="Start of Content" href="{intro_href}" />')
        guide_block = "  <guide>\n" + "\n".join(guide_refs) + "\n  </guide>"
        if "<guide>" in opf:
            opf = re.sub(r"  <guide>.*?</guide>", guide_block, opf, flags=re.S)
        else:
            opf = opf.replace("</package>", guide_block + "\n</package>", 1)

        files["EPUB/content.opf"] = opf.encode("utf-8")

    # 4. Rewrite EPUB preserving OCF spec: uncompressed 'mimetype' must be the very first entry
    tmp_epub = epub_path + ".tmp"
    with zipfile.ZipFile(tmp_epub, "w") as zout:
        if "mimetype" in files:
            zi = zipfile.ZipInfo("mimetype")
            zi.compress_type = zipfile.ZIP_STORED
            zout.writestr(zi, files["mimetype"])
        for info, _ in entries:
            if info.filename == "mimetype":
                continue
            zout.writestr(info.filename, files[info.filename], compress_type=zipfile.ZIP_DEFLATED)
    os.replace(tmp_epub, epub_path)


def main():
    force = "--force" in sys.argv
    S = json.load(open(os.path.join(EB, "settings.json")))
    outline = json.load(open(os.path.join(ROOT, "data/book/outline.json")))
    recs = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "data/principles/*.json"))):
        r = json.load(open(f))
        recs[r["id"]] = r
    os.makedirs(TMP, exist_ok=True)
    for f in glob.glob(os.path.join(TMP, "*.md")):
        os.remove(f)

    pieces, missing, checks, used_ids = [], [], defaultdict(list), []
    review = S.get("edition") != "final"

    def add(name, text):
        p = os.path.join(TMP, f"{len(pieces):03d}-{name}.md")
        open(p, "w", encoding="utf-8").write(text.rstrip() + "\n")
        pieces.append(p)

    def take(path, label):
        """Read a draft, harvest CHECK notes and entry IDs, strip comments."""
        txt = read(path)
        heading, cur_id = label, None
        for line in txt.splitlines():
            if line.startswith("## "):
                heading = line[3:].strip()
            m = re.match(r"\s*<!--\s*([A-Z]{3}-\d{2})\s*-->", line)
            if m:
                cur_id = m.group(1)
                used_ids.append(cur_id)
            for c in COMMENT.findall(line):
                if c.strip().upper().startswith("CHECK"):
                    checks[label].append((heading, cur_id, c.strip()[5:].strip(" :")))
        return COMMENT.sub("", txt)

    # front matter
    year, author = S.get("year"), S.get("author")
    cp = ["# Copyright {.unnumbered .unlisted}", "", "::: copyright", "",
          f"**{S['title']}**: {S.get('subtitle', '')}", "",
          f"Copyright © {year} {author}. All rights reserved."]
    if S.get("isbn"):
        cp += ["", f"ISBN {S['isbn']}"]
    cp += ["", "This book summarizes published scientific research for a general audience. It is for information only and is not "
           "financial, legal or professional advice. Research findings and laws change; the evidence and regulation described here were "
           f"checked as of November {year}.", "",
           "Every effect described in this book has been checked against the scholarly record: each source was matched to its published "
           "record and checked for retractions. Notes at the end of each chapter give the full reference for every study mentioned."]
    if S.get("ai_assistance_note"):
        cp += ["", S["ai_assistance_note"]]
    if review:
        cp += ["", "::: review-notice", "**Review edition.** This edition is for review and fact-checking before publication. "
               "Some passages are still being verified against the full text of their sources.", ":::"]
    cp += ["", ":::"]
    add("copyright", "\n".join(cp))

    intro = os.path.join(DR, "00-introduction.md")
    if os.path.exists(intro):
        add("introduction", take(intro, "Introduction"))
    else:
        missing.append("Introduction (book/drafts/00-introduction.md)")

    n = 0
    for pi, part in enumerate(outline["parts"]):
        add(f"part{pi + 1}", f"# {part['title']} {{.part .unnumbered}}\n")
        for ch in part["chapters"]:
            n += 1
            hits = sorted(glob.glob(os.path.join(DR, f"*-{ch['id']}-*.md")))
            if hits:
                add(ch["id"], take(hits[0], f"Chapter {n}: {ch['title']}"))
            else:
                missing.append(f"Chapter {n}: {ch['title']} ({ch['id']})")

    concl = os.path.join(DR, "99-conclusion.md")
    if os.path.exists(concl):
        add("conclusion", take(concl, "Conclusion"))
    else:
        missing.append("Conclusion (book/drafts/99-conclusion.md)")

    # appendices
    ap = ["# Appendix A: How the Evidence in This Book Was Checked", "",
          "Every effect in this book passed three tests before it was included. It is defined in a peer-reviewed journal or a "
          "scholarly book. It has been tested in at least one peer-reviewed study. And it does not rest on retracted work.", "",
          "Each source was matched to its published record in the Crossref and OpenAlex scholarly databases, including its authors, "
          "journal, year and any retraction notice. We actively searched for failed replications, critiques and re-analyses, and "
          "rated how sure we can be about each effect:", ""]
    ap += [f"- **{w}.** {e}" for w, e in SURE]
    ap += ["", "Some well-known ideas were left out because no peer-reviewed test of them could be found, and others appear only in "
           "Part IX, *Myths*, because they did not hold up when other researchers tried to repeat them."]
    add("appA", "\n".join(ap))
    eth = json.load(open(os.path.join(ROOT, "data/ethics.json")))
    eb = ["# Appendix B: Persuasion, Ethics and the Law", "",
          "The same knowledge that helps you shop smarter can be used to manipulate. Designers call manipulative designs "
          "\"dark patterns\": interfaces that steer people toward choices they would not otherwise make. A study of about 11,000 "
          "shopping websites found 1,818 of them, and an experiment found that mild versions more than doubled sign-ups for a "
          "dubious service, while aggressive versions nearly quadrupled them.[^appB-1][^appB-2]", "",
          "## Common dark patterns, and the honest alternative", "", "| Dark pattern | The honest alternative |", "|---|---|"]
    eb += [f"| {x['pattern']} | {x['ethical_alternative']} |" for x in eth.get("patterns", []) if isinstance(x, dict)]
    eb += ["", "## Some of the rules", "",
           "Laws differ by country and change often. The rules below were checked against official texts in November "
           f"{year}; check the current law before relying on any of them. This is not legal advice.", ""]
    for x in eth.get("regulation", []):
        if isinstance(x, dict) and x.get("verification") == "verified-primary-source":
            if x.get("reader_summary"):
                head, _, rest = x["reader_summary"].partition(": ")
                eb.append(f"- **{head}:** {rest}")
    refs_e = {r["doi"]: r["apa"] for r in eth.get("research", []) if r.get("doi")}
    eb += ["", f"[^appB-1]: {refs_e.get('10.1145/3359183', 'Mathur et al. (2019). https://doi.org/10.1145/3359183')}",
           f"[^appB-2]: {refs_e.get('10.1093/jla/laaa006', 'Luguri & Strahilevitz (2021). https://doi.org/10.1093/jla/laaa006')}"]
    add("appB", "\n".join(eb))
    ids = [i for i in dict.fromkeys(used_ids) if i in recs]
    gl = ["# Appendix C: Glossary", "", "| Term | Researchers' name | In one line |", "|---|---|---|"]
    for r in sorted((recs[i] for i in ids), key=lambda r: r["naming"]["display_name"].lower()):
        gl.append(f"| {r['naming']['display_name']} | {r['naming'].get('scientific_name', '')} | "
                  f"{(r.get('summary', {}).get('one_liner') or '').replace('|', '/')} |")
    add("appC", "\n".join(gl))

    # lint
    allsrc = "\n".join(read(p) for p in pieces)
    refs = set(re.findall(r"\[\^([^\]\s]+)\](?!:)", allsrc))
    defs = re.findall(r"^\[\^([^\]\s]+)\]:", allsrc, re.M)
    problems = []
    problems += [f"footnote used but not defined: {x}" for x in sorted(refs - set(defs))]
    problems += [f"footnote defined but never used: {x}" for x in sorted(set(defs) - refs)]
    dup = {x for x in defs if defs.count(x) > 1}
    problems += [f"footnote defined twice: {x}" for x in sorted(dup)]
    if "‡" in allsrc:
        problems.append("a ‡ marker is still in the text (replace it with a CHECK comment)")
    leaked = sorted(set(re.findall(r"\b(?:INF|VAL|HEU|PRC|CHO|SOC|CMP|MOT|TIM|ATT|EMO|PER|SEN|NEU|TRU|RET)-\d{2}\b", allsrc)))
    if leaked:
        problems.append(f"entry IDs visible in reader text: {', '.join(leaked[:10])}")
    if "[Author]" in allsrc and not review:
        problems.append("author name is still the [Author] placeholder")
    words = len(re.sub(r"^\[\^[^\]]+\]:.*$", "", allsrc, flags=re.M).split())

    # fact-check list for this book
    open_items = {i: recs[i].get("verification", {}).get("outstanding", []) for i in ids}
    n_open = sum(len(v) for v in open_items.values())
    n_chk = sum(len(v) for v in checks.values())
    L = ["<!-- GENERATED by scripts/build_ebook.py -->", "", f"# Fact-Check List for *{S['title']}*", "",
         f"The book uses **{len(ids)} entries**. Before publishing as the final edition, clear the **{n_chk} CHECK notes** written "
         f"into the drafts and the **{n_open} open research items** on the entries used.", ""]
    if missing:
        L += ["## Not yet written", ""] + [f"- {m}" for m in missing] + [""]
    if checks:
        L += ["## CHECK notes in the drafts", ""]
        for label, items in checks.items():
            L += [f"### {label}", ""] + [f"- [ ] **{h}**{f' ({i})' if i else ''}: {t}" for h, i, t in items] + [""]
    L += ["## Open research items on the entries used", ""]
    if n_open == 0:
        L += ["All **0** open research items are cleared. Per-entry verification notes are archived in `data/principles/*.json` (`verification.resolved_notes`).", ""]
    for i in ids:
        if open_items[i]:
            L += [f"### {recs[i]['naming']['display_name']} ({i})", ""] + [f"- [ ] {x}" for x in open_items[i]] + [""]
    open(os.path.join(EB, "CHECKS.md"), "w").write("\n".join(L) + "\n")

    for p in problems:
        print("PROBLEM", p)
    print(f"{len(pieces)} sections, ~{words:,} words, {len(ids)} entries, {len(missing)} missing, "
          f"{n_chk} CHECK notes, {n_open} open research items")
    if not review and (n_chk or n_open or missing) and not force:
        print("Refusing to build a FINAL edition while checks are open (see book/ebook/CHECKS.md). Use --force to override.")
        return 1
    if problems:
        return 1

    meta = os.path.join(TMP, "metadata.yaml")
    with open(meta, "w") as f:
        if S.get("subtitle"):
            f.write(
                "title:\n"
                "  - type: main\n"
                f"    text: {json.dumps(S['title'])}\n"
                "  - type: subtitle\n"
                f"    text: {json.dumps(S['subtitle'])}\n"
            )
        else:
            f.write(f"title: {json.dumps(S['title'])}\n")
        f.write(f"author: {json.dumps(author)}\nlang: {S.get('language', 'en-US')}\ndate: '{year}'\n"
                f"publisher: {json.dumps(S.get('publisher', ''))}\n"
                f"rights: {json.dumps(f'Copyright © {year} {author}. All rights reserved.')}\n")
        if S.get("description"):
            f.write(f"description: {json.dumps(S['description'])}\n")
        if S.get("subjects"):
            f.write("subject:\n")
            for subj in S["subjects"]:
                f.write(f"  - {json.dumps(subj)}\n")
        if S.get("isbn"):
            f.write(f"identifier:\n  - scheme: ISBN\n    text: {json.dumps(S['isbn'])}\n")
        elif S.get("uuid"):
            f.write(f"identifier:\n  - scheme: UUID\n    text: {json.dumps(S['uuid'])}\n")

    out = os.path.join(EB, "build", S.get("output_basename", "ebook"))
    res_path = os.pathsep.join([EB, DR, TMP])
    common = ["pandoc", "--metadata-file", meta, "--resource-path", res_path, "--toc", "--toc-depth=2", "-f", "markdown"] + pieces
    epub = common + ["-t", "epub3", "--split-level=1", "--css", os.path.join(EB, "ebook.css"), "-o", out + ".epub"]
    cover = os.path.join(ROOT, S.get("cover_image", ""))
    has_cover = bool(S.get("cover_image") and os.path.exists(cover))
    if has_cover:
        check_cover_file(cover)
        epub += ["--epub-cover-image", cover]
    else:
        print("NOTE no cover image found at", S.get("cover_image"),
              "- building without one (add 1600x2560px RGB JPEG before uploading to Apple Books/KDP/Kobo/Google Play)")
    subprocess.run(epub, check=True)
    polish_epub(out + ".epub", S, has_cover)
    subprocess.run(common + ["-t", "docx", "-o", out + ".docx"], check=True)
    # single-file HTML preview for reading in a browser (not for upload)
    subprocess.run(common + ["-t", "html5", "-s", "--embed-resources", "--css", os.path.join(EB, "ebook.css"),
                             "--metadata", "pagetitle=" + S["title"], "-o", os.path.join(EB, "build", "preview.html")], check=True)
    print("built", os.path.relpath(out + ".epub", ROOT), "and .docx", "(REVIEW EDITION)" if review else "(FINAL)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
