#!/usr/bin/env python3
"""Multi-platform EPUB pre-flight validator (KDP, Apple Books, Google Play, Kobo, B&N, Draft2Digital).

  python3 scripts/check_epub.py [path/to/book.epub]

Checks W3C EPUBCheck (if installed), OCF zip packaging, stable identifier, store metadata,
European Accessibility Act (EAA) schema:* tags, landmarks/guide Start-of-Content, cover specs,
image alt text, figure/table integrity, and zero unparsed Markdown artifacts.
"""
import json, os, re, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETTINGS = os.path.join(ROOT, "book", "ebook", "settings.json")


def main():
    S = json.load(open(SETTINGS, encoding="utf-8"))
    default_epub = os.path.join(ROOT, "book", "ebook", "build", f"{S.get('output_basename', 'ebook')}.epub")
    epub_path = sys.argv[1] if len(sys.argv) > 1 else default_epub

    if not os.path.exists(epub_path):
        print(f"ERROR EPUB not found: {epub_path}")
        return 1

    errors = []
    warnings = []

    size_mb = os.path.getsize(epub_path) / (1024 * 1024)
    if size_mb > 50.0:
        warnings.append(f"EPUB is {size_mb:.2f} MB (exceeds Apple/Google/D2D comfort thresholds)")

    with zipfile.ZipFile(epub_path, "r") as z:
        infos = z.infolist()
        names = [i.filename for i in infos]
        if not infos or infos[0].filename != "mimetype":
            errors.append("OCF spec: 'mimetype' is not the first entry in the EPUB archive")
        elif infos[0].compress_type != zipfile.ZIP_STORED:
            errors.append("OCF spec: 'mimetype' must be stored uncompressed (ZIP_STORED)")
        elif z.read("mimetype").decode("utf-8", errors="ignore").strip() != "application/epub+zip":
            errors.append("OCF spec: 'mimetype' content must equal 'application/epub+zip'")

        opf = z.read("EPUB/content.opf").decode("utf-8") if "EPUB/content.opf" in names else ""
        nav = z.read("EPUB/nav.xhtml").decode("utf-8") if "EPUB/nav.xhtml" in names else ""

        if not opf:
            errors.append("Missing EPUB/content.opf")
        else:
            expected_id = S.get("isbn") or S.get("uuid")
            if expected_id and expected_id not in opf:
                errors.append(f"Stable identifier '{expected_id}' missing from content.opf")
            for tag, label in [
                ("<dc:title", "dc:title"),
                ("<dc:creator", "dc:creator"),
                ("<dc:language", "dc:language"),
                ("<dc:publisher", "dc:publisher"),
                ("<dc:rights", "dc:rights"),
                ("<dc:description", "dc:description"),
                ("<dc:subject", "dc:subject"),
                ("dcterms:modified", "dcterms:modified"),
            ]:
                if tag not in opf:
                    errors.append(f"OPF metadata missing: {label}")
            for acc in [
                "schema:accessMode",
                "schema:accessModeSufficient",
                "schema:accessibilityFeature",
                "schema:accessibilityHazard",
                "schema:accessibilitySummary",
            ]:
                if acc not in opf:
                    errors.append(f"EAA accessibility metadata missing: {acc}")
            if 'type="text"' not in opf:
                errors.append("OPF <guide> missing type='text' (Kindle Start of Content)")

            has_cover_prop = 'properties="cover-image"' in opf
            if not has_cover_prop:
                warnings.append("No embedded cover image yet (required before Apple Books / store upload; add book/ebook/cover.jpg)")

        if not nav:
            errors.append("Missing EPUB/nav.xhtml")
        else:
            for lm in ['epub:type="toc"', 'epub:type="titlepage"', 'epub:type="bodymatter"']:
                if lm not in nav:
                    errors.append(f"nav.xhtml landmarks missing {lm}")

        xhtml_files = [n for n in names if n.startswith("EPUB/text/") and n.endswith(".xhtml")]
        fig_count = 0
        tbl_count = 0
        img_count = 0
        missing_alt = 0
        broken_refs = 0
        unparsed_md = 0
        dummy_titles = 0
        review_banner = False

        name_set = set(names)
        for xf in xhtml_files:
            txt = z.read(xf).decode("utf-8", errors="ignore")
            fig_count += len(re.findall(r"<figure\b", txt))
            tbl_count += len(re.findall(r"<table\b", txt))
            if re.search(r"<title>ch\d+\.xhtml</title>", txt):
                dummy_titles += 1
            if "review-notice" in txt:
                review_banner = True
            if re.search(r"## [A-Z]", txt):
                unparsed_md += 1
            for m in re.finditer(r"<img\b([^>]+)>", txt):
                img_count += 1
                attrs = m.group(1)
                m_alt = re.search(r'alt="([^"]*)"', attrs)
                if not m_alt or not m_alt.group(1).strip():
                    missing_alt += 1
                m_src = re.search(r'src="([^"]+)"', attrs)
                if m_src:
                    src = m_src.group(1)
                    resolved = os.path.normpath(os.path.join(os.path.dirname(xf), src))
                    if resolved not in name_set:
                        broken_refs += 1

        if missing_alt:
            errors.append(f"{missing_alt} <img> tag(s) missing descriptive alt text")
        if broken_refs:
            errors.append(f"{broken_refs} <img> src reference(s) do not resolve inside the EPUB")
        if unparsed_md:
            errors.append(f"{unparsed_md} XHTML section(s) contain unparsed Markdown headings ('## ')")
        if dummy_titles:
            errors.append(f"{dummy_titles} XHTML file(s) still have dummy '<title>chNNN.xhtml</title>'")

        if S.get("edition") == "review" and review_banner:
            warnings.append("Edition is 'review' (copyright page displays Review Edition banner — flip to 'final' after clearing CHECKS.md)")
        elif S.get("edition") == "final" and review_banner:
            errors.append("Edition is 'final' yet a review-notice banner is still present")

    # Optional external W3C EPUBCheck verification
    epubcheck_bin = shutil.which("epubcheck")
    epubcheck_status = "not installed"
    if epubcheck_bin:
        proc = subprocess.run([epubcheck_bin, epub_path], capture_output=True, text=True)
        combined = (proc.stdout or "") + "\n" + (proc.stderr or "")
        if proc.returncode != 0 or "No errors or warnings detected." not in combined:
            # Filter lines starting with FATAL/ERROR/WARNING
            flagged = [ln.strip() for ln in combined.splitlines() if ln.startswith(("FATAL", "ERROR", "WARNING"))]
            if proc.returncode != 0:
                errors.append(f"EPUBCheck failed (exit {proc.returncode}): {'; '.join(flagged[:5])}")
            elif flagged:
                warnings.append(f"EPUBCheck warnings: {'; '.join(flagged[:5])}")
            epubcheck_status = f"failed/warned ({len(flagged)} notices)"
        else:
            epubcheck_status = "PASS (0 fatals, 0 errors, 0 warnings)"
    else:
        warnings.append("epubcheck binary not on PATH; run W3C EPUBCheck locally before uploading to Apple Books")

    print(
        f"EPUB pre-flight: {os.path.relpath(epub_path, ROOT)} ({size_mb:.2f} MB) | "
        f"{len(xhtml_files)} XHTML, {fig_count} figures, {img_count} images, {tbl_count} tables | "
        f"EPUBCheck: {epubcheck_status}"
    )
    for w in warnings:
        print(f"  NOTE/WARN  {w}")
    for e in errors:
        print(f"  ERROR      {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
