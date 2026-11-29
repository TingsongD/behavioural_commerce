# Brief for Chapter Writers

You are writing one chapter of *You Thought It Was Your Idea: The Science, Myths, and 317 Tested Ideas Behind Every Purchase*, a popular-science ebook for general readers.

## Read first

1. [`STYLE.md`](STYLE.md): voice, evidence wording and citation rules. Follow it strictly.
2. **The model chapter:** [`drafts/06-ch06-how-price-tags-and-discounts-fool-the-eye.md`](drafts/06-ch06-how-price-tags-and-discounts-fool-the-eye.md). Read at least its opening and the first four sections. Match its voice, its section shape and the "**Try this:**" / "*How sure are we?*" endings.
3. **Your source:** your chapter's file in [`manuscript/`](manuscript/). It contains only verified material, plus the footnote definitions.

## Each section follows the pilot's shape

1. A second-person everyday scene or question.
2. What it is, in plain words, then "*Researchers call this X.*" (skip that line if the reader-facing name already is the research term).
3. The key study told as a story, with names and real numbers.
4. What later research found, including limits and failed replications, in the body text rather than a footnote.
5. Where readers will meet it.
6. **Try this:** a tip, worded as a suggestion.
7. *How sure are we?* Use the wording for the entry's grade from the table in STYLE.md.

## Chapter structure

- **First line:** `# Chapter N: Title`, exactly as given to you. Don't add a part heading.
- **Opening:** a scene that draws the reader in, then a short roadmap.
- **Effects:** every effect in the chapter gets its own `## <display name>` heading, with `<!-- ENTRY-ID -->` on the line right below it. Group related effects, write one-sentence bridges between groups, and reorder freely.
- **Ending:** `## The Takeaways`, with 5–7 bullets, then a short "Shopping smarter" checklist (or a fitting equivalent).
- **Length:** about 360 words per effect, plus about 900 for the opening and close. Keep to your target within about ±10%.

## Facts and footnotes

- **Every fact must come from your manuscript chapter.** Not from memory, and not from the wider records.
- **Footnotes:** use the manuscript's labels exactly (e.g. `[^ch01-7]`), placed after the sentence they support. At the end of your file, copy verbatim the definitions of every label you used, and only those. Every study, statistic or named researcher needs its footnote.
- **Items marked ‡** have no recorded verification. You may use one only after you check it yourself:
  1. Run `python3 scripts/oa.py check <DOI> | python3 -c "import sys,json;print(json.load(sys.stdin)[0]['abstract'])"`, taking the DOI from the footnote.
  2. If the abstract supports the claim as the manuscript states it, use it normally.
  3. If it doesn't, or there is no abstract, either leave it out or put `<!-- CHECK: what to verify -->` right after the sentence.
- **Don't strengthen any claim beyond its grade.** Quote numbers exactly as the manuscript gives them.
- **Retracted work** appears only as a cautionary note.
- **Keep it reader-friendly:** no entry IDs, grade letters, DOIs, effect-size statistics or academic jargon in the visible text. Explain a technical term in a clause the first time it appears.
- **Use US English spelling.**
- **Currency:** use `$` for illustrative examples. Amounts reported by a study stay in that study's currency (e.g. "£50", "€10").

## Don't

- Edit any file other than your chapter draft.
- Run git.
