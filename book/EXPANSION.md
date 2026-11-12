# Brief: Adding Practical Sections to Every Entry

The author approved a new entry shape. Every effect now also gets three practical sections: how to use it, how to keep it from clouding your judgment, and how companies and governments use it.

**Model:** the section "The Brain's 'You're Out of Step' Signal" in [`drafts/16-ch16-what-brain-scans-can-and-can-t-tell-us.md`](drafts/16-ch16-what-brain-scans-can-and-can-t-tell-us.md). Read it first and match its tone, depth and labelling.

## What to change in each entry

**Keep the existing prose.** The scene, the explanation, the studies and the limits have already been fact-checked, so don't rewrite them. Insert new material using targeted edits; don't rewrite the whole file.

After the entry's existing "where you'll see it" sentence or paragraph, and before **Try this:**, insert these three blocks:

1. **`**How to use this in daily life**`** (about 150–200 words)
   - Constructive uses: for your own habits, your family, your team, or honest persuasion.
   - Include any catch, such as a backfire the research found.
   - End by noting how the effect shows up in the reader's own reactions, if that fits.
2. **`**Keeping it from clouding your judgment**`** (about 150–250 words)
   - Open with *"These are practical habits, not tested remedies:"*, then give 3–5 bold-led bullets.
   - Focus on truth-seeking: separating your own view from the pressure, checking the evidence, and slowing down at the right moment.
   - If a bullet is backed by a study in your sources, cite it and drop the "not tested" framing for that bullet.
3. **`**How companies and governments use it**`** (about 150–250 words)
   - Use bold-led bullets of **real, sourced examples** (see "Sources" below).
   - Cover commercial uses, public-sector or government uses where sources exist, and the pushback where relevant: regulation, backfires and failures.
   - Add one framing sentence where needed, for example: "None of these organizations are reading your brainwaves…".

**Then:**
- **Try this:** keep the existing line, or replace it with a sharper single action.
- *How sure are we?* Keep it. Add at most one sentence if the new examples rest on stronger or weaker evidence than the core effect.

**Budget:** about 500–650 added words per entry. Avoid repetition across entries: if the best example already appears in another entry or chapter, give it one line and a pointer ("see Chapter 7") rather than repeating it.

## Sources: real examples only

The examples you may use come from:
- **Any file in `book/manuscript/`.** All of it is verified, and the "How businesses use it" lists and the key studies are good places to look.
- **`data/ethics.json`:** the `research` items (use `verified_findings`), and `regulation` items whose `verification` is `verified-primary-source`.
- **Items marked ‡**, but only after running `python3 scripts/oa.py check <DOI>` and confirming the abstract supports the claim.

**Never name a real company, brand, agency or government action unless your source names it.** If you have no verified example:
- write a short, clearly hypothetical illustration starting with *"Illustration:"* ("A retailer could, for instance…"), and never imply it actually happened; or
- say plainly that you found no published study of the effect being used deliberately.

**Describe a practice; don't rate how common it is.** "Some retailers show…" is fine when a source shows the practice. "Most retailers", "standard practice", "increasingly" or "the signature tool of…" need a source that measures prevalence.

**Never invent statistics.** Numbers must appear in the source you cite.

## Footnotes for new citations

- Give each new citation a fresh label in your chapter's namespace: `[^chNN-x1]`, `[^chNN-x2]`, and so on.
- Copy the definition **verbatim** from the source line in `book/manuscript/` (or the `apa` field in `data/ethics.json`), and add it at the end of your file.
- Never reuse another chapter's label. If you cite something already footnoted in your own chapter, reuse that label.

## Pointers and statistics

- **Appendices:** the book's appendices are Appendix A (how the evidence was checked), Appendix B (Persuasion, Ethics and the Law: dark patterns and regulation) and Appendix C (glossary). Point readers to Appendix B for laws.
- **No effect-size statistics** (r, d, g and so on) in reader text. Describe the size in words. `check_draft.py` flags them.

## Myths chapter (chapter 17)

For the seven grade-D entries, use three adapted sections:
- **What to do instead**
- **Keeping it from clouding your judgment**
- **Who still sells it**: only sourced examples, or a labelled illustration

The short watchlist items at the end of the chapter don't get the new sections.

## Finish

1. Run `python3 scripts/check_draft.py <your file>` and reach **0 problems**. Don't run `build_ebook.py`, since other writers are working at the same time.
2. Edit only your own chapter file.
3. Don't run git.
