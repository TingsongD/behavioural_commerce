# Fact-check audit report (audit 2026-11)

**Date:** 2026-11-11 · **Auditor:** independent fact-check agent · **Scope:** 60 records (23 deep, 37 grade-only), drawn from `audit-sample.json`

## 1. Method

1. **References (every reference in all 60 records, 364 in total).** Each DOI was run through `python3 scripts/oa.py check`. A script compared the returned metadata with the APA string in the record: first-author surname, print or issued year, the start of the title, the venue, the item type, retraction flags and notices, and whether an abstract exists. Every flag was then reviewed by hand.
2. **Verified claims (deep sample only).** Every claim marked `verified-abstract` (234 claims, including `quotable_numbers`) was printed next to the full abstract of each DOI it cites, and read against that abstract for both meaning and numbers. Wherever an abstract appeared truncated, its full text was read. `validate.py --audit-numbers` was also run on all 23 records, with 0 warnings.
3. **Grades.** Each grade in the deep sample was checked against the §3 rubric using only the evidence the record cites. For the 37 grade-audit records, I read the grade route and the abstracts of the 1–3 references each grade depends on (about 75 abstracts in all). For every A grade I asked: is the route stated, and is it met? For Route 2: are there ≥2 field studies, are they independent and large, are they Tier 1, and do they agree? For D grades I asked whether a failed large preregistered or multi-lab replication, or a retraction, is cited and verified.
4. **Specificity and invention.** In each deep record I checked that the classic study, the key studies and the boundary conditions belong to the term, and looked for any DOI, author or number that doesn't trace back to `check` output.

**Fix policy.** Objective errors were fixed in place, and every edited file still passes `validate.py` with 0 errors. Each fix is either a corrected statement or a downgrade to `unverified-memory`, and each carries a `verification.outstanding` note prefixed `[audit 2026-11]`. Grade changes also get a `grade_history` entry. Judgment calls were not edited; they are listed in §6. Note that `data/catalog.csv` is a build output and still shows the old VAL-05 grade and SOC-07 route. Rebuild it with `scripts/build_catalog.py`.

## 2. Error rates

| Check | Checked | Errors | Rate |
|---|---|---|---|
| References: DOI resolves to the paper described (authors, year, title, venue) | 364 (123 deep + 241 grade) | 0 | 0% |
| References: retracted paper used as support | 364 | 0 (the only retracted paper, Ariely & Wertenbroch 2002 in CHO-14, is correctly marked `role: retracted` and used only as a myth) | 0% |
| `verified-abstract` claims not fully supported by the abstract | 234 (deep) | 10 (4 substantive, 6 small added details) | 4.3% |
| `verified-abstract` numbers missing from the abstract | all numeric claims in deep sample | 0 | 0% |
| Grades that violate the rubric (changed) | 60 | 1 (VAL-05, A to B) | 1.7% |
| Grade route stated wrongly (grade unchanged) | 60 | 1 (SOC-07) | 1.7% |
| Grades referred to the owner as judgment calls | 60 | 9 (see §6) | — |

No invented DOIs, authors or numbers were found. Bibliographic metadata is consistently copied from the tool output. The common error is **provenance inflation**: a `why_it_happens` block, or a procedural detail, is marked `verified-abstract` when part of it comes from background knowledge the abstract does not contain. In two records (HEU-27, HEU-38) the block's own `note` admitted this, yet the block was still labelled `verified-abstract`.

## 3. Records audited

### Deep audit (23)

| Record | Term | Grade | Verdict | Notes |
|---|---|---|---|---|
| ATT-07 | Hick–Hyman law | B | OK | `myths[0].reality` cites Liu et al. but includes the "breadth over depth" point from Landauer & Nachbar (minor). |
| ATT-08 | Fitts's law | B | fixed | `why_it_happens` downgraded (see E5). The MobileHCI tier question was already outstanding. |
| ATT-09 | Web layout conventions ("Jakob's law") | C | needs-human | A SIGDOC proceedings paper is recorded as `tier: 1`, but §1 names only CHI and Persuasive (J3). The grade is unaffected. |
| CHO-05 | Sludge | B | fixed | E1. |
| CHO-08 | Serial position effect | B | fixed | E2 and E3. |
| CHO-11 | Chunking | B | OK | |
| CHO-14 | Commitment devices | B | OK | The retraction (2026 notice) and the failed replication are handled correctly. |
| CMP-05 | Legitimisation of paltry contributions | B | fixed | E4. Minor: `k = 34` is reported as "34 studies"; the abstract gives k (number of effect sizes), not a study count. |
| HEU-18 | Preference fluency | B | OK | Minor mechanism gloss in `why_it_happens`. |
| HEU-20 | Placebic reasons ("because") | C | OK | |
| HEU-23 | Planning fallacy | B | OK | Minor: `key_studies[3]` summarises the Griffin & Buehler reply but carries only the Roy et al. DOI. The reply abstract does support the summary. |
| HEU-27 | Scope insensitivity | C | fixed | E5. |
| HEU-38 | Ben Franklin effect | C | fixed | E5. |
| NEU-03 | Price-tag placebo / experienced pleasantness | B | needs-human | J5: the three supporting studies share authors. |
| RET-04 | Loyalty programme effects | B | fixed | Outstanding note added: the claim that Nunes & Drèze (2006) is a field study is not in its abstract, yet the grade route counts it as one. |
| SEN-08 | Lighting and temperature | C | OK | The Wansink co-authorship caveat is already handled. |
| SOC-02 | Injunctive norms | C | fixed | E6 ("California", and plural "experiments" where there is one). |
| SOC-05 | Conformity | B | fixed | E6 (an added example that is not in the abstract). |
| SOC-11 | In-group favouritism | B | fixed | E6 ("boys", "anonymous"). |
| SOC-21 | Chameleon effect | B | OK | |
| SOC-24 | Gift-giving and obligation | B | needs-human | J6. |
| TRU-08 | Service recovery paradox | C | OK | Minor: Maxham & Netemeyer (2002) has `role: origin`, but the paradox predates it. |
| TRU-09 | Justice in service recovery | B | OK | |

### Grade audit: A grades (31)

| Record | Route | Verdict | Basis |
|---|---|---|---|
| CHO-01 Default effect | 2 | OK | Madrian & Shea, Altmann et al. (REStat) and Steffen et al. are independent, large and consistent. |
| CHO-04 Friction | 2 | OK | Bettinger et al. (FAFSA) and Finkelstein & Notowidigdo (30,000 people). |
| CHO-06 Salience | 2 | OK | Chetty et al., Blake et al. (StubHub) and Finkelstein (tolls). |
| CHO-07 Position effects | 2 | OK | Ursu (Expedia) and Pasek et al. (ballot order). |
| CHO-12 Reminders | 2 | OK (note) | Karlan et al. (3 banks), Domurat et al. (87,000 households) and Milkman et al. (47,306). The Milkman paper carries a correction notice, not a retraction. The commerce null result (Luo 2025) is already a boundary condition. |
| CHO-16 Feedback interventions | 2 | needs-human | J1. |
| CHO-17 Social comparison feedback | 2 | needs-human | J1. |
| HEU-01 Anchoring | 1 | OK | Many Labs (Klein et al. 2014) replicated anchoring; Yoon et al. found anchoring robust and tested for publication bias; Beggs & Graddy supply field data. |
| HEU-22 Overconfidence / optimism | 2 | needs-human (minor) | J7. |
| HEU-24 Projection bias | 2 | OK | Catalogue returns, car purchases and cinema tickets: three independent field datasets. |
| INF-01 Reciprocity | 2 | needs-human | J4. |
| INF-03 Social proof | 2 | OK | Salganik et al. (14,341) and Chevalier & Mayzlin. |
| INF-08 Contrast effect | 2 | needs-human (minor) | J7. |
| PRC-01 Left-digit bias | 2 | OK | Lyft (21M passengers), scanner data from 25 chains, and 22M car sales. |
| PRC-04 Reference price | 2 | OK | Winer (1986) and Briesch et al. (1997), both scanner-panel studies. |
| PRC-06 Mental accounting | 1 | OK | A 21-country replication (Priolo et al. 2026) plus field studies. |
| PRC-15 Shrouded attributes | 2 | OK | Brown et al. (field and natural experiments) and Chetty et al. |
| PRC-23 Flat-rate bias | 2 | OK | The pattern is consistent across studies; the mechanism dispute is disclosed. |
| PRC-27 Pay-what-you-want | 2 | OK | Gneezy et al. 2010 (N = 113,047) is large. Two of the three papers share authors (Gneezy, Nelson), but Kim et al. (2009) is independent. |
| RET-03 Switching costs / inertia | 2 | OK | Handel, Dubé et al. and Ascarza et al. |
| RET-08 Expectancy disconfirmation | 1 | OK | A meta-analysis with a publication-bias test, plus field studies. |
| SOC-01 Descriptive norms | 2 | OK (note) | Ayres et al. (2013) and Allcott & Rogers (2014) are different author teams, but both evaluate the same Opower programme (J1). |
| SOC-06 Herding | 2 | OK | Cai et al., Muchnik et al. and Tucker & Zhang. |
| SOC-07 Online reviews | was 1 | fixed (route) | E7. |
| SOC-09 J-shaped reviews | 2 | OK | Schoenmueller et al. (280M reviews) and Brandes et al. |
| SOC-14 Status signalling | 2 | OK | Bursztyn et al. (bank field experiments) and Charles et al. |
| SOC-16 Referral effects | 2 | OK | Schmitt et al. (~10,000 customers) and Garnefeld et al. (field experiment). |
| TIM-08 Payday effects | 2 | OK | Hastings & Washington, Gelman et al. and Olafsson & Pagel. |
| VAL-02 Reference dependence | 2 | OK | Allen et al. (9.8M marathon times), Genesove & Mayer, Pope & Schweitzer. |
| VAL-05 Status quo bias | was 1 | fixed (A to B) | E8. |
| VAL-14 Disposition effect | 2 | OK | Odean (10,000 accounts) and Grinblatt & Keloharju (Finnish market). |

### Grade audit: D grades (6)

| Record | Verdict | Basis |
|---|---|---|
| HEU-28 Identifiable victim effect | OK | Maier et al. (2024) and Majumder et al. (2024, N = 2,003) are preregistered failures, verified. |
| NEU-09 Oxytocin and trust | needs-human | J8: the D grade rests on a registered replication with no abstract. |
| NEU-10 Mirror neurons (marketing) | needs-human | J2: the record itself says the D criteria are not met. |
| SOC-13 Noun vs verb labelling | OK | Gerber et al. (2016, 2018) large field replications, verified. |
| TIM-04 Construal level theory | OK | The CLIMR multi-lab replication (N = 11,775) found d_temporal = 0.08 against the original 0.92, verified. |
| TIM-09 Choice deferral under conflict | OK | Evangelidis et al. (40 replications, n = 26,703), verified. |

## 4. Errors found and what I did

| # | Record and field | Error | Action |
|---|---|---|---|
| E1 | CHO-05 `key_studies[0].finding` | "Interventions acting on effort were **among the most effective**". The abstract says only that effort interventions beat intrinsic-motivation interventions. | Reworded to match the abstract. |
| E2 | CHO-08 `why_it_happens` | The rehearsal and short-term-memory mechanism, and "the first option sets the standard", appear in neither abstract cited (Murdock 1962; Mantonakis et al. 2009). | Downgraded to `unverified-memory`; outstanding note added. |
| E3 | CHO-08 `classic_study.what_they_did` | "Participants **heard** lists… recalled in any order" is not in the truncated Murdock abstract. | Rewritten to what the title and abstract support (free recall plotted by serial position); outstanding note added. |
| E4 | CMP-05 `stronger_when[0]` | Presents "face-to-face requests" as a moderator. Andrews et al. (2008) only excluded mail and pledge studies to get a homogeneous set (r = .18). | Downgraded to `unverified-memory`; outstanding note added. |
| E5 | ATT-08, HEU-27, HEU-38 `why_it_happens` | Blocks labelled `verified-abstract` contain content from memory: Fitts "farther/smaller targets take longer"; the "oiled bird, panda" examples and the moral-satisfaction account; the dissonance account and the "request signals trust" mechanism. | Downgraded to `unverified-memory`; outstanding notes added. |
| E6 | SOC-02 `myths[1]`, SOC-05 `stronger_when[1]`, SOC-11 `classic_study` | Small details not in the abstracts: "California", plural "field experiments" where one is cited, "near-identical products", "boys", "anonymous". | The details were removed or corrected. The SOC-11 note says to restore them only after a full-text read. |
| E7 | SOC-07 `grade_route` | Claims Route 1 while also stating that the bias-corrected estimates are unconfirmed, so Route 1 is not met. Route 2 is met by Chevalier & Mayzlin (2006) and Anderson & Magruder (2012). | Route text changed to Route 2; grade A unchanged; `grade_history` entry added. |
| E8 | VAL-05 `grade` | **A violates the rubric.** Route 1 is claimed, but the record admits the bias-corrected size is unverified and cites Maier et al. (2022) against it. Route 2 also fails: Madrian & Shea is the only verified large field study, since Hartman et al. (1991) is a survey-based valuation and Johnson et al. (1993) and Samuelson & Zeckhauser (1988) have no abstracts. The record is also inconsistent with CHO-01, which declines Route 1 on the same meta-analysis. | Grade changed A to B; route, reader-facing grade text and `grade_history` ("audit 2026-11") updated; outstanding note explains how to restore A. |

Files edited: ATT-08, CHO-05, CHO-08, CMP-05, HEU-27, HEU-38, RET-04, SOC-02, SOC-05, SOC-07, SOC-11, VAL-05. All 12 pass `validate.py --audit-numbers` with 0 errors and 0 warnings, and the JSON formatting is unchanged (indent 1).

## 5. Patterns worth fixing across the whole catalogue

- **Block-level provenance.** A single `provenance` value covers a multi-sentence `why_it_happens` or `classic_study`. Writers attach `verified-abstract` to the whole block even when only part of it is verified. Consider either per-sentence provenance, or a rule that a mixed block takes the weakest label.
- **Truncated abstracts.** Several OpenAlex abstracts are cut short (Murdock 1962, Hyman 1953, Kalny 2026, Dugstad 2021). Claims written against the missing part cannot be abstract-verified. `oa.py` could flag abstracts that end mid-word.
- **Conference tier.** MobileHCI (ATT-08) and SIGDOC (ATT-09) papers are recorded as `tier: 1`. §1 lists CHI and Persuasive only.

## 6. Judgment calls for the owner

| # | Records | Question | Recommendation |
|---|---|---|---|
| J1 | **CHO-16, CHO-17** (also SOC-01) | Route 2 needs **independent** field studies. CHO-16 and CHO-17 both rest on Allcott & Rogers (2014) and Allcott (2015). These are the same author analysing the same Opower programme, and the 111 RCTs in the 2015 paper include the programme the 2014 paper studies. Allcott (2015) is also cast as a critique: early sites overstate effects. CHO-16 is "feedback interventions" in general, yet its own meta-analyses report that more than ⅓ of feedback interventions *reduce* performance (Kluger & DeNisi) and r ranges from −.08 to .48 (Karlin et al.). That makes "consistent results" doubtful. CHO-17's only non-Opower field study (Schultz et al. 2007) is not large-scale. | Decide whether several evaluations of one programme count as independent. If not, CHO-16 should be **B**. CHO-17 could keep A only by adding an independent large study (Ayres et al. 2013, already in SOC-01, is a different team but the same programme). |
| J2 | **NEU-10** | The D grade is admitted not to meet the D rubric: there is no failed RRR and no retraction. The marketing claim has no Tier 1 test, which is a §2 gate failure, not a D. | Either move the marketing extrapolation to the Excluded log, or regrade the term as "mirror neurons" (C: Tier 1 support exists but the theory is contested). |
| J3 | ATT-08, ATT-09 | Do MobileHCI and SIGDOC proceedings count as Tier 1? | Clarify §1. If the list is exhaustive (CHI and Persuasive only), mark these papers `tier: 3`. Neither grade changes. |
| J4 | **INF-01** | The Route 2 text lists Falk (2007, large) plus two small single-restaurant tipping experiments. In Malcman et al. (2026), the effects on tip percentage are "in some cases… no longer statistically significant", and Gneezy & List (2006) show decay. A is defensible through the mail-survey incentive meta-analyses of RCTs (Edwards et al. 2005: 88 trials, 85,671 people), but the route as written does not show "large-scale". | Rewrite the route around Falk plus the incentive-RCT meta-analyses, or grade B. |
| J5 | NEU-03 | B needs ≥2 *independent* studies. Plassmann 2008, Schmidt 2017 (Plassmann's lab) and Shiv 2005 share authors (Plassmann, Shiv). Shiv et al. also has Ariely as co-author, who has other retracted work. | Look for an independent replication of the price-placebo effect; otherwise consider C. |
| J6 | SOC-24 | B rests on one field experiment (Falk 2007) plus two reviews about giver–recipient mismatch, which is a different facet from "social obligation". Flynn & Adams (2009) has no abstract. | Verify Flynn & Adams, or a second empirical test of gift-induced obligation, before keeping B. |
| J7 | HEU-22, INF-08 | Their field studies are *indirect* tests. Gym contracts and gender-based trading proxies only infer overconfidence; INF-08 tests contrast effects in judgments, not the "premium first" sales tactic. | Acceptable for A on the bias itself. Make sure the book text does not attach the A to the sales-tactic framing. |
| J8 | NEU-09 | The D grade depends on Declerck et al. (2020), a registered replication with no abstract that is "reported to have failed". Nave et al. (2015) is a review, not a replication. | D is very likely right, but read Declerck et al. before publication. |
| J9 | CHO-12 | A commerce field experiment (Luo et al. 2025) finds bare reminders ineffective for abandoned carts, while the other field studies are in finance and health. | A is fine for reminders in general. Keep the commerce caveat visible wherever the book discusses retail use. |
