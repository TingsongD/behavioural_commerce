# Publishing Kit: *You Thought It Was Your Idea*

Everything you need to upload the ebook to the stores. Store rules change, so check each platform's current help pages before you upload. The steps below describe how these services generally work.

## 1. Before you upload anything

- [ ] **The book is the final edition.** All chapters are written, [CHECKS.md](CHECKS.md) is cleared, `edition` is set to `"final"` in [settings.json](settings.json), and the book has been rebuilt with `python3 scripts/build_ebook.py`. The build refuses to make a final edition while checks are open.
- [ ] **Author name and publisher** are set in `settings.json`. They replace the `[Author]` placeholder.
- [ ] **The cover** is saved as `book/ebook/cover.jpg`. See section 3.
- [ ] **ISBN (optional for ebooks).** In Canada, ISBNs are free from Library and Archives Canada through *ISBN Canada*. Kindle and Google Play don't require one; Apple Books doesn't either, but some aggregators and libraries do. If you get one, add it to `settings.json` and rebuild. Use a different ISBN for each format (ebook, paperback).
- [ ] **AI-assistance disclosure.** Amazon KDP asks, at upload, whether the book's text, images or translations are AI-generated, and these chapters were drafted with AI assistance. Answer that question honestly, and check whether Apple Books and Google Play currently ask for anything similar. You can also add a line for readers through `ai_assistance_note` in `settings.json`, for example: *"Research checking and drafting were assisted by AI tools; every claim was checked against published sources."*
- [ ] **Read through the whole EPUB** in at least two readers: the Kindle Previewer app (free from Amazon), and Apple Books or another EPUB reader.

## 2. The file to upload

`book/ebook/build/you-thought-it-was-your-idea.epub` is a reflowable EPUB 3 file with a table of contents. Its endnotes appear as pop-up footnotes on most devices. All of the major platforms accept EPUB:

| Platform | Where | What to upload | Notes |
|---|---|---|---|
| **Amazon Kindle** | kdp.amazon.com | EPUB, plus the cover as a separate JPEG | Preview in Kindle Previewer before publishing. KDP gives an ASIN, so no ISBN is needed. KDP Select (exclusivity with Amazon) would stop you selling the ebook on the other stores, so decide this before you enrol. |
| **Apple Books** | Apple Books for Authors (authors.apple.com) | EPUB with the cover embedded | Apple is strict about EPUB validity. Run EPUBCheck first (see section 6). |
| **Google Play Books** | Google Play Books Partner Center (play.google.com/books/publish) | EPUB, plus the cover | Google sometimes adjusts list prices. Check the pricing settings. |
| **Kobo** | Kobo Writing Life (kobo.com/writinglife) | EPUB | Kobo also supplies some library and retail partners. |
| **Everything else** (Barnes & Noble, library platforms, smaller stores) | An aggregator such as Draft2Digital or PublishDrive | EPUB | Uploading direct and through an aggregator for the *same* store causes duplicate listings. Choose one route per store. |

## 3. Cover requirements (you're supplying the cover)

- **Size:** KDP recommends **1,600 × 2,560 pixels** (an aspect ratio of 1:1.6) at 72 dpi or more, in RGB JPEG. That size also works for Apple and Google. Apple wants at least 1,400 pixels on the shorter side.
- **Content:** the title and author name must be readable as a small thumbnail. Don't put review quotes, prices or "free" on the cover. The stores reject those.
- **File:** save it as `book/ebook/cover.jpg` and rebuild. It's then embedded in the EPUB. Upload the same file as the separate cover where a store asks for one.

## 4. Store listing (draft: edit freely)

**Title:** You Thought It Was Your Idea
**Subtitle:** Real-Life Inception and the 316 Tested Mind Hacks Behind Every Purchase

**Description (about 170 words):**

> Why does $9.99 feel so much cheaper than $10? Why do "only 3 left!" warnings work, why does free shipping make us spend more, and why do we keep subscriptions we never use?
>
> *You Thought It Was Your Idea* is a guide to the psychology of buying, built on the research rather than the hype. It covers more than 300 effects from psychology, behavioural economics, marketing science and neuroscience, from anchoring and charm pricing to social proof, defaults, scarcity and loss aversion. Every one was checked against the published research, including the failed replications.
>
> Each effect comes with the study behind it, what later research found, where you'll meet it in shops and online, and how to protect yourself. You'll learn which famous findings stand on solid ground, which are shaky, and which collapsed altogether, along with the retracted papers and hyped brain-scan claims that still circulate in marketing books.
>
> For curious shoppers, marketers who want to persuade honestly, and anyone who wants to know what is really going on in their head at the checkout.

**Keywords (KDP allows 7):** consumer psychology · behavioral economics · pricing psychology · persuasion and influence · why we buy · cognitive biases · marketing psychology

**Categories (pick 2–3; check codes against the current BISAC list):**
- Business & Economics › Consumer Behavior
- Psychology › Cognitive Psychology & Cognition
- Business & Economics › Marketing › General

**Price:** set by you. On KDP, the 70% royalty band applies only within a price range (historically $2.99–$9.99 in the US), and a small delivery fee depends on file size. This text-only book is small.

## 5. After publishing

- Keep the repository as the master copy. To issue a corrected edition, change the drafts or records, rebuild, and upload the new EPUB to each store.
- Before any new edition, re-run the retraction check: `python3 scripts/recheck_retractions.py`.

## 6. Optional: validate the EPUB yourself

Apple and the aggregators reject EPUBs with structural errors. The standard checker is **EPUBCheck** (from the W3C/DAISY project). It wasn't installed in the build environment. To run it yourself:

```bash
pip install epubcheck
```

```bash
python3 -m epubcheck book/ebook/build/you-thought-it-was-your-idea.epub
```

It needs Java installed.
