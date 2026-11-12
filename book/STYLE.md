# Style Guide for the Book

These are the rules for turning the research manuscript into chapters. They keep the book readable and keep it honest to the evidence.

## Voice

- **Write for a curious general reader,** not a researcher. Use short sentences and concrete examples, and explain any term the first time it appears.
- **Lead with the story** (the classic study or an everyday scene), then the idea, then the evidence, then what the reader can do.
- **Use the reader-friendly name** (the `display_name`) as the heading, and give the researchers' name once: "*Researchers call this left-digit bias.*"
- Be warm but not breathless. Avoid "shocking", "mind-blowing" and "scientists have proven".

## The shape of each entry

1. A hook: a scene, a question or the one-liner
2. What it is, in plain words
3. The classic study, told as a story
4. What later research found, including where it didn't hold up
5. Where you'll see it, and how businesses use it
6. How to protect yourself
7. How to use this in daily life
8. Keeping it from clouding your judgment (practical habits, labelled as untested unless a study backs one)
9. How companies and governments use it (real, sourced examples only; otherwise a labelled "Illustration:")
10. How sure are we? (one or two sentences)

Approved 2026-11-12: every entry has all three practical sections (7–9 before *How sure are we?*). See [`EXPANSION.md`](EXPANSION.md) and the model entry "The Brain's 'You're Out of Step' Signal" in chapter 16. With them, an entry is about 1,000–1,200 words.

## Match your words to the evidence grade

| Grade | Say | Don't say |
|---|---|---|
| **A** (strong) | "Research consistently shows…", "large real-world studies find…" | "proven", "always" |
| **B** (solid, with caveats) | "Studies show… especially when…", "in many settings…" | "always", "everyone" |
| **C** (mixed) | "Some studies find… others don't", "the evidence is mixed" | Anything that presents it as established |
| **D** (didn't hold up) | "A famous claim that didn't survive replication" | Presenting it as true, even in passing |

Mention the grade in plain words at the end of each entry ("How sure are we?"). The book's credibility depends on readers seeing that we tell them when something is shaky.

## Facts and citations

- **Use only facts that appear in the research manuscript** (`book/manuscript/`). It already leaves out everything marked unverified.
- **Anything marked ‡** has no recorded verification. Check it against the source before you use it.
- **Every study you mention needs its footnote.** Keep the footnote when you rewrite a sentence.
- **Quote numbers exactly as the source gives them** ("about half", "21 million passengers"). Don't round them up or make them sound more dramatic.
- **Never cite a retracted paper as evidence.** Retracted work appears only in the Myths part, labelled as retracted.
- **Don't name individual researchers' misconduct** beyond what is in `data/watchlist.json` and verified. If in doubt, describe the retraction, not the person.
- **Describe a practice; don't rate how common it is.** Words like "most", "standard practice" and "increasingly" need a source that measures how widespread it is.
- **Reader tips are advice, not findings.** Phrase them as suggestions ("Try rounding prices up in your head") unless a study tested the tip.

## Regulation

- Keep legal statements general ("many countries now ban fake reviews") unless the item is marked `verified-primary-source` in `data/ethics.json`.
- Re-check any specific law, date or rule just before the manuscript goes to print. Laws change.
- Include the "not legal advice" disclaimer in the appendix.

## Before the manuscript goes to print

1. Work through the fact-check queue for every entry you use (`docs/catalog/fact-check-queue.md`). Check the `why_it_happens` and classic-study sections against the source too, since the audit found these were the most often overstated.
2. Re-run the retraction check on every reference: `python3 scripts/recheck_retractions.py`.
3. Re-check the regulation items (see `docs/open-decisions.md`).
4. Rebuild: `python3 scripts/build_book.py --export`.
