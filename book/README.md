# Book Workspace

Everything needed to turn the verified catalog into a consumer book.

## What's here

| Path | What it is | Edit it? |
|---|---|---|
| [`../data/book/outline.json`](../data/book/outline.json) | The book's structure: 9 parts, 20 chapters and 4 appendices, with every entry assigned to a chapter | **Yes.** Reorder, retitle, move entries, or add chapter intros. Then rebuild |
| [`manuscript/`](manuscript/) | **Research manuscript**, generated from the catalog: one file per chapter, each entry written up in reader-facing order, with footnoted citations | No. It's regenerated on every build |
| [`build/manuscript.docx`](build/manuscript.docx), [`build/manuscript.epub`](build/manuscript.epub) | The same manuscript as Word (with real footnotes) and EPUB | No. These are exports |
| [`drafts/`](drafts/) | **Your book prose.** The build never touches this folder | **Yes** |
| [`ebook/figures/`](ebook/figures/) | **22 original charts and diagrams** generated reproducibly by `scripts/build_figures.py` | Regenerate via `scripts/build_figures.py` |
| [`STYLE.md`](STYLE.md) | Voice, entry structure, evidence wording, citation rules and pre-print checklist | Yes, as your house style evolves |
| [`READINESS.md`](READINESS.md) | Each entry's status (fact-check or thin) and how many items are open | No. It's generated |
| [`metadata.yaml`](metadata.yaml) | Title, subtitle and author used by the exports | Yes |

## The ebook: *Hijacking Free Will*

The publishable ebook is assembled from the chapter drafts by `python3 scripts/build_ebook.py`, into `book/ebook/build/`:
- the EPUB 3 file for Kindle, Apple Books, Google Play, Kobo and aggregators
- a DOCX for editing
- a single-file browser preview (`preview.html`)

The other ebook files:
- **[`ebook/settings.json`](ebook/settings.json):** title, author, edition (`review` or `final`), ISBN and cover path
- **[`ebook/CHECKS.md`](ebook/CHECKS.md):** the book's own fact-check list, built from the CHECK notes in the drafts plus the open research items on every entry used. A final edition won't build until it's clear.
- **[`ebook/PUBLISHING.md`](ebook/PUBLISHING.md):** per-platform upload steps (KDP, Apple Books, Google Play, Kobo, B&N, Draft2Digital), cover requirements, pricing, EAA accessibility, and final release steps
- **[`ebook/STORE_METADATA.md`](ebook/STORE_METADATA.md):** copy-paste store listings (KDP HTML & plain blurbs, BISAC/Thema codes, 7 KDP backend keywords)
- **`scripts/check_epub.py`:** automated W3C EPUBCheck and multi-platform packaging pre-flight validator

Drafts are named `book/drafts/NN-<chapter id>-<slug>.md`, plus `00-introduction.md` and `99-conclusion.md`.

## How the research manuscript is built

- **Only publishable material goes in.** Anything marked `unverified-memory` in the records is left out automatically. Anything with no recorded verification is kept but marked **‡**.
- **Every study is footnoted** with its full APA reference and DOI. The bibliography appendix lists all references.
- **The Myths part** (chapter 20) combines the grade-D entries (including *The "Shopper Gene" and DNA-Marketing Myth* on candidate SNPs) with the replication watchlist.

## Workflow

1. Adjust the structure in `data/book/outline.json`, then rebuild:
   ```bash
   python3 scripts/build_book.py --export
   ```
2. Write each chapter in `book/drafts/`, using the research manuscript as source material and following [`STYLE.md`](STYLE.md).
3. Regenerate the 22 figures if underlying data change:
   ```bash
   /usr/bin/python3 scripts/build_figures.py
   ```
4. Before using an entry, check its status in [`READINESS.md`](READINESS.md) and its items in the [fact-check queue](../docs/catalog/fact-check-queue.md).
5. Before print, follow the checklist at the end of [`STYLE.md`](STYLE.md).

To work in Word or Google Docs instead, open `build/manuscript.docx`, or import it into Google Docs. If you then change research facts, change them in `data/principles/*.json` too, so the catalog stays the source of truth.

## Current state (2026-11-29)

**The ebook *Hijacking Free Will: The Science, Myths, and 317 Hidden Triggers Behind Every Purchase* by Tingsong Dai is built in `"final"` edition mode (`0` draft CHECK notes, `0` open research items in [`ebook/CHECKS.md`](ebook/CHECKS.md), W3C EPUBCheck PASS with 0 errors and 0 warnings).**

- **Contents:** an introduction, 20 balanced chapters in 9 parts (after splitting the former ~29k-word Chapters 2, 5, and 7), a conclusion, and three appendices: how the evidence was checked; persuasion, ethics and the law; glossary.
- **Size & visual apparatus:** about 313,000 words across 26 EPUB sections covering all 317 effects (including candidate-SNP behavioral genetics in Chapter 20), enriched with **23 structured data/synthesis tables** and **22 original charts and schematics** (`book/ebook/figures/`).
- **Each entry has:** the science (story, studies, limits), plus **How to use this in daily life**, **Keeping it from clouding your judgment**, **How companies and governments use it**, **Try this**, and *How sure are we?* The myths chapter uses adapted sections instead.
- **Fact-checks** ([`ebook/AUDIT.md`](ebook/AUDIT.md), [`ebook/AUDIT-ch15-17.md`](ebook/AUDIT-ch15-17.md), [`ebook/CHECKS.md`](ebook/CHECKS.md)):
  - **All 911 research items cleared:** verified against Crossref, OpenAlex, EuropePMC, Unpaywall open-access PDFs, and official errata/retraction notices, and reconciled sentence-by-sentence with `book/drafts/*.md` (full audit trail in each record's `verification.resolved_notes`).
- **Cover & store readiness:** `book/ebook/cover.jpg` (**1,600 × 2,560 px** RGB JPEG) is embedded directly into `book/ebook/build/hijacking-free-will.epub` with zero W3C EPUBCheck errors or warnings (see [`ebook/PUBLISHING.md`](ebook/PUBLISHING.md) and [`ebook/STORE_METADATA.md`](ebook/STORE_METADATA.md)).

The research manuscript (`manuscript/`) remains the source material.
