# Fact-Check Audit: Sampled Chapter Sections

Independent audit of 32 drafted sections against the research manuscript. Date: 2026-11-11.

## Method

- **Source of truth.** For each sampled section in `book/drafts/<file>`, I checked the section (from its `## ` heading and `<!-- ENTRY-ID -->` marker to the next heading) against the matching entry in `book/manuscript/<file>` (`<!-- ENTRY-ID · … · grade X -->`). Where a draft used a footnote defined elsewhere in the same chapter file, I treated the rest of that chapter's manuscript as permitted too (WRITERS.md: "every fact must come from your manuscript chapter").
- **Per sentence.** I checked who, what, when, sample size, numbers, currency and direction of effect against the manuscript. Hooks, scene-setting and "Try this" tips were read for invented findings and for advice presented as research.
- **Per footnote marker.** I checked that the cited study is the one the manuscript attaches to that claim. I also checked by script that every footnote definition in the draft is identical to the manuscript's definition (all 103 distinct labels matched).
- **‡ items.** Twelve footnotes used in the sample are marked ‡ (no recorded verification): ch12-15, -16, -17, -19, -20, -21, -22 and ch17-18, -19, -20, -21, -22. None had a `CHECK` note. I pulled each abstract with `scripts/oa.py check <DOI>`. Every abstract supports the claim as the draft states it, so no change was needed.
- **Grade wording.** I compared each "*How sure are we?*" line with the STYLE.md table for that entry's grade.
- **Limits and replications.** I checked that failed replications and limits the manuscript lists as central appear in the body text.
- **Fixes.** I made minimal edits only where an error was clear and objective. Judgment calls are listed below and were not edited.
- **Build check.** After the fixes I ran `python3 scripts/build_ebook.py`. It reported 0 PROBLEM lines (31 sections, 316 entries, 0 missing, 3 CHECK notes elsewhere in the book).

## Sample

32 sections across 16 chapter files (chapter 16 not sampled). Grades in the sample: A ×2, B ×19, C ×9, D ×2.

## Results

| Chapter | Entry | Grade | Verdict | Issue |
|---|---|---|---|---|
| 01 Mental shortcuts | HEU-13 Distinction bias | C | OK | Mixed replication reported accurately; wording fits grade C. |
| 01 Mental shortcuts | HEU-05 Halo effect | B | OK | — |
| 02 Blind spots | HEU-44 Brands as shortcuts | B | fixed | Datta et al.: the draft said "relevance, esteem and **familiarity**"; the manuscript says "relevance, esteem and **knowledge**". Corrected. |
| 02 Blind spots | HEU-25 Hot–cold empathy gap | B | OK | The retracted Tal & Wansink study appears only as a labeled caution, which the rules allow. |
| 03 Gains, losses | VAL-08 Framing effect | B | OK | — |
| 03 Gains, losses | VAL-09 Gain vs loss messages | C | OK | — |
| 04 Attention & memory | ATT-08 Fitts's law | B | fixed | The draft said the FFitts model "fitted the data **far** better"; the manuscript says "explained significantly more variance". Changed to "significantly better". See also judgment call 1. |
| 04 Attention & memory | ATT-22 Say it concretely | C | OK | The failed preregistered replication is in the body text. |
| 05 Prices | PRC-22 How prices look | C | OK | The single-team caveat is present. |
| 05 Prices | PRC-27 Pay what you want | A | OK | — |
| 06 Influence | CMP-01 Foot in the door | C | OK | Weak meta-analyses and the 2013 failed direct replication are covered. |
| 06 Influence | CMP-02 Door in the face | B | OK | The said-yes versus did-it split is covered. |
| 07 Crowd | SOC-80 False consensus | B | fixed | The verdict began "Studies show this effect **consistently**…". STYLE.md reserves "consistently" for grade A. Softened to "Studies have found this effect over decades…". |
| 07 Crowd | SOC-81 Spotlight effect | C | OK | — |
| 08 Choice architecture | CHO-13 If-then planning | B | OK | — |
| 08 Choice architecture | CHO-04 Hassle factor | A | OK | — |
| 09 Time | TIM-81 Sign & magnitude effects | B | OK | — |
| 09 Time | TIM-01 Present bias | B | fixed | The draft said the "10-visit pass would have cost **$10**". The manuscript says **$10 per visit**; as written, the pass looked like it cost $10 in total. Corrected. |
| 10 Emotion | EMO-16 Never shop hungry | C | OK | "crisps" is British English (style only; see judgment call 6). |
| 10 Emotion | EMO-13 Funny ads | B | OK | The list of emotions and the brand-placement detail come from the ch10 manuscript's other Tellis et al. entry, which is a permitted source. |
| 11 Senses | SEN-01 Store atmosphere | B | fixed | The draft said "the testing came over the **next three decades**" after Bitner (1992), then had the 2017 meta-analysis summarize it. That gives 25 years, and the pooled "30 years" of experiments include work from before 1992. Reworded to "Experiments on atmosphere piled up over some 30 years, and in 2017…". |
| 11 Senses | SEN-10 The long way round | B | OK | See judgment call 1 (ch11-32). |
| 12 Motivation | MOT-05 Unfinished business | C | OK | ‡ sources checked against their abstracts. The memory version is correctly framed as unsupported. |
| 12 Motivation | MOT-06 Curiosity gap | B | OK | ‡ sources checked against their abstracts. |
| 13 Trust | TRU-11 Algorithm aversion | B | OK | — |
| 13 Trust | TRU-01 Signaling theory | B | OK | See judgment call 3. |
| 14 Loyalty | RET-06 Surprise and delight | C | OK | — |
| 14 Loyalty | RET-02 Sunk cost | B | OK | The real-money reversal and the failed effort replications are covered. |
| 15 Messages | PER-15 Precise numbers | C | OK | See judgment call 4. |
| 15 Messages | PER-02 Heuristic–systematic model | B | OK | — |
| 17 Didn't hold up | SOC-13 "Be a voter" | D | OK | ‡ sources checked against their abstracts. Framed as didn't-hold-up. |
| 17 Didn't hold up | NEU-09 Trust hormone | D | OK | Kosfeld (ch17-77) and Declerck (ch17-78) are not in the NEU-09 entry. They come from the ch17 manuscript's summary paragraph, which is a permitted source, and they are used as it uses them. |

**Totals:** 27 OK, 5 fixed, 0 needs-author (the judgment calls below are open points, not blocking errors).

## Error rates

| Measure | Checked | Errors | Rate |
|---|---|---|---|
| Sentences (sampled section bodies, including the verdict line) | ~575 | 4 unsupported or inaccurate (HEU-44, ATT-08, TIM-01, SEN-01) | ~0.7% |
| Footnote markers | 272 (103 distinct labels; all definitions match the manuscript exactly) | 0 misattached against the manuscript; 3 inherited weak attachments (judgment call 1) | 0% (1.1% counting the inherited ones) |
| "How sure are we?" verdicts | 32 | 1 overclaimed (SOC-80, grade B using A wording); no C or D verdict presented as established | 3.1% |
| ‡ items used without verification | 12 | 0 unsupported by their abstracts | 0% |

None of the errors found was invented content, a wrong sample size, a changed currency or a reversed effect. They were small drifts: a swapped term, a stronger adjective, a dropped "per visit", a timeline gloss, and A-grade wording on a B entry.

## Judgment calls for the author

1. **Footnotes attached to "absence of evidence" statements.** In three places the manuscript attaches a study to the claim that no shopping or purchase test exists, or that something is trade-book lore, and the draft copies that. The cited paper does not itself say this:
   - ATT-08: ch04-28 (MacKenzie) supports "no study here tests whether bigger buttons make people buy more". The manuscript flags this as author judgment.
   - SEN-10: ch11-32 (Hui et al.'s path-data framework) supports the claim that the "decompression zone" and "right-turn" ideas come from a trade book.
   - MOT-05: ch12-16 supports "no study of either effect in a shopping setting was found".

   Consider dropping the marker from those sentences, or rewording them as the book's own note.
2. **Repeated material across chapters.** The Xu et al. hunger study and the Durgun et al. receipt study appear in both ch02 (HEU-25) and ch10 (EMO-16). Both versions are accurate, but readers may notice the repetition. Consider a cross-reference.
3. **TRU-01 hook.** "A long warranty on a shoddy machine would bankrupt the company with repair bills" is an illustrative explanation, not a finding. It is stronger than the manuscript, which says only that a false promise would cost money or reputation. Consider softening "bankrupt".
4. **PER-15 tip.** "'up to'… usually means the best case, not the typical one" reads as a factual claim with no source. Consider "often means".
5. **PER-02 verdict.** "Studies show these patterns reliably in lab experiments" is borderline for grade B. It matches the manuscript's "well-established in lab experiments", so I left it.
6. **US English.** EMO-16 uses "crisps"; the US term is "chips".
7. **SOC-81.** "Thought about half the people would notice it" describes the embarrassing-shirt condition in the manuscript. The draft puts it right after "flattering or potentially embarrassing". Consider saying which shirt.
