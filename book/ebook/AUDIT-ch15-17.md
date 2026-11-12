# Fact-check audit: new practical sections, chapters 15–17

Checked 2026-11-12 against the rules in `book/EXPANSION.md` and `book/STYLE.md`.

## Method

- **Sources allowed:** `book/manuscript/*.md` (summaries and footnote lines) and `data/ethics.json` (`research[].verified_findings`; `regulation[]` items marked `verified-primary-source` and their `reader_summary`).
- **Claims:** for each sampled entry, every claim in the new sections ("How to use this in daily life", "Keeping it from clouding your judgment", "How companies and governments use it"; in chapter 17, "What to do instead", "Keeping it…", "Who still sells it") was traced to the manuscript lines that cite the same DOI, in any chapter. A script listed, for each DOI, every manuscript sentence that cites it.
- **Footnotes:** a script compared every `[^chNN-xN]` definition in all three drafts with every manuscript footnote line and every ethics.json `apa`. It also counted the uses of each label.
- **‡ items:** a script found new footnotes whose only manuscript appearances carry ‡. For those outside the SOC-26 model entry, `scripts/oa.py check` was run and the abstract was compared with the draft's wording.
- **Regulation:** every legal statement in the new sections was compared with the ethics.json regulation items and their verification status.
- **Part 2 scan:** a regex scan of the new sections in all three chapters looked for frequency and prevalence words ("familiar", "common", "often", "routinely", "usually", "widely", "everywhere", "popular", "many [companies…]"), brand names (Amazon, Apple, Google, Facebook/Meta, YouTube, Netflix, Uber, eBay, Yelp, Pepsi/Coke, IKEA and others) and "studies/research show". A separate scan listed capitalised names, to catch any other organization. Each hit was checked against the sources.
- `python3 scripts/check_draft.py book/drafts/1[5-7]-*.md` reports 0 problems after the fixes.

## Sample (Part 1 deep check)

| Chapter | Entry | Verdict | Issue |
|---|---|---|---|
| 15 | PER-01 Two Roads to Persuasion | Pass | All numbers match the manuscript: Knoll & Matthes 46 studies/10,357; IRS 35,050; 1 million households. The IRS is named in the source. The laptop example is labelled as an illustration. |
| 15 | PER-09 Messages That Feel Right | Pass | Zhang et al. and Cesario et al. are summarised faithfully. The travel-site example is labelled. The "no government use found" statement is appropriate. |
| 15 | PER-10 From Intention to Action | Pass | 642 tests; 4.2 points from a 33.1% baseline; 47,306 patients and 5%; 87,000 households and 1.3 points (16 percent). All are verbatim from ch08. The gym example is labelled. |
| 15 | PER-17 Asking Instead of Telling | **Minor errors (fixed)** | (1) "many headlines and subject lines address 'you' directly" is a prevalence claim with no source. Replaced with the sourced caveat that the effect varied by topic. (2) "Charities **and public-sector campaigns** have particular reason…": Chu et al. compared nonprofit with for-profit ads only, so the public-sector part was cut. Chu et al. (‡) was checked with oa.py and the abstract supports the 142 samples, freedom threat, small negative effect and nonprofit result. |
| 16 | NEU-06 The Brain's Common Currency | Pass | Banker et al. is summarised correctly. The payment-design list (stored cards, one-click, tokens) matches ch05. There is a clear "background theory, no business use" framing, and the neuromarketing scenario is labelled as an illustration. |
| 16 | NEU-02 The Pepsi Paradox | Pass | Bronnenberg et al.: 9% vs 26% and 12 points match ch02. "Sizable share for health products" is verbatim from ch02. The entry says plainly that no company scans shoppers. |
| 16 | NEU-80 So Close! | **Minor error (fixed)** | The bullet "The urge is strongest straight away" stated an unsourced fact inside the untested-habits list. Replaced with a neutral rationale. Everything else is sourced: 30% vs 15%/45%; 1155 adolescents; the "engineered" wording (Palmer et al.); and loot-box regulation stated generally, as in ch12 manuscript line 512. |
| 17 | HEU-28 Identifiable Victim Effect | Minor wording (fixed in Part 2) | "The one-face appeal is everywhere" overstated prevalence, and the next sentence admits that prevalence is undocumented. Changed to "easy to find". The unit-asking, scope-insensitivity and mail-campaign claims all match sources. |
| 17 | NEU-09 "Trust Hormone" Myth | Pass | eBay is named in Jin & Kato. The solar-lamp and Bower & Maxham (75%–100%) results match ch13. "Who still sells it" names no one, and the agency example is labelled. |
| 17 | NEU-10 Mirror-Neuron Hype | Pass | Elder & Krishna (four studies, dominant hand, reversal for disliked products, intentions not sales) and Knutson & Genevsky ("handful of small studies") match. Nobody is named. |

**Footnote definitions (all three chapters, not only the sample):** every research `x` footnote is a verbatim copy of a manuscript footnote line or an ethics.json `apa`. No label is unused, and none is borrowed from another chapter. The 7 regulation footnotes (ch15-x6, x36, x38, x44; ch16-x11, x15, x34) are written in the approved ch16-x11 style. Each points only to a `verified-primary-source` instrument: FTC Part 465, FTC Part 464, FTC Part 425 (vacatur/ANPRM), Directive 2019/2161, GDPR/ePrivacy, and DMCC Act 2024 with SI 2025/272. The text of each statement matches the item's `reader_summary` or instrument wording.

## Error rates

- **Entries:** 3 of 10 sampled entries (30%) had at least one rule breach (PER-17, NEU-80, HEU-28). All were minor wording issues. 7 of 10 passed clean.
- **Claims:** about 4 problems among about 120 checkable claims in the sample (about 3%).
- **Serious breaches:** none. No sampled entry had an invented number, an unsourced real company or agency, a non-verbatim footnote, an unlabelled hypothetical, a wrong regulation statement, or an implication that organizations read brains.
- **Footnote check, all chapters:** 0 non-verbatim research definitions, 0 orphan labels.

## Part 2: risky-phrasing hits and outcomes

| Location | Phrase | Outcome |
|---|---|---|
| ch15 PER-17 | "many headlines and subject lines address 'you'" | **Fixed**: removed and replaced with the sourced topic caveat |
| ch15 PER-19 | "14 experiments and two Facebook A/B tests reaching 513,151 people" | **Fixed**: in ch05, 513,151 is the A/B-test sample only, so the sentence now says so |
| ch15 PER-13 | "Exclusive application processes and waitlists are common" | **Fixed**: the manuscript lists this as "illustrative; untested", so the prevalence claim was removed |
| ch16 EMO-02 | "Warm, emotional imagery … is a common approach" | **Fixed**: the manuscript (HEU-04) marks this "illustrative; no commerce test", so it is now framed as a possible use with no documented case |
| ch17 HEU-28 | "The one-face appeal is everywhere" | **Fixed**: now "easy to find" (charity appeals and crowdfunding are in the source's "where you'll see it") |
| ch15 PER-05 | YouTube (twice); "240 popular mobile apps … 95%" | OK: YouTube is named in Roozenbeek et al. (ch15-11); the app figure is in ethics.json (Di Geronimo) |
| ch15 PER-16 | "Graphic warnings on cigarette packs are a familiar public-health use" | OK: listed in ch10 "Where you'll see it" |
| ch15 PER-16 | "Security and insurance marketing … often pair a vivid threat" | OK (soft): ch10 lists home-security and identity-theft ads under "Where you'll see it"; the specific company example is labelled |
| ch15 PER-15 | "'kills 99.9% of germs' … are common" | OK: in the manuscript's "Where you'll see it" |
| ch15 PER-14 | "Advertisers also cap how often one person sees an ad…" | OK: repeats already-checked entry prose (the manuscript marks it illustrative) |
| ch15 PER-60 | "sexual imagery … is common practice" | OK: the manuscript says "(common practice)" |
| ch15 PER-08 / ch16 NEU-05 | health messages "often" / "routinely" framed as gains or losses | Left: generic, supported by the volume of framing studies cited; see judgment calls |
| ch15 PER-19 | "Why am I seeing this ad?" links | OK: the manuscript's "Where you'll see it" and Kim et al. |
| ch15 PER-13 | City government, 60% more requests, 13 months | OK: Buell et al. (‡). The oa.py abstract confirms it and names Boston; the draft names no city |
| ch15 PER-13 | IKEA | Effect name only; self-assembly, configurators and meal kits are from the ch12 manuscript |
| ch16 NEU-01 | StubHub (twice) | OK: named in Blake et al. (ch05, ch08) |
| ch16 MOT-08 | "Under-promising delivery times … common customer-service practice" | OK: ch02 manuscript, line 145 |
| ch16 NEU-05 | "Don't lose your points", "losing features" trials "are common" | OK: ch03 manuscript, "How businesses use it" |
| ch16 NEU-05 | "Take-up was low, which is a common pattern" | OK: ch08 ("most people decline") |
| ch16 TIM-02 | "less for money than is often claimed" | OK: ch09 (Augenblick et al.; Imai et al.) |
| ch16 SOC-26 | Yelp, restaurant chain, German hotels | Not edited (author-approved model) |
| ch17 SOC-13 | "Be a Pepper" | OK: ch17 manuscript, line 311 |
| ch17 NEU-09 | eBay | OK: Jin & Kato |

Legal statements found in the scan were all general ("in many places…", "some jurisdictions…") or matched a `verified-primary-source` item. Examples: the EU 30-day "was" price, FTC fees, DMCC total price, the FTC review rule, the GDPR consent definition and the click-to-cancel history. "Several jurisdictions regulate design features for minors" (ch16, SOC-25) and the loot-box statement (ch16, NEU-80) repeat the manuscript's own general wording.

## Judgment calls

1. **‡ sources used in new sections** (ch15-x7, x25, x35, x45, x47). The brief allows them only after an oa.py check, and I could not tell whether the writers ran it. I ran `oa.py check` myself: each abstract supports the draft's wording and none is retracted, so they stay. The ‡ sources in SOC-26 (ch16-x3 to x7, x10) were left alone, as instructed.
2. **ch16-x11 used for the EU 30-day "was" price rule (NEU-03).** That footnote bundles the FTC review rule, the Omnibus Directive and the DMCC Act. It does include Directive 2019/2161, which supports the claim, so it stands. A dedicated footnote would be cleaner.
3. **Research-backed bullets inside "not tested" lists.** In PER-17, the second bullet also cites a study, but the label credits only the third bullet with research. In PER-01, the Eisend bullet cites a finding but sits under the "not tested" label. The citations describe findings, not tests of the habit, so I left them.
4. **Soft prevalence words kept** ("often", "routinely" for health framing; "frequency caps" for advertisers). Each is generic, names no organization, and rests on manuscript "Where you'll see it" lists or already-checked prose. Tightening them would add little.
5. **"Regulators have targeted subscriptions that exploit present bias" (ch16, TIM-02).** The motive is the writer's inference. The sourced fact (the click-to-cancel vacatur) is correct, so I kept it.
6. **Not in scope but noticed:** ch16 NEU-07 still has a writer `<!-- CHECK -->` comment on an uncited fMRI sentence in the existing prose. It was left for the chapter owner.

## Files changed

- `book/drafts/15-ch15-how-messages-change-minds.md`: 4 edits (PER-17 ×2, PER-19, PER-13)
- `book/drafts/16-ch16-what-brain-scans-can-and-can-t-tell-us.md`: 2 edits (EMO-02, NEU-80)
- `book/drafts/17-ch17-famous-effects-that-didn-t-hold-up.md`: 1 edit (HEU-28)

No footnote definitions were added or removed: each edited sentence either kept its citation or reused one already in use.
