# Open Decisions for the Owner

These are judgment calls raised during the full run (2026-11-10/11) that the curation rules don't settle by themselves. Nothing here blocks using the catalog; each one affects a handful of entries. Record decisions in [`curation-plan.md`](curation-plan.md) §8 so later runs apply them consistently.

## Rules and structure

1. **Neuroscience section.** The "any commerce evidence → Commerce & marketing" rule moved most brain-study terms (NEU-02, NEU-03, NEU-04, NEU-06) out of Neuroscience, leaving it with few entries. Option: keep neuroscience terms together regardless of commerce evidence. Each moved record has a `section_note`, so this is easy to reverse. *Suggested: keep them together, as the book will likely want a neuroscience chapter.*
2. **Grade D definition.** D requires a failed large replication or a retraction. NEU-10 (mirror-neuron marketing hype) has neither, because there is no scholarly test of the marketing claim at all. Exclude it, or allow a "myth with no support" category on the watchlist?
3. **HCI conferences as Tier 1.** MobileHCI (ATT-08) and SIGDOC (ATT-09) papers are counted as Tier 1; the plan names only CHI and Persuasive. No grades change either way.
4. **Named terms from practitioner sources.** ATT-09 "Jakob's law" is admitted as "Familiar Design Conventions" on one Tier 1 study, but the *name* comes only from a practitioner article. Keep or exclude?
5. **Market patterns vs psychological effects.** RET-60 "Double Jeopardy" (smaller brands have fewer, less loyal buyers) is an empirical market regularity, not a bias. Does it belong in the book?

## Grades flagged by the independent audit (see [audit-report.md](audit-report.md))

6. **CHO-16 (usage feedback) and CHO-17 (social comparison), both A via Route 2.** Both lean on two papers analysing the same Opower programme, which may not count as independent. The auditor suggests CHO-16 → B, and CHO-17 → B unless an independent large field study is added.
7. **INF-01 Reciprocity, A.** Its Route 2 rests on small, partly null tipping studies. Rebuild the route around stronger field evidence (e.g. survey-incentive RCT meta-analyses) or grade it B.
8. **NEU-03 (price changes experienced pleasantness), B.** The supporting studies share authors, so they aren't independent, and one is co-authored by Ariely. Find an independent replication, or grade it C.
9. **NEU-09 (oxytocin & trust), D.** Rests partly on Declerck et al. (2020), which has no abstract in the databases; needs a full-text read.
10. **SOC-24 (gift-giving), B.** One field experiment, plus two reviews on a different aspect of gift-giving.

## Authors with integrity concerns

11. **Ariely.** Ariely & Wertenbroch (2002) is retracted (2026) and is used only as a myth. Other non-retracted papers he co-authored still support a few entries (e.g. MOT-17 IKEA effect, NEU-03, VAL-60). Policy option: require an independent replication before any Ariely-co-authored paper can be the main support for an entry.
12. **Guéguen.** Much of the "but you are free" (CMP-06) and low-ball (CMP-03) literature comes from his group; a possible retraction notice turned up in searches but wasn't confirmed. Needs a check.
13. **Gino.** Her work is not used as support anywhere. Harvard's 2025 tenure revocation is verified in `data/watchlist.json`, though she denies the findings and is suing.
14. **Wansink.** Not used as support anywhere, even where a paper isn't retracted (e.g. SEN-12). SEN-08 cites one lighting study he co-authored, with an explicit caution.

## Before publication

15. **Fact-check queue.** There are 903 outstanding items ([fact-check-queue.md](catalog/fact-check-queue.md)), mostly full-text reads for papers with no abstract in Crossref or OpenAlex. Publisher sites are blocked from the research environment, so these need a person with library access.
16. **Regulation.** About 10 items in [`data/ethics.json`](../data/ethics.json) couldn't be confirmed from official sources, and some source links are placeholder homepages. Legal review is needed before anything regulatory goes in the book.
