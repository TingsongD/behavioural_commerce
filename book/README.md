# Book Workspace

Everything needed to turn the verified catalog into a consumer book.

## What's here

| Path | What it is | Edit it? |
|---|---|---|
| [`../data/book/outline.json`](../data/book/outline.json) | The book's structure: 9 parts, 17 chapters and 4 appendices, with every entry assigned to a chapter | **Yes.** Reorder, retitle, move entries, or add chapter intros. Then rebuild |
| [`manuscript/`](manuscript/) | **Research manuscript**, generated from the catalog: one file per chapter, each entry written up in reader-facing order, with footnoted citations | No. It's regenerated on every build |
| [`build/manuscript.docx`](build/manuscript.docx), [`build/manuscript.epub`](build/manuscript.epub) | The same manuscript as Word (with real footnotes) and EPUB | No. These are exports |
| [`drafts/`](drafts/) | **Your book prose.** The build never touches this folder | **Yes** |
| [`STYLE.md`](STYLE.md) | Voice, entry structure, evidence wording, citation rules and pre-print checklist | Yes, as your house style evolves |
| [`READINESS.md`](READINESS.md) | Each entry's status (fact-check or thin) and how many items are open | No. It's generated |
| [`metadata.yaml`](metadata.yaml) | Title, subtitle and author used by the exports | Yes |

## The ebook: *You Thought It Was Your Idea*

The publishable ebook is assembled from the chapter drafts by `python3 scripts/build_ebook.py`, into `book/ebook/build/`:
- the EPUB 3 file for Kindle, Apple Books, Google Play, Kobo and aggregators
- a DOCX for editing

The other ebook files:
- **[`ebook/settings.json`](ebook/settings.json):** title, author, edition (`review` or `final`), ISBN and cover path
- **[`ebook/CHECKS.md`](ebook/CHECKS.md):** the book's own fact-check list, built from the CHECK notes in the drafts plus the open research items on every entry used. A final edition won't build until it's clear.
- **[`ebook/PUBLISHING.md`](ebook/PUBLISHING.md):** per-platform upload steps, cover requirements, ISBN notes, AI-assistance disclosure, and draft store-listing text

Drafts are named `book/drafts/NN-<chapter id>-<slug>.md`, plus `00-introduction.md` and `99-conclusion.md`.

## How the research manuscript is built

- **Only publishable material goes in.** Anything marked `unverified-memory` in the records is left out automatically. Anything with no recorded verification is kept but marked **‡**.
- **Every study is footnoted** with its full APA reference and DOI. The bibliography appendix lists all references.
- **The Myths part** (chapter 17) combines the grade-D entries with the replication watchlist.

## Workflow

1. Adjust the structure in `data/book/outline.json`, then rebuild:
   ```bash
   python3 scripts/build_book.py --export
   ```
2. Write each chapter in `book/drafts/`, using the research manuscript as source material and following [`STYLE.md`](STYLE.md).
3. Before using an entry, check its status in [`READINESS.md`](READINESS.md) and its items in the [fact-check queue](../docs/catalog/fact-check-queue.md).
4. Before print, follow the checklist at the end of [`STYLE.md`](STYLE.md).

To work in Word or Google Docs instead, open `build/manuscript.docx`, or import it into Google Docs. If you then change research facts, change them in `data/principles/*.json` too, so the catalog stays the source of truth.

## Current state (2026-11-12)

**The ebook *You Thought It Was Your Idea* by Tingsong Dai is fully drafted (review edition).**

- **Contents:** an introduction, 17 chapters in 9 parts, a conclusion, and three appendices: how the evidence was checked; persuasion, ethics and the law; glossary.
- **Size:** about 297,000 words of prose covering all 316 effects. The EPUB is 1.0 MB.
- **Each entry has:** the science (story, studies, limits), plus **How to use this in daily life**, **Keeping it from clouding your judgment**, **How companies and governments use it**, **Try this**, and *How sure are we?* The myths chapter uses adapted sections instead.
- **Fact-checks** ([`ebook/AUDIT.md`](ebook/AUDIT.md), [`ebook/AUDIT-ch15-17.md`](ebook/AUDIT-ch15-17.md)):
  - **Science sections:** 0.7% of sampled sentences were unsupported.
  - **Practical sections, chapters 1–14:** about 13% of sampled claims were overstated, mostly loose words like "often" or "standard practice", and 2.3% were substantive. The sampled entries were fixed, and a whole-book scan softened about 30 claims about how common a practice is.
  - **Practical sections, chapters 15–17:** about 3% of sampled claims needed a fix.

  Unsampled entries have not had a full check yet.
- **Before the final edition:** add the cover, run a full fact-check of the practical sections, clear [`ebook/CHECKS.md`](ebook/CHECKS.md), and set `edition` to `"final"` (see [`ebook/PUBLISHING.md`](ebook/PUBLISHING.md)).

The research manuscript (`manuscript/`, about 290,000 words) remains the source material.
