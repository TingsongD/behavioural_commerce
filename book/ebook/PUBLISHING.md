# Publishing Kit: *You Thought It Was Your Idea*

Everything needed to publish the reflowable EPUB 3 (`book/ebook/build/you-thought-it-was-your-idea.epub`) across **Amazon KDP**, **Apple Books**, **Google Play Books**, **Kobo Writing Life**, **Barnes & Noble Press**, and global/library aggregators (**Draft2Digital** / **IngramSpark**).

Copy-paste descriptions, BISAC/Thema codes, and 7 KDP backend keywords live in **[STORE_METADATA.md](STORE_METADATA.md)**.

---

## 1. Current Readiness Status

| Requirement | Status | Action Needed Before Clicking "Publish" |
|---|---|---|
| **Manuscript & Structure** | Ready | 20 balanced chapters in 9 parts, ~313k words, 317 entries, 23 tables, 22 embedded figures, `0` draft linter problems, `0` draft `CHECK` notes |
| **W3C EPUBCheck & EAA Accessibility** | Ready | Passes `epubcheck` with **0 fatals, 0 errors, 0 warnings**; includes stable UUID, OPF subjects/description, Kindle Start-of-Content (`bodymatter` + `<guide>`), clean section `<title>`s, alt text on all 22 figures, and European Accessibility Act (EAA) `schema:*` metadata |
| **Fact-Check Sign-Off (`edition`)** | **Ready (`final`)** | All `3` draft `CHECK` notes and all `911` research items in [CHECKS.md](CHECKS.md) are cleared (`0` open items; audit log in `data/principles/*.json` `verification.resolved_notes`); `"edition"` is set to `"final"` in [settings.json](settings.json) |
| **Cover Image (`book/ebook/cover.jpg`)** | **Pending (author-supplied)** | Save final cover as `book/ebook/cover.jpg` (**1,600 × 2,560 px**, 1:1.6 ratio, RGB JPEG, < 5 MB) and run `bash scripts/rebuild.sh` so it embeds cleanly inside the EPUB |
| **ISBN (Optional)** | Optional | KDP, Apple Books, Google Play, and Kobo do not require an ISBN (in Canada, free ISBNs are available via *ISBN Canada*). If you assign one, add `"isbn"` to [settings.json](settings.json) and rebuild. Use a separate ISBN for paperback/hardcover. |
| **Device Preview** | Ready for visual check | Visually inspect the final EPUB in **Kindle Previewer** (free from Amazon) and **Apple Books** (or Thorium Reader / Calibre) in both light and dark modes once `cover.jpg` is added |

---

## 2. Wide Distribution Matrix (Zero Duplicate Listings)

Uploading directly to the Big 4/5 gives better dashboards, faster updates, and full royalties; using **one** aggregator handles Barnes & Noble (if outside the US), international retailers (Tolino, Vivlio, Smashwords, Everand), and public libraries (OverDrive, Hoopla, BorrowBox, Baker & Taylor).

> **Important:** Never enroll in **KDP Select** if you plan to publish wide (KDP Select mandates 90-day Amazon exclusivity for the ebook). Never send the *same* store both direct and through an aggregator—uncheck Amazon, Apple, Kobo, and Google Play inside Draft2Digital if uploading to them directly.

| Platform | Portal | Route | What to Upload | Key Rules & Notes |
|---|---|---|---|---|
| **Amazon Kindle (KDP)** | `kdp.amazon.com` | **Direct** | EPUB + separate `cover.jpg` | Inspect in **Kindle Previewer** first. Do **not** enroll in KDP Select for wide release. Answer the AI-assistance disclosure form honestly. Start-of-Content (`<guide type="text">`) opens readers straight to the Introduction. |
| **Apple Books** | `authors.apple.com` | **Direct** | EPUB (must have cover embedded) | Strictly enforces **W3C EPUBCheck** (0 errors/warnings) and cover `>= 1,400 px` on shorter side. Accepts our stable UUID and EAA `schema:*` accessibility tags. |
| **Google Play Books** | `play.google.com/books/publish` | **Direct** | EPUB + separate `cover.jpg` | Google may price-match or discount list prices while still paying royalty on your list price (verify current terms in Partner Center). |
| **Kobo Writing Life** | `kobo.com/writinglife` | **Direct** | EPUB (+ cover upload) | Automatically converts clean EPUB 3 to KEPUB for Kobo e-ink devices. Strong in Canada, Europe, and Japan; also offers direct OverDrive library opt-in (avoid duplicating with Draft2Digital's OverDrive channel). |
| **Barnes & Noble Press** | `press.barnesandnoble.com` | Direct (US/UK/CA) *or* via **Draft2Digital** | EPUB + `cover.jpg` | If direct onboarding isn't convenient in your country, distribute to B&N cleanly through Draft2Digital instead. |
| **Libraries & Global Stores** *(OverDrive, Hoopla, BorrowBox, Tolino, Vivlio, Everand, Smashwords)* | `draft2digital.com` *(or PublishDrive / IngramSpark)* | **Aggregator** | EPUB + `cover.jpg` | Uncheck any store where you uploaded directly (Amazon, Apple, Google, Kobo, B&N) so you never create duplicate store pages. |

---

## 3. Cover File Specification

When supplying `book/ebook/cover.jpg`:

- **Dimensions:** **1,600 × 2,560 pixels** (exact 1:1.6 portrait ratio; satisfies KDP's ideal spec and exceeds Apple's 1,400 px minimum short side).
- **Format & Color:** **RGB JPEG** (never CMYK — KDP/Apple/Kobo reject or distort CMYK), high quality, under **5 MB**.
- **Typography:** Title and author name must remain crisp at **80 px thumbnail width** on phone screens.
- **Store Content Rules:** Do **not** put prices, "Free," promotional stickers, or unverified review blurbs on the cover image.
- **Verification:** Once saved to `book/ebook/cover.jpg`, `scripts/build_ebook.py` automatically checks RGB mode, dimensions, and file size, embeds it with `properties="cover-image"`, and adds the `cover` landmark.

---

## 4. Pricing, Royalties & AI Disclosure

- **Pricing & Royalties:**
  - **Amazon KDP:** 70% royalty applies in the **$2.99–$9.99 USD** range (minus a small per-MB delivery fee; at ~2.0–2.3 MB with all 22 figures + cover, the delivery fee is roughly **$0.30–$0.35**). Above $9.99, KDP drops to 35% royalty—so **$7.99–$9.99** is typically the sweet spot for a 313k-word illustrated reference book on KDP.
  - **Apple Books:** Flat **70%** royalty at any price point, zero delivery fees.
  - **Kobo Writing Life:** **70%** royalty at $2.99+ (45% below $2.99), zero delivery fees.
  - **Google Play Books:** Typically **70%** across major territories.
  - **Draft2Digital:** Takes ~10% of retail price (~60% net to author) for aggregated channels.
- **AI-Assistance Disclosure:** Amazon KDP asks at upload whether text, images, or translations were generated or assisted by AI. Answer each platform's questionnaire honestly (remembering that the chapters were drafted with AI assistance and fact-checked against published peer-reviewed records). No AI banner is printed on the copyright page per `settings.json`.
- **European Accessibility Act (EAA):** Enforced across EU ebook storefronts since June 2025. Our build automatically embeds EPUB Accessibility 1.1 `schema:*` metadata (`accessMode`, `accessModeSufficient`, `accessibilityFeature`, `accessibilityHazard`, `accessibilitySummary`), descriptive `alt` text on all 22 charts/diagrams, clean section `<title>` tags, semantic `epub:type` roles, and reflowable dark-mode-safe CSS.

---

## 5. Final Release Sequence (Run Right Before Upload)

Once you have (1) cleared `CHECKS.md`, (2) saved `book/ebook/cover.jpg`, and (3) optionally added your ISBN in `book/ebook/settings.json`:

```bash
# 1. Re-verify all DOIs against Crossref/OpenAlex for new retractions
python3 scripts/recheck_retractions.py

# 2. In book/ebook/settings.json, change "edition": "review" -> "edition": "final"

# 3. Rebuild figures, catalog, manuscript, EPUB, DOCX, and preview HTML, then run EPUBCheck
bash scripts/rebuild.sh

# 4. Run strict draft + EPUB validation checks (must exit 0 with 0 errors and 0 warnings)
python3 scripts/check_draft.py book/drafts/[0-9]*.md
python3 scripts/check_epub.py
```

Then visually spot-check `book/ebook/build/you-thought-it-was-your-idea.epub` in **Kindle Previewer** and **Apple Books** (checking cover, Title Page, Copyright Page, TOC, several charts/tables in light & dark mode, and pop-up endnotes), and upload with the fields from [STORE_METADATA.md](STORE_METADATA.md).
