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

## Audit of practical sections (2026-11-12)

### Method

- **Rules applied:** `book/EXPANSION.md` and `book/STYLE.md`, with the chapter 16 model entry ("The Brain's 'You're Out of Step' Signal") as the benchmark.
- **Deep check (Part 1):** for each sampled entry I read the three new blocks ("How to use this in daily life", "Keeping it from clouding your judgment", "How companies and governments use it"). For every footnote I looked up the study in `book/manuscript/*.md` by its full reference text and compared each claim and number with the manuscript summary, or with `verified_findings` in `data/ethics.json`. For each named company, brand, agency or place I checked that the source names it. Where a draft relied on a ‡ item, I ran `python3 scripts/oa.py check <DOI>` and read the abstract. Regulation statements were compared with the `verified-primary-source` items and their `reader_summary` lines.
- **Footnotes:** a script compared every new-label definition (`[^chNN-xN]`) in chapters 01–14 with every manuscript footnote line and every ethics.json `apa` string, character for character.
- **Whole-book scan (Part 2):** a regex scan of the new blocks in chapters 01–14 for prevalence and authority phrasings ("familiar", "common/standard practice", "many firms/retailers/shops", "routinely", "widely", "often use", "everywhere", "best-known", "most common", "increasingly", "studies/research show(s)" without a footnote) and for about 150 brand and organization names. I checked each hit against the manuscript.
- **Fixes:** minimal edits only (correct, hedge or delete); no footnote labels were added or removed. Chapters 15–17 were not touched. `python3 scripts/check_draft.py book/drafts/0*.md book/drafts/1[0-4]*.md` reports 0 problems after the edits.

### Sample

28 entries, 2 per chapter for chapters 01–14 (the list set by the commissioning editor). Together they contain about 510 sentences in the new blocks, 224 footnote markers (155 distinct labels, 63 of them new `-x` labels) and about 300 checkable factual claims (findings, numbers, descriptions of practice, legal statements).

### Results

| Chapter | Entry | Verdict | Issue |
|---|---|---|---|
| 01 | HEU-17 Easy feels true | fixed | The EITC study was described as covering "a million **people**"; the manuscript says 1 million **households**, all non-filers. Corrected and scope added. The bullet heading "Simpler **government** letters" and "Public agencies have tested…" attributed the letters to agencies the source doesn't name; renamed "Simpler letters for public programs". Deleted the unsourced "readable fonts… are standard practice". |
| 01 | HEU-20 Power of "because" | fixed | "Shops **often** give reasons for…" (unsourced prevalence) changed to "may give". The Luguri claim matches ethics.json. |
| 02 | HEU-62 Healthy must mean boring | OK | See judgment calls 4 and 5 (the "taste-first marketing" bullet; an interpretive clause on ch02-79). |
| 02 | HEU-60 Touched by others | fixed | Three claims were stated as fact without a source: open-box items "are discounted **because** buyers feel they've been handled"; condition reports "counter" contamination; the instinct "explains" children's views of hand-me-downs. All three hedged. |
| 03 | VAL-60 Smallest debt first | fixed | **Invented findings.** The "Ignore the minimum" bullet said the 248-person survey found the minimum "strongly correlated" with payments and that showing it "lowered repayments". The manuscript gives only the design of Stewart (2009) and the anchoring explanation. Rewritten from the manuscript: the minimum is the most prominent number and acts as an anchor (ch03-x43); repayments anchored on it are lower and cost more interest (ch03-x44, Sakaguchi). |
| 03 | VAL-05 Sticking with what we've got | fixed | "Automatic enrollment is the **best-known** public use" (unsourced, and the 401(k) case is an employer) changed to workplace pensions plus the existing ch03-24 citation. "Will be used far more" hedged. The EU Art. 22 and FTC click-to-cancel statements match ethics.json. |
| 04 | ATT-19 Hearing your own name | fixed | "One of the few cues that **reliably** cuts through" contradicted the 34.6% re-test; changed to "can". Hedged the unsourced "people tune it out". Changed "among the **best-tested** tools" to "tested at scale". Deleted the causal "That is why so many marketing emails now greet you by name". |
| 04 | ATT-20 It's all about me | fixed | "One of the most reliable memory aids there is" changed to "a well-established memory aid". "Tailoring… is **widespread**" changed to "has been tested". Numbers match (57 studies, 58,454 people; 3.5 million; 40%/50%). |
| 05 | PRC-28 Price fairness | fixed | "Rises blamed on higher costs are judged very differently from ones that seem to exploit a shortage… and helps" is the classic survey claim that this entry's own verdict says "still needs checking"; it isn't in Xia et al. Rewritten to what ch05-90 supports. Deleted "which is where pricing decisions draw the most anger" (not in Campbell et al.). The 6–8% and payday-pricing claims match the sources. |
| 05 | PRC-05 Thrill of the deal | OK | "You saved" messages and deal-led sales events are listed uses in the manuscript; the daily-deal and bundle claims match. |
| 06 | CMP-05 Even a penny helps | fixed | "**Consistently** raises" is grade-A wording; changed to "in the original experiments and later meta-analyses… raised". "Which is **exactly** what the research tests" overclaimed: "round up" and "Every little helps" weren't tested. Hedged. The Altmann and opera-house (Adena & Huck) numbers match. |
| 06 | INF-06 Scarcity | fixed | "These are **everywhere** online" (unsourced) changed to "Shops use…". The urgency and Luguri claims match. The fake-scarcity law line is a general statement, which STYLE.md allows. |
| 07 | SOC-17 One-sided friendship | OK | ‡ sources (Tukachinsky, Breves, Nadroo, Pan) are used as the manuscript summarizes them. The FTC statement matches the reader_summary. See judgment call 6. |
| 07 | SOC-07 Power of stars | fixed | "Retailers put star ratings on product pages, search results **and ads, because** they move sales" was unsourced; reworded to the meta-analytic link (ch07-40). The "clustered on highly rated products" clause comes from the ‡ Khern-am-nuai abstract, checked with oa.py: OK. FTC/EU/UK statements match. |
| 08 | CHO-04 Hassle factor | fixed | "Nobody set out to screen people out" asserted intent the source doesn't address; reworded to the manuscript's congestion channel. Hedged "Businesses mostly… public services often…". The 6/11/18% and 1.4-point figures match. |
| 08 | CHO-03 Make me choose | fixed | "Active choice is **popular with public bodies because**…" (unsourced) cut to the mechanism. Hedged "that's often a sign". The 28 points, EU Art. 22 and GDPR wording match. |
| 09 | TIM-06 Psychology of waiting | fixed | The anger line cited Taylor (1994) for "not knowing why or how long", but Taylor's finding is about provider control and unfilled time; and "can calm you as much as the wait ending" was unsourced. Rewritten to Taylor's finding. "City of Boston" isn't in the manuscript, but the ‡ abstract (oa.py check, 10.1287/msom.2020.0877) names it: OK. The 22.2%/19.2% and 60%/38%/13-month figures match. |
| 09 | TIM-03 Deadline effect | fixed | "'By Friday' **tends to** beat…" was an untested claim stated as a finding; hedged. Mathur, Luguri, Ladeira, the EU 30-day rule and FTC statements all match. |
| 10 | EMO-06 Fired up and sharing | OK | New York Times, YouTube and 22,632 are all in the sources. |
| 10 | EMO-60 Shopping to feel whole | fixed | "Only the first one actually closes the gap" goes beyond Mandel et al.'s typology; changed to "tackles the gap itself". "Indonesian bank that markets platinum credit cards to high-income customers" isn't in the manuscript but is verbatim in the ‡ Bursztyn abstract (oa.py check): OK. |
| 11 | SEN-10 The long way round | fixed | "Placing everyday necessities to lengthen the path… are **standard practice**" (and see audit judgment call 1 on trade-book lore) replaced by a hedged line that says no published test of that layout exists, plus the Hui et al. citation. The Vogel, Rozin and van Kleef numbers match. |
| 11 | SEN-01 Store atmosphere | fixed | The draft called North et al.'s study "a **wine shop**" (it was a wine display in a shop) and Biswas & Szocs "stores **scented with cookies**" (indulgent-scent studies partly run in stores). Corrected. Hedged "Few businesses publish…" and "are common practices". |
| 12 | MOT-19 Turning life into a game | fixed | "**The best** evidence for gamification comes from health" changed to "Some of the strongest". 240 apps / 95% / seven types matches ethics.json. |
| 12 | MOT-03 Focus on the smaller number | fixed | Style only: "£300 / £200" changed to "$300 / $200" for US English. Claims match Koo & Fishbach, Wiebenga & Fennis, Kluger & DeNisi and Villar et al. |
| 13 | TRU-01 Putting your money where your mouth is | fixed | Three overstatements of signaling theory: "are the ones people believe", "a signal persuades… because people assume", and "**increasingly** illegal". All hedged. Taobao, eBay and Senegal are named in the sources; FTC/EU/UK statements match. |
| 13 | TRU-11 Trusting the machine | fixed | "A simple formula or app **often** does better than gut feel" changed to "can". Castelo, Burton, Dargnies, Tucker and Crolic match. |
| 14 | RET-03 Sticking with what you've got | fixed | Hedged "often smaller than they feel" (an untested bullet stated as fact). The 401(k), 28-point, fresh-start, Handel and Ascarza claims match. |
| 14 | RET-60 Double jeopardy | fixed | "A lesson drawn **widely** in this literature" changed to "an implication drawn in this literature" (the manuscript's words). "Firms can't escape it by switching to a different loyalty measure" overgeneralized Dawes et al.'s single spend-per-buyer result; narrowed. |

**Totals:** 4 OK, 24 fixed, 0 needs-author. Most fixes are one-clause hedges. The substantive ones are VAL-60, PRC-28, TIM-06, HEU-17 and SEN-01.

### Error rates (sample)

| Measure | Checked | Errors | Rate |
|---|---|---|---|
| Factual claims (findings, numbers, practice descriptions, legal statements) | ~300 | 40 unsupported or overstated. **7 substantive:** invented Stewart findings (VAL-60), the unverified cost/shortage claim (PRC-28), the misattributed Taylor finding (TIM-06), people vs households in the EITC study (HEU-17), the unsourced "government" attribution (HEU-17), the wine-shop and cookie-store descriptions (SEN-01), and "reliably" against a 34.6% result (ATT-19). **33 unsourced generalizations** ("often", "standard practice", "best-known", causal "that is why", intent). | ~13% overall; ~2.3% substantive |
| Named real companies, brands, agencies, places and government actions | 19 (FTC ×5, EU rules ×6, UK DMCC ×2, Taobao, eBay, Yelp, YouTube, *New York Times*, City of Boston, Indonesian bank, Senegal) | 1 unsourced attribution ("government letters / public agencies", HEU-17). Boston and the Indonesian bank are sourced only through ‡ abstracts (oa.py-checked). | ~5% |
| New footnote definitions in the sample | 63 (55 research, 8 regulation) | 0 not verbatim. The 55 research definitions match a manuscript footnote line or an ethics.json `apa` exactly. The 8 regulation definitions follow the ch16-x11 style and cite only instruments marked `verified-primary-source`. | 0% |
| New footnote definitions, whole of chapters 01–14 | 488 | 0 wrong. 441 match a manuscript footnote line or `apa` exactly. 46 are regulation-style, built from verified-primary-source items (FR/OJ/legislation.gov.uk citations, all present in ethics.json). 1 (ch08-x1, Reeck et al.) is copied verbatim from the Appendix D bibliography line rather than a footnote line. | 0% |
| Regulation statements in the sample | 13 | 0 mismatches with `reader_summary` or the instrument text | 0% |
| "Illustration:" items | 9 in the sample; all in chapters 01–14 grep-checked | 0 imply a real event (every one uses "could…" or "hypothetical") | 0% |

### Part 2: whole-book scan (chapters 01–14, new blocks only)

The scan returned 189 hits. Most were benign: "unfamiliar" or "familiarity", existence statements followed by "we found no study", or sourced names. Every brand or organization name the scan found is named in the manuscript or a checked ‡ abstract: Amazon, Lyft, Expedia, Opower, Facebook (the A/B tests), Pepsi and Coke, eBay and eBay Motors, Taobao, YouTube, Yelp, *New York Times*, Boston (the condo study and the city app), Senegal and Indonesia. No unsourced brand was found.

Fixed or softened (beyond the sample):

| Chapter | Hit | Change |
|---|---|---|
| 01 | "'Was' prices… are the **most common** commercial anchors" | "everyday commercial anchors" |
| 01 | Identical logo "is a **standard way**" | "is one way" |
| 02 | "**Many firms** under-promise and over-deliver…" | Attributed to the research notes, "we found no study naming a firm" |
| 02 | Self-deprecating ads "**are common**"; going off a band "**is common**" | "Some ads…"; recast as a conditional |
| 03 | "That's one reason **many shops** let you pick products up" | "may be one reason shops…" |
| 04 | "**Many firms** invest in visual polish"; image-led ads "are **standard practice**. The research shows why"; "Ending on a high is **common practice**" | "Firms can…"; "Businesses use… The research suggests why this can work"; "Businesses try to end on a high" |
| 05 | Reference prices "one of the **most regulated** corners… **because** the research shows"; wine-scanner studies "**often used** to sell neuromarketing"; "**most common** 'free'"; "Mental accounting is **so familiar** that much of it is built in"; "**among the most common** framings"; BNPL "**increasingly** regulated"; "**best-known** case" of a charity test; "Discount stores… and **many retailers** use 9-endings"; "**Boutiques and upmarket restaurants** favor whole numbers" | Each hedged or cut back to the manuscript's listed use ("Sellers use 99-endings to signal value", etc.) |
| 06 | "That reward is **why ratings appear everywhere**"; endorsements "**increasingly** illegal" | "helps explain why sellers display ratings"; "now illegal in several places" |
| 07 | "The best-known use is **a utility's energy report** that added a smiley face" (SOC-02) | **Factual fix.** Schultz et al. (2007) was a researchers' field experiment, not a utility's report. Also changed "the **industry's** best-known fix" (SOC-03) and "The best-known uses are…" |
| 08 | "Defaults are the **signature tool** of government nudge units, and **one of the most common** in business" | "Defaults are used both by governments and by businesses." |
| 09, 10, 13 | "**increasingly** regulated", "Rules **increasingly** require", "Governments **increasingly** force" | "regulated in some places", "Some rules now require", "Some governments now require" (the FTC and UK specifics that follow are verified-primary-source) |

Left as they are (sourced as practices, wording only): the chapter 11 "is a common practice" / "standard practice" bullets (tempo, themed playlists, red tags, lighting, open displays, packaging sounds, queues, elongated packs, product photography, food photography). Each matches a "How businesses use it" line in the ch11 manuscript, and none names a firm. See judgment call 2.

### Judgment calls for the author

1. **‡ abstracts as the only source for names.** "City of Boston" (TIM-06, ch09-x13) and "an Indonesian bank" (EMO-60, ch10-x12) aren't in the manuscript. They come from abstracts I checked with `oa.py`, which EXPANSION.md allows. Kept. Consider adding these details to the manuscript so the next fact-checker doesn't have to re-run the check.
2. **Prevalence words over listed practices.** Many "How companies… use it" bullets turn a manuscript "How businesses use it" line into "X is common/standard practice". The practice is sourced; its prevalence isn't. I softened these where they made a causal or superlative claim, and left chapter 11's neutral ones. A house rule would settle it, for example "describe the practice; don't rate how widespread it is".
3. **Non-standard openers.** Chapter 11 opens seven "Keeping it…" lists with "These practices are mostly untested; one…", and chapter 12 puts the tested bullets first and then "The rest are practical habits…". Both stay honest about which bullets are tested, but they depart from the required opening sentence. Not changed.
4. **HEU-62 "Taste-first marketing".** A plausible hypothetical written as a plain statement ("Food brands may lead with taste…"), with a note that no study names a firm. Acceptable under the "say plainly" option. Could be relabelled "Illustration:" for consistency.
5. **Footnote stretched to an interpretation.** In HEU-62, ch02-79 (Briers et al.) is attached to "it tells everyone… that the vegetables are the unpleasant part". The study reports the backfire, not this mechanism. Consider moving the marker to the first clause only.
6. **SOC-17 disclosure.** "Disclosure helps on average" rests on Eisend et al. (ch07-x25). The same chapter's Nadroo meta-analysis found no significant effect of disclosure on purchase intentions. Both are cited, but a reader may sense the tension. Consider "Disclosure helps most people recognize an ad…".
7. **ch08-x1** is verbatim from the Appendix D bibliography, not from a chapter footnote line. It counts as a manuscript source, but the matching claim ("defaultless defaults") appears in the ch08 manuscript only as a business-use bullet, with no study summary.
8. **Repetition across entries.** The Opower energy reports, the Vogel supermarket trial, the YouTube prebunking study, Luguri & Strahilevitz, and the Senegal lamps each appear in three to six entries' new blocks, sometimes at full length. EXPANSION.md asks for one line and a pointer after the first use. A copy-edit pass could trim them.


The fact-check of the practical sections in chapters 15–17 is in [AUDIT-ch15-17.md](AUDIT-ch15-17.md).
