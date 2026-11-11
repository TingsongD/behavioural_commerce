# Behavioural Commerce Principles Catalog

A consolidated, de-duplicated catalog of the behavioural principles, biases, heuristics and effects that apply to commerce: pricing, merchandising, UX and checkout, marketing, loyalty and retention. Sources include Cialdini, Kahneman and Tversky, Thaler and Sunstein, behavioural economics, social psychology, consumer research, HCI and neuroeconomics.

> **Status:** v0.1 draft, compiled from established literature from memory. Citations are given as *Author (Year)* so they can be traced, but each one should be spot-checked before it is used in client-facing material. See [Verification backlog](#verification-backlog).

---

## 0. Feasibility: can we list *every* principle?

**Short answer: we can build a comprehensive, defensible catalog, but no finite, authoritative "complete" list exists.** The reasons:

1. **There is no closed set.** Wikipedia's *List of cognitive biases* has 200+ entries and Buster Benson's *Cognitive Bias Codex* has 188. New effects are published every year, and many are renamed versions of older ones (e.g. *bandwagon effect*, *herd behaviour*, *social proof* and *conformity* overlap heavily).
2. **Different disciplines carve the same thing up differently.** Psychology calls it *social proof*, economics calls it *information cascades*, neuroscience studies *social reward prediction errors*, and UX people call it *"X people are viewing this"*. A useful catalog has to merge these into one entry with aliases.
3. **The evidence varies enormously.** Since the replication crisis (≈2011 onward), several famous effects have failed large replications (ego depletion, money priming, power posing) or been retracted (the *sign-at-the-top* honesty study, many of Wansink's food studies). A list without evidence grades would mislead people.
4. **Effects in the lab ≠ effects in the shop.** A meta-analysis of 126 RCTs run by nudge units found an average effect of **1.4 percentage points**, compared with **8.7 pp** in academic journals (DellaVigna & Linos, 2022). Context, audience and execution dominate.

**What we *can* do, and this document starts on it:**

| Layer | What | Status |
|---|---|---|
| 1. Canonical frameworks | The well-known "lists" the field already uses (Cialdini, MINDSPACE, EAST, Michie's BCT taxonomy…) | §1 |
| 2. Master catalog | ~290 de-duplicated principles in 16 families, each with mechanism, key source, commerce application and an **evidence grade** | §2–§17 |
| 3. Replication watchlist | Famous effects that are weak, contested or retracted | §18 |
| 4. Ethics and regulation | Where persuasion becomes a dark pattern, and the laws that apply | §19 |
| 5. Machine-readable dataset | JSON/CSV version with IDs, aliases, tags and sources | Proposed next step |

### Evidence grades used throughout

| Grade | Meaning |
|---|---|
| **A** | Robust: replicated many times, meta-analytic support and/or large field experiments |
| **B** | Solid but context-dependent: replicated, with known moderators or smaller effects in the field |
| **C** | Mixed or contested: inconsistent replications, small or uncertain effects, or mostly practitioner evidence |
| **D** | Failed large replications, or retracted. Do not rely on it |
| **P** | Practitioner framework or design heuristic, not a single testable effect |

---

## 1. Existing frameworks (the "lists" already out there)

| Framework | Source | Items | Notes |
|---|---|---|---|
| **Principles of Influence** | Cialdini, *Influence* (1984; new & expanded ed. 2021) | 7: Reciprocity, Commitment/Consistency, Social Proof, Authority, Liking, Scarcity, **Unity** (added in *Pre-Suasion*, 2016) | The most-cited commercial persuasion list |
| **Prospect Theory / Heuristics & Biases** | Kahneman & Tversky (1974, 1979); Kahneman, *Thinking, Fast and Slow* (2011) | Anchoring, availability, representativeness, framing, loss aversion… | Academic foundation of behavioural economics |
| **Nudge / choice architecture** | Thaler & Sunstein, *Nudge* (2008; final ed. 2021) | "NUDGES": iNcentives, Understand mappings, Defaults, Give feedback, Expect error, Structure complex choices | |
| **MINDSPACE** | Dolan et al., UK Cabinet Office / Institute for Government (2010) | Messenger, Incentives, Norms, Defaults, Salience, Priming, Affect, Commitments, Ego | Policy checklist |
| **EAST** | Behavioural Insights Team (2014) | Easy, Attractive, Social, Timely | Simplest operational checklist |
| **Choice architecture taxonomy** | Münscher, Vetter & Scheuerle (2016); Johnson et al. (2012) | 9 techniques in 3 categories (decision information, decision structure, decision assistance) | Good academic taxonomy for interventions |
| **TIPPME** | Hollands et al. (2017) | Typology of physical micro-environment interventions (product, placement, size, availability…) | Retail and food environments |
| **Behaviour Change Technique Taxonomy v1** | Michie et al. (2013) | **93 techniques in 16 groups** | The most rigorous exhaustive taxonomy, built for health. Useful as a completeness check |
| **COM-B / Behaviour Change Wheel** | Michie, van Stralen & West (2011) | Capability, Opportunity, Motivation → Behaviour | Diagnostic model |
| **Fogg Behavior Model** | Fogg (2009); *Tiny Habits* (2019) | B = Motivation × Ability × Prompt | Product and UX design |
| **Hook Model** | Eyal, *Hooked* (2014) | Trigger → Action → Variable reward → Investment | Engagement design (practitioner) |
| **Cognitive Bias Codex** | Benson & Manoogian (2016) | 188 biases in 4 problem groups | Broad, but not commerce-specific and not evidence-graded |
| **Laws of UX** | Yablonski (2020) | ~30 (Hick, Fitts, Jakob, Miller, Peak-End, Doherty…) | Interface heuristics |
| **Dark pattern taxonomies** | Brignull (2010, deceptive.design); Gray et al. (2018); Mathur et al. (2019); OECD (2022) | 12–15 types | The ethical boundary (§19) |
| **Persuasive Systems Design** | Oinas-Kukkonen & Harjumaa (2009) | 28 principles in 4 groups | Persuasive technology |
| **Persuasive technology / captology** | Fogg, *Persuasive Technology* (2003) | 7 persuasive tools (reduction, tunnelling, tailoring…) | |

---

## 2. Cialdini's principles of influence

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| INF-01 | **Reciprocity** | People feel obliged to repay what they receive | Regan (1971) unsolicited Coke; Strohmetz et al. (2002) mints raise tips; Cialdini (1984) | Free samples, free gift with purchase, free tools or content, unexpected extras in the box | A |
| INF-02 | **Commitment & Consistency** | People act to stay consistent with prior public or active commitments | Freedman & Fraser (1966); Burger (1999) meta (small effect) | Micro-commitments (quiz → recommendation → cart), wishlists, "save your size", public pledges | B |
| INF-03 | **Social Proof** | Under uncertainty we copy what similar others do | Asch (1951); Cialdini, Reno & Kallgren (1990); Goldstein, Cialdini & Griskevicius (2008) hotel towels (later replications mixed) | Reviews, ratings, "1,200 bought this week", bestseller badges, UGC | A (general) / B (specific scripts) |
| INF-04 | **Authority** | We defer to credible experts and authority symbols | Milgram (1963); Bickman (1974) uniforms; Hovland & Weiss (1951) source credibility | Expert endorsements, certifications, "dermatologist-tested", press logos | B |
| INF-05 | **Liking** | We say yes to people we like: similarity, compliments, attractiveness, cooperation | Byrne (1971); Burger et al. (2004) incidental similarity; Dion, Berscheid & Walster (1972) | Brand personality, relatable founders and creators, personalisation | B |
| INF-06 | **Scarcity** | Things seem more valuable when they are rare or getting rarer | Worchel, Lee & Adewole (1975) cookie jars; Brehm (1966) reactance; Lynn (1991) meta | Limited editions, low-stock indicators, drops, member-only access | B (real scarcity) / unlawful if fake |
| INF-07 | **Unity** | Shared identity ("one of us") | Cialdini, *Pre-Suasion* (2016) | Community, co-creation, "made by runners for runners", tribe language | C |
| INF-08 | **Contrast principle** | Judgments depend on what was seen just before | Cialdini (1984); Sherif & Hovland (1961) | Show premium first, then mid-tier; upsell accessories after the big purchase | B |
| INF-09 | **Pre-suasion / attentional priming** | What is made salient just before a message shapes the response | Cialdini (2016); Mandel & Johnson (2002) website backgrounds (clouds → comfort, coins → price) | Landing-page context, hero imagery, question framing before the offer | C |

---

## 3. Prospect theory, value and reference dependence

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| VAL-01 | **Loss aversion** | Losses loom larger than equivalent gains (λ ≈ 2) | Kahneman & Tversky (1979); Brown et al. (2024) meta λ ≈ 1.96; debated by Gal & Rucker (2018) | "Don't lose your points", "you'll miss out on…", loss framing for retention | B |
| VAL-02 | **Reference dependence** | Outcomes are judged relative to a reference point, not in absolute terms | Kahneman & Tversky (1979); Kőszegi & Rabin (2006) | Was/now prices, MSRP, "compared with" | A |
| VAL-03 | **Endowment effect** | We value things more once we own them (or feel we do) | Kahneman, Knetsch & Thaler (1990) mugs; Plott & Zeiler (2005) critique | Free trials, "your cart", customisers, try-before-you-buy | B |
| VAL-04 | **Psychological ownership** | Touch, control and investment create a feeling of "mine" | Peck & Shu (2009); Brasel & Gips (2014) touchscreens; Pierce et al. (2001) | Product configurators, AR try-on, naming your plan | B |
| VAL-05 | **Status quo bias** | Preference for the current state of affairs | Samuelson & Zeckhauser (1988) | Auto-renewal, keeping current plan as default on upgrade screens | A |
| VAL-06 | **Certainty effect** | Overweighting of outcomes that are certain over merely probable ones | Kahneman & Tversky (1979) | "Guaranteed" delivery dates, sure discounts vs. sweepstakes | A |
| VAL-07 | **Probability weighting** | Small probabilities are overweighted and large ones underweighted | Tversky & Kahneman (1992) | Lotteries, "1 in 10 orders free", insurance and extended warranties | A |
| VAL-08 | **Framing effect** | Logically equivalent descriptions lead to different choices | Tversky & Kahneman (1981); Levin, Schneider & Gaeth (1998) "75% lean" vs "25% fat" | "Save $20" vs "avoid $20 fee"; "95% fat-free" | A |
| VAL-09 | **Gain/loss framing of messages** | Prevention behaviours respond more to loss frames, promotion behaviours to gain frames (moderated) | Rothman & Salovey (1997); O'Keefe & Jensen meta-analyses (small effects) | Retention vs acquisition copy | C |
| VAL-10 | **Zero-risk bias** | Preference for eliminating a small risk completely over reducing a large one | Baron, Gowda & Kunreuther (1993) | "100% money-back", "zero fraud liability" | B |
| VAL-11 | **Ambiguity aversion** | Preference for known over unknown probabilities | Ellsberg (1961) | Transparent delivery estimates, clear return terms, fixed prices over "from" prices | A |
| VAL-12 | **Regret aversion / anticipated regret** | Choices made to avoid future regret | Loomes & Sugden (1982); Zeelenberg (1999) | Price-match guarantees, "lowest price" promises, easy exchanges | B |
| VAL-13 | **Omission bias** | Harm caused by acting is judged worse than harm caused by not acting | Ritov & Baron (1990) | Explains inertia and why opt-out defaults stick | B |
| VAL-14 | **Disposition effect** | Selling winners too early and holding losers too long | Shefrin & Statman (1985); Odean (1998) | Fintech and investing apps; resale marketplaces | A |
| VAL-15 | **House-money effect** | Willingness to take risks after gains, or to spend "found" money | Thaler & Johnson (1990) | Store credit, gift cards, cashback wallets spend more freely | B |

---

## 4. Heuristics, judgment and perception of options

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| HEU-01 | **Anchoring** | An initial number biases later estimates | Tversky & Kahneman (1974); Ariely, Loewenstein & Prelec (2003); Many Labs (2014) replicated | Show high price first, MSRP, "most customers spend $X", suggested donation amounts | A (anchoring in general) / C (arbitrary anchors such as SSNs, Maniadis et al. 2014) |
| HEU-02 | **Availability heuristic** | Things that come to mind easily are judged more likely or common | Tversky & Kahneman (1973) | Vivid testimonials, recency of reviews, "just sold" feeds | A |
| HEU-03 | **Representativeness** | Judging by resemblance to a prototype | Kahneman & Tversky (1972) | Packaging that looks "premium" or "natural"; category cues | A |
| HEU-04 | **Affect heuristic** | Feelings stand in for risk/benefit analysis | Finucane et al. (2000); Slovic et al. (2002) | Emotional brand imagery reduces perceived risk | B |
| HEU-05 | **Halo effect** | One positive trait spreads to judgments of other traits | Thorndike (1920); Nisbett & Wilson (1977) | Beautiful design → perceived quality; star product lifts the brand | A |
| HEU-06 | **Horn effect** | The negative counterpart of the halo effect | Thorndike (1920) | One bad review or bug damages perception of the whole store | B |
| HEU-07 | **Decoy / asymmetric dominance effect** | An inferior third option makes its target look better | Huber, Payne & Puto (1982); Ariely (2008) *Economist* subscription; Frederick, Lee & Baskin (2014) weak with real stimuli | Three-tier pricing with a deliberately dominated tier | C (field) / B (lab) |
| HEU-08 | **Compromise effect** | Middle options gain share when they are positioned as middle | Simonson (1989) | Good/Better/Best; "most popular" middle plan | B |
| HEU-09 | **Choice overload** | Too many options can reduce choosing and satisfaction | Iyengar & Lepper (2000) jam study; Scheibehenne et al. (2010) meta ≈ 0; Chernev et al. (2015) finds moderators | Curated collections, filters, "our pick" | C (depends on choice complexity, preference uncertainty and time pressure) |
| HEU-10 | **Attraction to extremes / extremeness aversion** | Avoiding extreme options in a set | Simonson & Tversky (1992) | Same as the compromise effect; size and pack ranges | B |
| HEU-11 | **Less-is-better effect** | In separate evaluation, a smaller but "full" option beats a larger but "partial" one | Hsee (1998) overfilled ice cream cup | Gift sets, full small packaging, "complete kit" | B |
| HEU-12 | **Evaluability / joint vs separate evaluation** | Attributes that are hard to evaluate on their own matter more in side-by-side comparison | Hsee (1996); Hsee & Zhang (2004) distinction bias | Comparison tables surface specs; single-product pages lean on emotion | B |
| HEU-13 | **Distinction bias** | Overweighting small differences when comparing options side by side | Hsee & Zhang (2004) | Customers over-pay for small spec differences in comparison tables | B |
| HEU-14 | **Diversification bias** | Choosing more variety when choosing for the future than when choosing in the moment | Simonson (1990); Read & Loewenstein (1995) | Variety packs, sample boxes, subscription "build your box" | B |
| HEU-15 | **Mere exposure effect** | Repeated exposure increases liking | Zajonc (1968); Bornstein (1989) meta | Retargeting, repeated brand cues (with wear-out) | A |
| HEU-16 | **Illusory truth effect** | Repeated claims are judged more true | Hasher, Goldstein & Toppino (1977); Dechêne et al. (2010) meta | Repeated claims in ads; also a misinformation risk | A |
| HEU-17 | **Processing fluency** | Things that are easy to process feel truer, more likeable and more familiar | Reber, Schwarz & Winkielman (2004); Alter & Oppenheimer (2006, 2009) | Readable fonts, simple names, clean layout | B |
| HEU-18 | **Preference fluency** | Difficulty in forming a preference increases deferral | Novemsky et al. (2007) | Reduce choice friction; recommendation engines | B |
| HEU-19 | **Rhyme-as-reason effect** | Rhyming statements seem more accurate | McGlone & Tofighbakhsh (2000) | Slogans and taglines | C |
| HEU-20 | **Reason-giving ("because")** | A request with a reason, even a weak one, increases compliance | Langer, Blank & Chanowitz (1978) copier study | "Order now because stock ships Monday" | C |
| HEU-21 | **Confirmation bias** | Seeking out information that confirms existing beliefs | Wason (1960); Nickerson (1998) | Shoppers read reviews that confirm their first choice; personalised messaging | A |
| HEU-22 | **Overconfidence / optimism bias** | Overestimating one's own future behaviour and outcomes | Weinstein (1980); Sharot (2011) | Subscription and gym-membership over-purchase; breakage on gift cards | A |
| HEU-23 | **Planning fallacy** | Underestimating time and cost | Buehler, Griffin & Ross (1994) | "I'll use this subscription"; delivery-time expectations | A |
| HEU-24 | **Projection bias** | Assuming future preferences will match current ones | Loewenstein, O'Donoghue & Rabin (2003); Conlin, O'Donoghue & Vogelsang (2007) cold-weather catalogue returns; Busse et al. (2015) convertibles on sunny days | Weather- and moment-triggered marketing; higher return rates | A/B |
| HEU-25 | **Hot–cold empathy gap** | Underestimating the influence of future visceral states | Loewenstein (2005); Read & van Leeuwen (1998) snack choices | Hungry shoppers, late-night ordering, impulse purchases | B |
| HEU-26 | **Focusing illusion** | Overweighting the attribute currently in focus | Schkade & Kahneman (1998) | Feature-led ads ("the camera!") | B |
| HEU-27 | **Scope insensitivity** | Willingness to pay doesn't scale with quantity | Desvousges et al. (1993); Kahneman & Knetsch (1992) | Bulk deals perceived as less exciting than they are; cause-marketing framing | B |
| HEU-28 | **Identifiable victim effect** | A specific individual moves people more than statistics do | Small, Loewenstein & Slovic (2007) | Cause marketing, single customer stories | B |
| HEU-29 | **Curse of knowledge** | Experts can't imagine not knowing | Camerer, Loewenstein & Weber (1989) | Jargon in product copy; onboarding gaps | B |
| HEU-30 | **Choice blindness** | People defend choices they never made | Johansson et al. (2005); Hall et al. (2010) jam and tea | Preferences are malleable; post-choice justification | B |
| HEU-31 | **Bandwagon effect** | Adopting something because many others do | Leibenstein (1950) | Trending, "most popular", waitlist counts | B |
| HEU-32 | **Snob effect** | Demand *falls* as popularity rises, for status goods | Leibenstein (1950) | Luxury: exclusivity over popularity | B |
| HEU-33 | **Veblen effect** | Demand rises with price for status goods | Veblen (1899); Leibenstein (1950) | Luxury pricing, visible price signalling | B |
| HEU-35 | **Ostrich effect** | Avoiding information that might be unpleasant | Karlsson, Loewenstein & Seppi (2009) | Users don't check bills or portfolios, so subscriptions persist | B |
| HEU-36 | **Negativity bias** | Negative information is weighted more than positive | Baumeister et al. (2001); Rozin & Royzman (2001) | One-star reviews hurt more than five-star reviews help | A |
| HEU-37 | **Hindsight bias / choice-supportive bias** | Remembering one's choices as better than they were | Fischhoff (1975); Mather & Johnson (2000) | Post-purchase reassurance emails reinforce satisfaction | A |
| HEU-38 | **Ben Franklin effect** | Doing someone a favour increases liking for them | Jecker & Landy (1969) | Ask customers for feedback or help ("help us name it") | C |
| HEU-39 | **Pratfall effect** | A small flaw makes a competent party more likeable | Aronson, Willerman & Floyd (1966) | Honest "what it's not great at" copy; mixed reviews increase trust | C |
| HEU-40 | **Blemishing effect** | A small dose of negative information increases persuasion when processing is low | Ein-Gar, Shiv & Tormala (2012) | Showing a minor drawback alongside strong positives | B/C |
| HEU-41 | **Uniqueness / need for uniqueness** | Desire for differentiation | Snyder & Fromkin (1977); Tian, Bearden & Hunter (2001) | Personalisation, limited runs, monograms | B |
| HEU-42 | **Default to familiar / familiarity bias** | Preference for the known | Huberman (2001) | Known brands, Jakob's law in UX | B |
| HEU-43 | **Country-of-origin effect** | Origin cues influence quality perceptions | Verlegh & Steenkamp (1999) meta | "Swiss made", "Italian leather" | A |
| HEU-44 | **Brand as heuristic / brand equity** | Brands act as quality shortcuts | Keller (1993); Erdem & Swait (1998) brand signalling | Brand building, consistency | A |

---

## 5. Pricing psychology

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| PRC-01 | **Charm pricing / left-digit bias** | $X.99 is encoded by its left digit | Thomas & Morwitz (2005); Anderson & Simester (2003) field experiment; Lacetera, Pope & Sydnor (2012) used-car odometers | $19.99 vs $20; value positioning | A |
| PRC-02 | **Round vs. precise prices** | Round prices feel right for emotional purchases and are processed fluently; precise prices seem considered and anchor negotiations | Wadhwa & Zhang (2015); Thomas, Simon & Kadiyali (2010); Janiszewski & Uy (2008) | $200 for a luxury gift; $1,987 for B2B quotes | B |
| PRC-03 | **Price–quality inference** | Higher price → higher expected quality | Rao & Monroe (1989) meta; Plassmann et al. (2008) wine fMRI; Shiv, Carmon & Ariely (2005) placebo effects of price | Don't under-price premium products; discounts can reduce efficacy perception | B |
| PRC-04 | **Reference price** | Internal or external benchmark prices drive perceived deals | Winer (1986); Mazumdar, Raj & Sinha (2005) review | Was/now, compare-at prices (must be genuine) | A |
| PRC-05 | **Transaction utility** | Pleasure from "the deal itself", not the product | Thaler (1985) beer on the beach | Sale events, "you saved $X" in the cart and on receipts | A |
| PRC-06 | **Mental accounting** | Money is treated differently depending on its source and its budget category | Thaler (1985, 1999); Heath & Soll (1996) | Gift cards, "fun money" positioning, holiday budgets | A |
| PRC-07 | **Pain of paying** | Paying hurts; the hurt is reduced by decoupling payment from consumption | Prelec & Loewenstein (1998); Knutson et al. (2007) insula; Zellermayer (1996) | One-click checkout, stored cards, subscriptions, credits/tokens | B |
| PRC-08 | **Payment-method effects (credit card premium)** | Cards and digital payment raise willingness to pay compared with cash | Prelec & Simester (2001) up to ~2× WTP (later replications show smaller effects); Feinberg (1986) | Card, wallet and BNPL options at checkout | B/C |
| PRC-09 | **Payment depreciation / coupling** | Sunk prepayment feels "used up" over time; tight coupling raises usage | Gourville & Soman (1998); Soman & Gourville (2001) | Annual vs monthly billing; usage reminders | B |
| PRC-10 | **Denomination effect** | Large bills are spent less readily than the same amount in small change | Raghubir & Srivastava (2009) | Points and credits in small units; top-up amounts | B |
| PRC-11 | **Medium maximization** | People maximise an intermediate currency (points, miles) | Hsee et al. (2003) | Loyalty points, in-app currencies | B |
| PRC-12 | **Pennies-a-day / temporal reframing** | Expressing a price per small time unit makes it feel smaller | Gourville (1998) | "Just $1/day", per-month prices for annual plans | B |
| PRC-13 | **Price partitioning** | Splitting the price into base + surcharges lowers perceived total | Morwitz, Greenleaf & Johnson (1998) | Shipping shown separately (regulated; see drip pricing) | B |
| PRC-14 | **Drip pricing** | Fees revealed late in the funnel; people are anchored and the sunk effort keeps them buying | Blake et al. (2021) StubHub field experiment (≈21% more spend, fewer comparisons) | Now restricted in the EU, UK and US. Show all-in prices | A (effect) / legal risk |
| PRC-15 | **Shrouded attributes** | Add-on prices are hidden from myopic consumers | Gabaix & Laibson (2006) | Printer ink, hotel resort fees (regulatory risk) | A (theory) / B |
| PRC-16 | **Zero-price effect** | "Free" is valued disproportionately, beyond the actual price drop | Shampanier, Mazar & Ariely (2007) | Free shipping, free tier, free gift thresholds | B |
| PRC-17 | **Free-shipping threshold** | A goal plus the zero-price effect drives basket building | Lewis, Singh & Fay (2006); industry data | "Spend $15 more for free shipping" | B |
| PRC-18 | **Bundling** | Bundles obscure component prices and lower the pain of paying | Stremersch & Tellis (2002); Soman & Gourville (2001) | Kits, mixed bundling, "complete the look" | B |
| PRC-19 | **Relative vs absolute savings (Weber–Fechner)** | A discount is judged relative to the price, not as an absolute amount | Tversky & Kahneman (1981) jacket/calculator; Azar (2007) | "Rule of 100": % off under $100, $ off over $100 (Berger, *Contagious*, 2013) | B |
| PRC-20 | **Bonus packs vs. price discounts** | "More for the same" can beat "same for less" | Chen, Monroe & Lou (1998); Mishra & Mishra (2011) virtue vs vice | 50% more free vs 33% off | B |
| PRC-21 | **Tensile price claims** | "Up to 70% off" vs "40% off everything" | Biswas & Burton (1993) | Sale banners (accuracy rules apply) | C |
| PRC-22 | **Price presentation cues** | Removing commas or currency symbols, smaller font, etc. lower perceived magnitude | Coulter, Choi & Monroe (2012); Coulter & Coulter (2005); Yang, Kimes & Sessarego (2009) menu "$" | Menu and price-tag design | C |
| PRC-23 | **Flat-rate bias** | Preference for flat fees even when pay-per-use is cheaper | Lambrecht & Skiera (2006); Train et al. (1987) | Unlimited plans, subscription boxes | A |
| PRC-24 | **Paying not to go to the gym** | Over-estimating future usage when choosing contracts | DellaVigna & Malmendier (2006) | Annual memberships, breakage in subscription revenue | A |
| PRC-25 | **Coupon / promo-code effects** | Codes create effort justification and smart-shopper feelings, but code boxes cause leakage | Schindler (1998) smart-shopper feelings; Inman & McAlister (1994) coupon expiry | Auto-applied promos vs. code fields | B |
| PRC-26 | **Price anchoring through tiers** | A premium tier anchors and makes the middle tier look reasonable | Combines HEU-01 and HEU-08 | Enterprise tier at the top of SaaS pricing pages | B |
| PRC-27 | **Pay-what-you-want / reciprocity pricing** | Fairness and image concerns produce non-zero payments | Kim, Natter & Spann (2009); Gneezy et al. (2010) | Name-your-price, "pay it forward" | B |
| PRC-28 | **Price fairness** | Perceived fairness drives acceptance more than the level of the price | Kahneman, Knetsch & Thaler (1986); Xia, Monroe & Cox (2004) | Explain price increases; avoid "surge" optics | A |
| PRC-29 | **Dynamic/surge pricing aversion** | People dislike being charged differently for the same product | Haws & Bearden (2006); Kahneman, Knetsch & Thaler (1986) | Personalised pricing backlash risk | B |
| PRC-30 | **Buy now, pay later (BNPL) liquidity effect** | Instalments raise spending and conversion | Di Maggio, Katz & Williams (2022) | Instalment messaging on product pages | B |
| PRC-31 | **Discount depth vs. frequency (reference-price erosion)** | Frequent promotions lower reference prices and train customers to wait | Kalwani & Yim (1992); Mela, Gupta & Lehmann (1997) | Promotion calendar strategy | A |
| PRC-32 | **Price ending signals** | .99 signals "a discount"; .00 signals quality | Schindler & Kibarian (1996); Stiving (2000) | Luxury vs value positioning | B |

---

## 6. Choice architecture and nudging

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| CHO-01 | **Default effect** | People stick with pre-selected options | Johnson & Goldstein (2003) organ donation; Madrian & Shea (2001) 401(k); Jachimowicz et al. (2019) meta d ≈ 0.68 | Pre-selected shipping speed, recommended plan, eco-options (pre-ticked *paid* add-ons are unlawful in the EU) | A |
| CHO-02 | **Smart / personalised defaults** | Defaults tailored to the user | Smith, Goldstein & Johnson (2013) | Size memory, reorder defaults | B |
| CHO-03 | **Active / mandated choice** | Forcing an explicit choice instead of a default | Carroll et al. (2009) | Plan selection, consent | B |
| CHO-04 | **Friction (adding/removing)** | Small effort costs have large effects | Thaler & Sunstein (2008); Bettinger et al. (2012) FAFSA | One-click reorder (remove friction); add friction to cancellations? → dark pattern (§19) | A |
| CHO-05 | **Sludge** | Excessive friction that works against the user's interests | Sunstein (2019, 2020); Thaler (2018) | Audit your checkout and cancellation flows | P |
| CHO-06 | **Salience** | Visible attributes get attention and weight | Chetty, Looney & Kroft (2009) tax-inclusive price tags cut demand ~8%; Bordalo, Gennaioli & Shleifer (2013) | Highlight the attribute you win on | A |
| CHO-07 | **Ordering / position effects** | First and last positions get chosen more | Dayan & Bar-Hillel (2011) menus; Miller & Krosnick (1998) ballots; Ursu (2018) Expedia rankings | Search ranking, category ordering, menu engineering | A |
| CHO-08 | **Serial position (primacy/recency)** | Recall is best for the first and last items | Ebbinghaus (1885); Murdock (1962) | Key benefits at the start and end of copy and of carousels | A |
| CHO-09 | **Partitioning / categorisation** | How options are grouped changes the allocation | Fox, Ratner & Lieb (2005) | Category structure, navigation, "1/n" allocation in builder tools | B |
| CHO-10 | **Simplification** | Reducing complexity increases take-up | Bhargava & Manoli (2015) IRS EITC | Shorter forms, plain-language terms | A |
| CHO-11 | **Chunking / progressive disclosure** | Breaking tasks into steps reduces perceived load | Miller (1956); Cowan (2001) 4±1; NN/g | Multi-step checkout with a progress bar | B |
| CHO-12 | **Reminders / prompts** | Timely cues overcome inattention | Karlan et al. (2016); Altmann & Traxler (2014) | Cart abandonment emails, replenishment reminders, back-in-stock alerts | A |
| CHO-13 | **Implementation intentions** | "When/where/how" plans increase follow-through | Gollwitzer (1999); Gollwitzer & Sheeran (2006) meta; Milkman et al. (2011) flu shots | "Pick your delivery day", "schedule your first session" | A |
| CHO-14 | **Commitment devices** | Voluntary self-binding | Ariely & Wertenbroch (2002); Ashraf, Karlan & Yin (2006) SEED savings | Prepaid plans, savings goals, lock-in pricing | A |
| CHO-15 | **Temptation bundling** | Pairing a "want" with a "should" | Milkman, Minson & Volpp (2014); Kirgios et al. (2020) | Bundle a virtue product with an indulgence | B |
| CHO-16 | **Feedback** | Information about one's own behaviour changes it | Allcott (2011) Opower ≈ 2% energy reduction | Usage dashboards, "you've saved $X this year" | A |
| CHO-17 | **Social comparison feedback** | Comparing with peers changes behaviour | Allcott (2011); Schultz et al. (2007) | "Top 10% of runners", leaderboards | A |
| CHO-18 | **Availability / proximity** | Making options more available and nearer increases selection | Hollands et al. (2019) Cochrane review; Bucher et al. (2016) meta | Checkout-lane placement, cross-sells near the CTA | B |
| CHO-19 | **Expect error / forgiving design** | Designing for mistakes | Thaler & Sunstein (2008); Norman (1988) | Undo, edit order, easy returns | P |
| CHO-20 | **Nudge average effect size** | Real-world nudges work, but less than papers suggest | DellaVigna & Linos (2022) 1.4 pp vs 8.7 pp; Mertens et al. (2022) d = 0.43 but Maier et al. (2022) find no evidence after correcting for publication bias | Always A/B test; treat published effect sizes as upper bounds | — |

---

## 7. Social influence and identity

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| SOC-01 | **Descriptive norms** | "What most people do" | Cialdini, Reno & Kallgren (1990) | "Most customers choose…" | A |
| SOC-02 | **Injunctive norms** | "What people approve of" | Cialdini, Reno & Kallgren (1990); Schultz et al. (2007) | "Recommended by", approval signals | B |
| SOC-03 | **Boomerang effect** | Norm messages pull above-average performers *down* toward the average | Schultz et al. (2007) | Pair descriptive norms with approval ☺ | B |
| SOC-04 | **Dynamic norms** | "More and more people are doing X" works even when X is a minority behaviour | Sparkman & Walton (2017) | "Growing fast: 3× more people switched this year" | B |
| SOC-05 | **Conformity** | Yielding to group pressure | Asch (1951); Bond & Smith (1996) meta | Group buying, live shopping chats | A |
| SOC-06 | **Herding / information cascades** | Following others' choices, rationally or not | Banerjee (1992); Bikhchandani, Hirshleifer & Welch (1992); Salganik, Dodds & Watts (2006) MusicLab | Bestseller ranks are self-reinforcing; seed early reviews | A |
| SOC-07 | **Reviews and ratings effects** | Ratings causally drive sales | Chevalier & Mayzlin (2006); Luca (2016) Yelp, 1 star ≈ 5–9% revenue | Review collection, display, response | A |
| SOC-08 | **Review volume vs valence** | Volume signals popularity; near-perfect scores seem fake | Maslowska, Malthouse & Viswanathan (2017); Spiegel Research Center (2017) 4.2–4.5 stars as the sweet spot | Don't hide negatives; show the distribution | B |
| SOC-09 | **J-shaped review distributions / self-selection** | Extreme experiences are over-represented in reviews | Hu, Pavlou & Zhang (2009) | Prompt all buyers to review (and never incentivise only positive ones) | A |
| SOC-10 | **Wisdom of crowds** | Aggregated judgments are accurate under independence | Galton (1907); Surowiecki (2004); Lorenz et al. (2011) social influence undermines it | Q&A, aggregated sizing feedback ("runs small") | B |
| SOC-11 | **Social identity / in-group favouritism** | Preference for one's own group | Tajfel & Turner (1979) | Community brands, identity marketing | A |
| SOC-12 | **Identity-based motivation / self-congruity** | People buy what fits their self-concept | Sirgy (1982); Oyserman (2009); Reed et al. (2012) | "For people who…", identity segmentation | B |
| SOC-13 | **Noun vs. verb labelling ("be a voter")** | Identity labels increase behaviour | Bryan et al. (2011); Gerber et al. (2016) failed to replicate | "Be a member" vs "join" | C/D |
| SOC-14 | **Signalling / conspicuous consumption** | Purchases communicate status and identity | Veblen (1899); Berger & Ward (2010) subtle signals; Han, Nunes & Drèze (2010) brand prominence | Logo size strategy; shareable purchases | A |
| SOC-15 | **Social currency / word of mouth** | People share what makes them look good | Berger (2013) STEPPS; Berger & Milkman (2012) high-arousal content goes viral | Referral programmes, shareable moments | B |
| SOC-16 | **Referral effects** | Referred customers are more valuable and loyal | Schmitt, Skiera & Van den Bulte (2011) | Two-sided referral rewards | A |
| SOC-17 | **Parasocial relationships** | One-sided intimacy with media figures | Horton & Wohl (1956) | Influencer and creator commerce, live shopping | B |
| SOC-18 | **Source credibility (expertise + trustworthiness)** | Credible sources persuade more | Hovland & Weiss (1951); Pornpitakpan (2004) review | Expert reviews, verified badges | A |
| SOC-19 | **Celebrity endorsement & match-up** | Endorser–product fit drives effectiveness | Kamins (1990); Knoll & Matthes (2017) meta | Choose endorsers by fit, not fame | B |
| SOC-20 | **Sleeper effect** | A discounted message becomes more persuasive over time as its source is forgotten | Hovland & Weiss (1951); Kumkale & Albarracín (2004) meta | Long-term ad effects | B |
| SOC-21 | **Similarity & mimicry (chameleon effect)** | Mimicry increases liking and generosity | Chartrand & Bargh (1999); van Baaren et al. (2003) tips | Mirroring customer language in support and sales | B |
| SOC-22 | **Physical attractiveness halo** | Attractive people are rated as having other good qualities | Dion, Berscheid & Walster (1972); Langlois et al. (2000) meta | Models, spokespeople | A |
| SOC-23 | **Social facilitation / audience effects** | Being watched changes behaviour | Zajonc (1965); Bateson, Nettle & Roberts (2006) "watching eyes" (later replications weak) | Live counters; "watching eyes" itself is C | B / C |
| SOC-24 | **Gift-giving & social obligations** | Gifts carry social meaning and obligation | Mauss (1925); Belk (1979) | Gifting flows, wish lists | B |
| SOC-25 | **Social reward (neural)** | Approval activates the reward system like money does | Izuma, Saito & Sadato (2008) | Likes, badges, public reviews | B |
| SOC-26 | **Social conformity (neural)** | Conflict with the group generates an error-like signal | Klucharev et al. (2009) | Explains the pull of social proof | B |

---

## 8. Compliance techniques (sequential requests)

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| CMP-01 | **Foot-in-the-door** | A small yes leads to a bigger yes | Freedman & Fraser (1966); Burger (1999) meta | Email sign-up → first purchase → subscription | B |
| CMP-02 | **Door-in-the-face** | A big rejected request, followed by a smaller "concession" | Cialdini et al. (1975); O'Keefe & Hale (1998) meta | Show the premium plan, then the "downgrade" offer on exit | B |
| CMP-03 | **Low-ball** | Commit at a low price, then terms change | Cialdini et al. (1978); Burger & Petty (1981) | Unethical and often unlawful (bait-and-switch) | B (effect) / avoid |
| CMP-04 | **That's-not-all** | Adding bonuses before the customer responds | Burger (1986) | "…and we'll include a free case" | B |
| CMP-05 | **Even-a-penny-helps / legitimising paltry contributions** | Lowering the minimum increases participation | Cialdini & Schroeder (1976); Andrews et al. (2008) meta | "Round up for charity", "from $1" | B |
| CMP-06 | **But-you-are-free** | Affirming freedom of choice increases compliance | Guéguen & Pascual (2000); Carpenter (2013) meta | "No pressure, cancel anytime" | B |
| CMP-07 | **Disrupt-then-reframe** | A small oddity disrupts resistance, then a reframe | Davis & Knowles (1999); Carpenter & Boster (2009) meta | Unusual price expressions ("300 pennies") | C |
| CMP-08 | **Labelling technique** | Assigning a trait leads to trait-consistent behaviour | Kraut (1973); Tybout & Yalch (1980) | "As one of our most loyal customers…" | C |
| CMP-09 | **Question-behaviour effect / mere measurement** | Asking about intentions increases the behaviour | Sherman (1980); Morwitz, Johnson & Schmittlein (1993); Spangenberg et al. (2016) meta | "Will you be ordering for the holidays?" surveys | B |
| CMP-10 | **Fear-then-relief** | Relief after anxiety lowers resistance | Dolinski & Nawrat (1998) | Mostly unethical in commerce | C |

---

## 9. Motivation, goals, habits and engagement

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| MOT-01 | **Goal-gradient effect** | Effort accelerates as the goal gets closer | Hull (1932); Kivetz, Urminsky & Zheng (2006) coffee cards | Punch cards, progress to the next tier | A |
| MOT-02 | **Endowed progress effect** | Artificial head-starts increase completion | Nunes & Drèze (2006) car wash: 2/10 stamped beats 0/8 | Pre-filled loyalty progress, profile completeness | B |
| MOT-03 | **Small-area hypothesis** | Focusing on whichever is smaller, progress made or progress remaining, increases motivation | Koo & Fishbach (2012) | Show "2 done" early, "1 to go" late | B |
| MOT-04 | **Fresh start effect** | Temporal landmarks spur aspirational behaviour | Dai, Milkman & Riis (2014) | New Year, birthday and Monday campaigns | B |
| MOT-05 | **Zeigarnik effect** | Unfinished tasks stay on the mind | Zeigarnik (1927); Ghibellini & Meier (2023) meta: no general memory advantage | Incomplete profiles and checklists; "pick up where you left off" | C |
| MOT-06 | **Curiosity / information gap** | A gap in knowledge creates the urge to close it | Loewenstein (1994); Kang et al. (2009) | Mystery boxes, teasers, "reveal" mechanics | B |
| MOT-07 | **Variable-ratio reinforcement** | Unpredictable rewards produce persistent behaviour | Ferster & Skinner (1957) | Surprise rewards, loot boxes (regulated in some places), feeds | A (lab) / ethical risk |
| MOT-08 | **Reward prediction error** | Dopamine signals *better-than-expected*, not reward itself | Schultz, Dayan & Montague (1997) | Surprise and delight; under-promise and over-deliver | A |
| MOT-09 | **Wanting vs. liking** | Dopamine drives desire ("wanting"), separate from pleasure ("liking") | Berridge & Robinson (1998); Berridge (2009) | Anticipation marketing; cravings can be engineered without satisfaction | A |
| MOT-10 | **Anticipatory utility / savouring** | Pleasure from waiting for an experience | Loewenstein (1987); Kumar, Killingsworth & Gilovich (2014) | Pre-order excitement, countdown to launch, "your trip is in 10 days" | B |
| MOT-11 | **Self-determination theory** | Autonomy, competence and relatedness drive intrinsic motivation | Deci & Ryan (1985, 2000) | Customisation, mastery content, community | A |
| MOT-12 | **Overjustification effect** | External rewards can crowd out intrinsic motivation | Lepper, Greene & Nisbett (1973); Deci, Koestner & Ryan (1999) meta | Don't pay people for things they already love doing (e.g. reviews) | B |
| MOT-13 | **Goal-setting theory** | Specific, challenging goals improve performance | Locke & Latham (2002) | Savings goals, fitness targets, spend-to-unlock | A |
| MOT-14 | **Habit formation** | Context-cued, repeated behaviours become automatic | Wood & Neal (2007); Lally et al. (2010) median 66 days | Replenishment cadence, daily rituals | A |
| MOT-15 | **Fogg Behavior Model (B = MAP)** | Behaviour happens when motivation, ability and a prompt converge | Fogg (2009) | Lower ability barriers, time prompts | P |
| MOT-16 | **Hook model** | Trigger → action → variable reward → investment | Eyal (2014) | Engagement loops | P |
| MOT-17 | **IKEA effect / effort heuristic** | We value what we helped make, and effort signals quality | Norton, Mochon & Ariely (2012); Kruger et al. (2004) | DIY kits, configurators, co-creation | B |
| MOT-18 | **Labour illusion / operational transparency** | Visible effort increases perceived value | Buell & Norton (2011); Buell, Kim & Tsay (2017) | "Searching 400 airlines…", order tracking timelines | B |
| MOT-19 | **Gamification** | Game elements increase engagement (context-dependent) | Hamari, Koivisto & Sarsa (2014) review; Sailer & Homner (2020) meta | Badges, levels, quests, streaks | B |
| MOT-20 | **Streaks** | Breaking a streak feels like a loss | Silverman & Barasch (2023) | Daily check-ins, learning apps | B/C |
| MOT-21 | **Status & tiers** | Elite status motivates, and losing status hurts | Drèze & Nunes (2009) | Tiered loyalty (Gold/Platinum) | B |
| MOT-22 | **Scarcity mindset** | Lack of resources narrows attention | Mullainathan & Shafir (2013); Mani et al. (2013); O'Donnell et al. (2021) failed replication | Design for financially stressed users | C |
| MOT-23 | **Self-control & temptation** | Present-biased choices of vices | Hoch & Loewenstein (1991); Baumeister (2002) | Impulse buys and healthy-choice nudges | B |
| MOT-24 | **Licensing effect** | A virtuous act licenses a later indulgence | Khan & Dhar (2006); Blanken, van de Ven & Zeelenberg (2015) meta (small) | "You've been good, treat yourself" | C |
| MOT-25 | **Autonomy & reactance** | Pressure triggers resistance | Brehm (1966); Rains (2013) meta | Avoid hard sell; offer choices | A |

---

## 10. Time, urgency and intertemporal choice

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| TIM-01 | **Present bias / hyperbolic discounting** | Immediate rewards are disproportionately preferred | Laibson (1997); O'Donoghue & Rabin (1999); Frederick, Loewenstein & O'Donoghue (2002) review | Instant gratification: same-day delivery, "use it today"; BNPL | A |
| TIM-02 | **β–δ neural systems** | Limbic areas respond to immediate rewards, prefrontal areas to all | McClure, Laibson, Loewenstein & Cohen (2004) | Neural basis of impulse buying | B |
| TIM-03 | **Deadline / urgency effect** | Deadlines increase action, but long deadlines reduce completion | Ariely & Wertenbroch (2002); Shu & Gneezy (2010) gift certificates; Inman & McAlister (1994) | Real deadlines for offers; short redemption windows | A |
| TIM-04 | **Temporal construal (construal level theory)** | Distant events are thought of abstractly (why), near events concretely (how) | Trope & Liberman (2003, 2010) | Desirability messaging for later purchases, feasibility messaging for now | B |
| TIM-05 | **Time vs. money framing** | Focusing on time evokes emotional connection; money evokes value-seeking | Mogilner & Aaker (2009) | "Make time for…" vs "save $" | C |
| TIM-06 | **Waiting & queue psychology** | Unoccupied, unexplained or uncertain waits feel longer | Maister (1985); Larson (1987) | Progress indicators, delivery ETAs, skeleton screens | B |
| TIM-07 | **Doherty threshold / response-time effects** | Productivity and engagement rise when response time is under ~400 ms | Doherty & Thadani (1982); industry speed studies (e.g. Deloitte/Google 2020) | Page speed is conversion | B / P |
| TIM-08 | **Seasonality & payday effects** | Spending spikes when liquidity arrives | Stephens (2003); Shapiro (2005) | Time campaigns to paydays and benefit dates | A |
| TIM-09 | **Decision deferral** | Hard choices get postponed | Tversky & Shafir (1992); Dhar (1997) | Reduce conflict; recommend; "save for later" with a reminder | A |

---

## 11. Memory, attention and perception (incl. UX laws)

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| ATT-01 | **Von Restorff (isolation) effect** | Distinct items are remembered | von Restorff (1933); Hunt (1995) | Highlight the recommended plan or CTA | A |
| ATT-02 | **Picture superiority effect** | Images are remembered better than words | Paivio (1971); Shepard (1967) | Visual-first product pages | A |
| ATT-03 | **Peak–end rule** | Experiences are judged by their peak and their end | Kahneman et al. (1993); Redelmeier & Kahneman (1996); Fredrickson & Kahneman (1993) | Delightful unboxing; a good end to checkout and returns | A/B |
| ATT-04 | **Duration neglect** | The length of an experience barely affects how it's remembered | Fredrickson & Kahneman (1993) | Focus on high points, not length | B |
| ATT-05 | **Cognitive load** | Working memory is limited, so extra load impairs decisions | Sweller (1988); Shiv & Fedorikhin (1999) load → cake over fruit | Simplify; under load people choose affectively | A |
| ATT-06 | **Working-memory limits (7±2 → 4±1)** | About 4 chunks fit in working memory | Miller (1956); Cowan (2001) | Fewer comparison attributes, chunked numbers | A (Cowan) |
| ATT-07 | **Hick–Hyman law** | Decision time grows with the log of the number of options | Hick (1952); Hyman (1953) | Short menus, focused navigation | A (simple RT) / P (complex UI) |
| ATT-08 | **Fitts's law** | Time to hit a target depends on its distance and size | Fitts (1954) | Big, close CTAs; thumb zones on mobile | A |
| ATT-09 | **Jakob's law** | Users expect your site to work like the others they use | Nielsen (2000) | Follow checkout conventions | P |
| ATT-10 | **Aesthetic–usability effect** | Attractive designs are perceived as easier to use | Kurosu & Kashimura (1995); Tractinsky et al. (2000) | Visual polish raises trust | B |
| ATT-11 | **Banner blindness** | Users ignore ad-like areas | Benway & Lane (1998); Hervet et al. (2011) | Don't make key info look like an ad | B |
| ATT-12 | **Scanning patterns (F-pattern, etc.)** | Users scan text-heavy pages in predictable patterns | Nielsen (2006) eye-tracking | Front-load headings and bullet starts | P |
| ATT-13 | **Gaze cueing** | We follow where faces look | Driver et al. (1999); Friesen & Kingstone (1998) | Models looking toward the product or CTA | B |
| ATT-14 | **Visual salience bias in choice** | Under time pressure, visually salient items are chosen more | Milosavljevic et al. (2012) | Packaging contrast, highlighted options | B |
| ATT-15 | **Attentional drift-diffusion** | Items looked at longer are chosen more | Krajbich, Armel & Rangel (2010) | Hero placement, dwell-time design | A/B |
| ATT-16 | **Eye-level / shelf position** | Vertical position drives attention and sales | Chandon et al. (2009); Drèze, Hoch & Purk (1994) | "Eye level is buy level"; slotting fees | B |
| ATT-17 | **Gestalt principles** | Proximity, similarity, closure and common region group elements | Wertheimer (1923); Palmer (1992) | Layout grouping of price, options and CTA | A |
| ATT-18 | **Inattentional & change blindness** | Unattended changes go unnoticed | Simons & Chabris (1999) | Don't rely on users noticing changes (prices, terms) | A |
| ATT-19 | **Cocktail-party effect / personal relevance** | Personally relevant cues (e.g. your own name) grab attention | Cherry (1953); Moray (1959) | Name in subject lines (modest effect) | B |
| ATT-20 | **Self-reference effect** | Self-relevant information is remembered better | Rogers, Kuiper & Kirker (1977); Symons & Johnson (1997) meta | "Imagine yourself…" copy; personalised recommendations | A |
| ATT-21 | **Mental simulation / imagery** | Imagining use increases intent | Escalas (2004); Elder & Krishna (2012) product orientation toward the dominant hand | Lifestyle imagery, AR, handle facing the right | B |
| ATT-22 | **Concreteness effect** | Concrete language is better remembered and more persuasive | Paivio (1971); Packard & Berger (2021) concrete language in service | Specific benefits ("fits 3 laptops") | B |

---

## 12. Emotion, affect and visceral states

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| EMO-01 | **Dual-process (System 1 / System 2)** | Fast intuitive processes vs slow deliberate ones | Kahneman (2011); Evans & Stanovich (2013) | Design for System 1 at impulse moments and System 2 for considered purchases | P/A |
| EMO-02 | **Somatic marker hypothesis** | Bodily emotional signals guide decisions | Damasio (1994); Bechara et al. (1997); Dunn, Dalgleish & Lawrence (2006) critique | Emotion is an input to choice, not noise | C |
| EMO-03 | **Appraisal-tendency framework** | Specific emotions carry specific decision tendencies (fear → caution, anger → risk-taking) | Lerner & Keltner (2000, 2001) | Match emotion in creative to the action you want | B |
| EMO-04 | **Incidental emotion carryover** | Unrelated feelings alter prices and choices | Lerner, Small & Loewenstein (2004) sadness raises buying price; Cryder et al. (2008) | Context (news, ads, weather) influences spending | B/C |
| EMO-05 | **Mood-congruence** | Mood biases evaluation in the same direction | Isen et al. (1978); Schwarz & Clore (1983) | Positive environments raise product evaluations | B |
| EMO-06 | **Arousal effects** | High arousal intensifies responses and sharing | Berger & Milkman (2012); Ariely & Loewenstein (2006) | High-arousal creative for virality | B |
| EMO-07 | **Retail therapy** | Shopping repairs sad mood | Atalay & Meloy (2011); Rick, Pereira & Burson (2014) | Self-gifting campaigns (with responsible design) | B |
| EMO-08 | **Hedonic adaptation** | Pleasure from purchases fades | Brickman, Coates & Janoff-Bulman (1978); Frederick & Loewenstein (1999) | Refresh experiences; subscriptions with novelty | A |
| EMO-09 | **Experiential vs. material purchases** | Experiences make people happier for longer | Van Boven & Gilovich (2003); Gilovich, Kumar & Jampol (2015) | Frame products as experiences | B |
| EMO-10 | **Hedonic vs utilitarian goods** | Hedonic purchases need justification; discounts and effort help | Dhar & Wertenbroch (2000); Okada (2005) | "You deserve it"; justification messaging; discounts work better on hedonic items | B |
| EMO-11 | **Guilt & justification** | Guilt reduces hedonic buying; a licence restores it | Kivetz & Simonson (2002); Kivetz & Zheng (2006) | "Earn" rewards; charity tie-ins with indulgences (Strahilevitz & Myers 1998) | B |
| EMO-12 | **Fear appeals** | Fear plus an efficacy message changes behaviour | Witte (1992); Tannenbaum et al. (2015) meta | Security and insurance products; must include a solution | B |
| EMO-13 | **Humour** | Humour gains attention; its effect on persuasion is mixed | Eisend (2009) meta | Brand likeability | B |
| EMO-14 | **Nostalgia** | Nostalgia raises willingness to pay and social connectedness | Lasaleta, Sedikides & Vohs (2014) | Retro product lines, anniversaries | B/C |
| EMO-15 | **FOMO** | Anxiety about missing rewarding experiences | Przybylski et al. (2013) | Social commerce, drops (ethical limits) | B (construct) / C (sales effect) |
| EMO-16 | **Hunger & visceral states** | Hunger increases acquisition, even of non-food items | Xu, Schwarz & Wyer (2015); Nisbett & Kanouse (1969) | Food delivery timing | B/C |

---

## 13. Persuasion and attitude models

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| PER-01 | **Elaboration Likelihood Model** | Central route (arguments) vs peripheral route (cues), depending on motivation and ability | Petty & Cacioppo (1986); Petty, Cacioppo & Schumann (1983) | Rich specs for high-involvement purchases; cues for low-involvement ones | A |
| PER-02 | **Heuristic–Systematic Model** | Similar to ELM, with parallel processing | Chaiken (1980) | Same as above | A |
| PER-03 | **Persuasion Knowledge Model** | Recognising a tactic triggers resistance | Friestad & Wright (1994) | Overt tactics backfire; disclosed ads are discounted | A |
| PER-04 | **Psychological reactance** | Threats to freedom provoke opposition | Brehm (1966); Rains (2013) meta | Soft CTAs; avoid "you must" | A |
| PER-05 | **Inoculation theory** | Pre-exposure to weak counter-arguments builds resistance | McGuire (1961); Banas & Rains (2010) meta | Pre-empt competitor claims and objections ("you might hear…") | A |
| PER-06 | **Two-sided messages** | Acknowledging downsides raises credibility | Allen (1991); Eisend (2006) meta | FAQ honesty, "who this is not for" | B |
| PER-07 | **Narrative transportation** | Being absorbed in a story reduces counter-arguing | Green & Brock (2000); van Laer et al. (2014) meta | Brand stories, customer journeys | A |
| PER-08 | **Regulatory focus** | Promotion focus (gains) vs prevention focus (safety) | Higgins (1997) | Segment copy by goal orientation | B |
| PER-09 | **Regulatory fit** | Messages that fit a person's orientation "feel right" | Higgins (2000); Cesario, Grant & Higgins (2004); Motyka et al. (2014) meta | Eager vs vigilant framing | B |
| PER-10 | **Theory of Planned Behaviour** | Attitudes, norms and perceived control predict intention | Ajzen (1991); Armitage & Conner (2001) meta | Surveys for purchase intent; remove control barriers | A |
| PER-11 | **Technology Acceptance Model** | Perceived usefulness and ease of use drive adoption | Davis (1989); Venkatesh & Davis (2000) | App and feature adoption | A |
| PER-12 | **Cognitive dissonance** | Discomfort from inconsistency drives attitude change | Festinger (1957); Festinger & Carlsmith (1959) | Post-purchase reassurance; commitment reinforcement | A/B |
| PER-13 | **Effort justification** | We value what cost us effort | Aronson & Mills (1959) | Exclusive application processes, waitlists | B |
| PER-14 | **Repetition & wear-out** | Repetition helps up to a point, then hurts | Cacioppo & Petty (1979); Pechmann & Stewart (1988) | Frequency caps in ads | A |
| PER-15 | **Message specificity & numbers** | Specific claims are more credible | Xie & Kronrod (2012); Schindler & Yalch (2006) | "Lasts 47 hours" vs "long-lasting" | B |
| PER-16 | **Vividness effect** | Vivid information is overweighted (effect weaker than assumed) | Nisbett & Ross (1980); Taylor & Thompson (1982) review | Testimonials vs statistics | C |
| PER-17 | **Question framing / rhetorical questions** | Questions increase processing | Burnkrant & Howard (1984) | Headline testing | C |
| PER-18 | **Personalisation & tailoring** | Tailored messages outperform generic ones | Noar, Benac & Harris (2007) meta; Matz et al. (2017) psychological targeting | Recommendations, segmentation (privacy limits) | B |
| PER-19 | **Personalisation–privacy paradox** | Personalisation helps until it feels creepy | Aguirre et al. (2015); Awad & Krishnan (2006) | Explain why you're recommending something; keep data transparent | B |

---

## 14. Sensory and atmospheric (physical and digital retail)

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| SEN-01 | **Atmospherics / servicescape** | The environment shapes affect and behaviour | Kotler (1973); Bitner (1992); Mehrabian & Russell (1974) PAD model | Store design, website ambience | A (framework) |
| SEN-02 | **Music tempo** | Slower music → slower shopping and more spending | Milliman (1982, 1986) | In-store playlists | B/C |
| SEN-03 | **Music congruence** | Congruent music primes related choices | North, Hargreaves & McKendrick (1997, 1999) French/German wine; Areni & Kim (1993) classical music | Thematic music | C |
| SEN-04 | **Ambient scent** | Congruent scent improves evaluations and dwell time | Spangenberg, Crowley & Henderson (1996); Bosmans (2006); Roschk, Loureiro & Breitsohl (2017) meta | Scent branding | B |
| SEN-05 | **Touch / haptics** | Touch increases ownership, confidence and willingness to pay | Peck & Childers (2003) need for touch; Peck & Shu (2009) | Free returns, AR, sampling, in-store trials | B |
| SEN-06 | **Colour** | Colour affects brand perception and attention; red signals savings to some | Labrecque & Milne (2012); Puccinelli et al. (2013) | Brand palettes, sale tags | C |
| SEN-07 | **Crossmodal correspondences** | Senses inform one another (e.g. sound → taste) | Spence (2011) | Packaging sounds, sonic branding | B |
| SEN-08 | **Lighting & temperature** | Ambient conditions shift mood and preferences | Areni & Kim (1994); Huang et al. (2014) warmth/conformity (contested) | Store lighting | C |
| SEN-09 | **Crowding** | Perceived crowding lowers satisfaction, although "buzz" can attract | Machleit, Eroglu & Mantel (2000) | Store layout; "busy" indicators | B |
| SEN-10 | **Store layout & flow** | Decompression zone, racetrack layout, right-turn bias | Underhill, *Why We Buy* (1999); Hui et al. (2009) path data | Store and digital navigation design | P |
| SEN-11 | **Gruen transfer** | Disorienting layouts shift shoppers from goal-directed to impulse mode | Gruen (attributed); Underhill (1999) | Ethical concern; IKEA-style paths | P |
| SEN-12 | **Packaging & product size cues** | Pack size and shape alter perceived quantity and consumption | Wansink (1996) (see §18 caveats); Raghubir & Krishna (1999) elongation | Package design | C |
| SEN-13 | **Product imagery & orientation** | Images oriented for the dominant hand raise mental simulation | Elder & Krishna (2012) | Product photography | B |
| SEN-14 | **Food & visual appetite** | Food images activate reward regions | Killgore et al. (2003); van der Laan et al. (2011) meta | Food delivery imagery | A/B |

---

## 15. Neuroscience and neuroeconomics of purchasing

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| NEU-01 | **Neural predictors of purchase** | Nucleus accumbens tracks product preference, insula tracks excessive price, mPFC tracks net value; each predicts buying | Knutson et al. (2007) | Explains why showing the product before the price may matter | B |
| NEU-02 | **Brand effects on reward valuation** | Brand knowledge changes neural responses to the same product | McClure et al. (2004) Coke/Pepsi | Brand equity is a physiological reality | B |
| NEU-03 | **Price modulates experienced pleasure** | Higher stated price → more mOFC activity and reported pleasantness | Plassmann et al. (2008) | Supports price–quality positioning | B |
| NEU-04 | **Neural forecasting of population choices** | Small-sample brain responses predict market outcomes better than self-reports do | Berns & Moore (2012); Falk, Berkman & Lieberman (2012); Venkatraman et al. (2015); Knutson & Genevsky (2018) review | Neuromarketing pre-testing (an expensive niche) | B/C |
| NEU-05 | **Neural loss aversion** | Gains and losses are encoded asymmetrically; amygdala involvement | Tom et al. (2007); De Martino, Camerer & Adolphs (2010) | Mechanistic support for loss framing | B |
| NEU-06 | **Value comparison in vmPFC** | A common neural "currency" for valuation | Rangel, Camerer & Montague (2008); Bartra, McGuire & Kable (2013) meta | Theory foundation | A |
| NEU-07 | **Choice-set size inverted-U** | Striatal and ACC activity peaks at moderate set sizes (~8–15) | Reutskaja et al. (2018) | Moderate assortment sizes | C |
| NEU-08 | **Social reward & conformity** | See SOC-25 and SOC-26 | Izuma et al. (2008); Klucharev et al. (2009) | — | B |
| NEU-09 | **Oxytocin & trust** | Claimed to raise trust | Kosfeld et al. (2005); Nave, Camerer & McCullough (2015) review: weak and unreliable | Don't build strategy on it | D |
| NEU-10 | **Mirror neurons in marketing** | Claimed basis of empathy-driven buying | Rizzolatti & Craighero (2004) for the neuroscience; Hickok (2014) critique | Over-hyped in marketing | C/D |
| NEU-11 | **"Buy button" in the brain** | Popular neuromarketing claim | Lindstrom, *Buyology* (2008) | No scientific support | D |
| NEU-12 | **Reverse-inference caveat** | Activity in a region ≠ a specific mental state | Poldrack (2006) | Be sceptical of neuromarketing vendors | — |

---

## 16. Trust, risk and uncertainty reduction

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| TRU-01 | **Signalling theory** | Costly signals credibly communicate quality | Spence (1973); Kirmani & Rao (2000) | Warranties, guarantees, high ad spend, certifications | A |
| TRU-02 | **Risk reversal / guarantees** | Shifting risk onto the seller increases conversion | Shimp & Bearden (1982); Wood (2001) lenient returns | Money-back guarantees, free returns | B |
| TRU-03 | **Return-policy leniency** | Lenient policies raise purchases more than returns | Janakiraman, Syrdal & Freling (2016) meta | Longer return windows | A/B |
| TRU-04 | **Trust seals & third-party assurance** | Badges reduce perceived risk (strongest for unknown merchants) | Kimery & McCord (2002); Özpolat et al. (2013) field | Payment logos, security badges | C |
| TRU-05 | **Initial trust formation online** | Site quality, reputation and assurances build first-time trust | McKnight, Choudhury & Kacmar (2002); Gefen, Karahanna & Straub (2003) | Design quality, reviews, About pages | A |
| TRU-06 | **Uncertainty reduction** | Information reduces risk perceptions | Berger & Calabrese (1975); Bauer (1960) perceived risk | Sizing guides, video, detailed FAQ, delivery ETAs | A |
| TRU-07 | **Transparency effects** | Revealing costs or processes increases trust and willingness to pay | Mohan, Buell & John (2020) cost transparency | "Our cost breakdown" (e.g. radical-transparency brands) | B |
| TRU-08 | **Service recovery paradox** | A well-recovered failure can beat no failure | McCollough & Bharadwaj (1992); de Matos, Henrique & Rossi (2007) meta: affects satisfaction, not loyalty | Excellent complaint handling (don't engineer failures) | C |
| TRU-09 | **Fairness & procedural justice** | Fair processes increase acceptance of outcomes | Tax, Brown & Chandrashekaran (1998) | Clear policies, consistent enforcement | A |
| TRU-10 | **Risk-as-feelings** | Emotional reactions to risk diverge from cognitive assessments | Loewenstein et al. (2001) | Reassurance copy at payment | B |
| TRU-11 | **Algorithm aversion / appreciation** | People distrust algorithms after seeing errors, but sometimes prefer algorithmic advice | Dietvorst, Simmons & Massey (2015); Logg, Minson & Moore (2019) | AI recommendations and shopping assistants: explain and allow control | B |

---

## 17. Post-purchase, loyalty and retention

| ID | Principle | Mechanism | Key evidence | Commerce application | Grade |
|---|---|---|---|---|---|
| RET-01 | **Post-purchase dissonance (buyer's remorse)** | Doubt after commitment | Festinger (1957); Sweeney, Hausknecht & Soutar (2000) | Confirmation emails that reinforce the choice | B |
| RET-02 | **Sunk cost fallacy** | Continuing because of past investment | Arkes & Blumer (1985); Roth et al. (2015) meta | Membership usage; "you've already earned…" (use ethically) | B |
| RET-03 | **Switching costs & inertia** | Effort and loss of benefits keep customers | Burnham, Frels & Mahajan (2003) | Data portability, earned status | A |
| RET-04 | **Loyalty programme design** | Points pressure and rewarded behaviour | Taylor & Neslin (2005); Kivetz, Urminsky & Zheng (2006) | Rewards curves, thresholds | A |
| RET-05 | **Breakage** | Unredeemed value (gift cards, points) | Industry accounting; Shu & Gneezy (2010) | Revenue effect (regulated in some jurisdictions) | A |
| RET-06 | **Surprise & delight** | Unexpected rewards trigger positive prediction errors (MOT-08) | Oliver, Rust & Varki (1997) customer delight | Random upgrades, handwritten notes | B |
| RET-07 | **Customer effort** | Lower effort predicts loyalty better than delight does | Dixon, Freeman & Toman (2010) HBR (practitioner) | Frictionless support | C |
| RET-08 | **Expectation–disconfirmation** | Satisfaction = performance vs expectations | Oliver (1980) | Don't over-promise in ads | A |
| RET-09 | **Auto-renewal inertia** | Renewals continue through inattention | Einav et al. (2023, auto-renewal & newspaper subscriptions); Miller, Sahni & Strulov-Shlain (2023) | Big revenue lever; heavily regulated (§19) | A |
| RET-10 | **Pause instead of cancel** | Offering an intermediate option reduces churn (compromise effect) | Industry practice | Pause plans, downgrade options | P |
| RET-11 | **Consumption reminders** | Usage prompts raise satisfaction and renewal | Soman & Gourville (2001) | "You haven't used X yet" | B |

---

## 18. Replication watchlist (do *not* cite uncritically)

| Effect | Original claim | What happened | Status |
|---|---|---|---|
| **Ego depletion** | Self-control is a depletable resource (Baumeister et al., 1998) | Multi-lab RRR found d ≈ 0.04 (Hagger et al., 2016); Vohs et al. (2021) also near zero | D |
| **Glucose restores willpower** | Gailliot et al. (2007) | Not supported (Lange & Eggert, 2014; Vadillo et al., 2016) | D |
| **"Sign at the top" honesty** | Signing before reporting increases honesty (Shu, Mazar, Gino, Ariely & Bazerman, 2012) | Failed replication (Kristal et al., 2020); paper **retracted 2021** after data fabrication was found | D (retracted) |
| **Wansink food studies** | Bottomless soup bowls, plate size, "Elmo" stickers, etc. | 18+ papers retracted (2017–2019); conclusions untrustworthy | D |
| **Money priming** | Thoughts of money make people self-sufficient (Vohs et al., 2006) | Many failed replications (Rohrer, Pashler & Harris, 2015; Many Labs 3) | D |
| **Warmth priming** | Warm coffee → warmer judgments of people (Williams & Bargh, 2008) | Failed (Lynott et al., 2014) | D |
| **Elderly priming** | Old-age words → slower walking (Bargh et al., 1996) | Failed (Doyen et al., 2012) | D |
| **Power posing** | Expansive poses raise testosterone and risk-taking (Carney et al., 2010) | Hormonal effects failed (Ranehill et al., 2015); first author disavowed them | D |
| **Facial feedback (pen in mouth)** | Strack et al. (1988) | RRR null (Wagenmakers et al., 2016); later Many Smiles (2022) found a small effect for posed smiles | C |
| **Choice overload** | 6 vs 24 jams (Iyengar & Lepper, 2000) | Meta mean ≈ 0 (Scheibehenne et al., 2010); moderators exist (Chernev et al., 2015) | C |
| **Decoy effect in the field** | Huber et al. (1982) | Weak or absent with real, non-numeric options (Frederick et al., 2014) | C |
| **Zeigarnik memory effect** | Zeigarnik (1927) | No general memory advantage (Ghibellini & Meier, 2023); the motivational effect is still plausible | C |
| **Hungry judges / decision fatigue** | Parole rulings fall before breaks (Danziger et al., 2011) | Confounded by case ordering (Weinshall-Margel & Shapard, 2011; Glöckner, 2016) | C |
| **Scarcity mindset IQ drop** | Mani et al. (2013) | Partial failure (O'Donnell et al., 2021) | C |
| **Oxytocin trust** | Kosfeld et al. (2005) | Unreliable (Nave et al., 2015) | D |
| **Red enhances attraction** | Elliot & Niesta (2008) | Not replicated (Lehmann et al., 2018) | D |
| **Noun labels ("voter")** | Bryan et al. (2011) | Failed in a large field study (Gerber et al., 2016) | C/D |
| **Hotel towel social norms** | Goldstein et al. (2008) | Mixed replications (Bohner & Schlüter, 2014; Scheibehenne et al., 2016 Bayesian re-analysis) | C (specific script) |
| **Nudge effectiveness overall** | Large average effects (Mertens et al., 2022: d = 0.43) | No evidence after publication-bias correction (Maier et al., 2022); 1.4 pp in nudge units (DellaVigna & Linos, 2022) | Effects are real but small; test everything |
| **Heavy clipboards / weight = importance** | Ackerman, Nocera & Bargh (2010) | Weak or failed replications | C/D |
| **Unconscious thought advantage** | Dijksterhuis et al. (2006) | Not supported (Nieuwenstein et al., 2015) | D |

**Fraud note:** In 2023 Francesca Gino was the subject of fabrication allegations (Data Colada) covering several papers, including work on honesty; Harvard later revoked her tenure (2025). Treat her single-study findings with caution.

---

## 19. Ethics and regulation: where persuasion becomes a dark pattern

**Key research:** Brignull (2010) coined "dark patterns". Mathur et al. (2019) found 1,818 instances of 15 types across ~11K shopping sites. Luguri & Strahilevitz (2021) found mild dark patterns doubled acceptance and aggressive ones nearly quadrupled it, with less-educated users most affected. See also Gray et al. (2018) and OECD (2022) *Dark Commercial Patterns*.

| Dark pattern | Abuses principle | Ethical alternative |
|---|---|---|
| Fake scarcity / fake low-stock | Scarcity (INF-06) | Real inventory counts only |
| Fake countdown timers | Urgency (TIM-03) | Real deadlines |
| Fake social proof ("Jane just bought…" fabricated) | Social proof (INF-03) | Real, verifiable activity |
| Fake or incentivised-only-positive reviews | Reviews (SOC-07) | Verified reviews; disclose incentives |
| Confirmshaming ("No thanks, I hate saving money") | Loss aversion, consistency | Neutral decline text |
| Sneak into basket / pre-ticked paid add-ons | Default effect (CHO-01) | Opt-in for paid extras |
| Drip pricing / hidden fees | Partitioning (PRC-13, PRC-14) | All-in pricing from the start |
| Roach motel / hard to cancel | Friction (CHO-04), status quo | Cancel as easy as sign-up |
| Forced continuity (silent trial-to-paid) | Inertia (RET-09) | Reminder before charge |
| Nagging | Mere exposure, attrition | Respect "no" |
| Trick questions / double negatives | Framing, cognitive load | Plain language |
| Disguised ads | Persuasion knowledge (PER-03) | Clear labels |
| Bait-and-switch / low-ball | Commitment (CMP-03) | Honour the advertised offer |
| Privacy zuckering | Defaults, fatigue | Privacy-protective defaults |
| Pressured selling via manipulative gamification | Variable rewards (MOT-07) | Transparent odds; age gates |

**Regulatory landscape (as of late 2025; verify before relying on it, this is not legal advice):**

- **EU:** Unfair Commercial Practices Directive (with its 2021 guidance on dark patterns); Omnibus Directive (2019/2161): genuine reference prices (30-day lowest price rule), review authenticity; Consumer Rights Directive (pre-ticked boxes for paid extras banned); **Digital Services Act Art. 25** (dark patterns on online platforms); GDPR / ePrivacy consent rules; a proposed Digital Fairness Act addressing dark patterns, addictive design and subscriptions is in consultation.
- **UK:** Digital Markets, Competition and Consumers Act 2024: from April 2025 the CMA can fine directly, fake reviews and hidden mandatory fees (drip pricing) are banned, and subscription-contract rules are being phased in; Consumer Protection from Unfair Trading Regulations (now largely restated in DMCCA).
- **US:** FTC Act §5 (unfair and deceptive practices); FTC staff report *Bringing Dark Patterns to Light* (2022); **FTC rule on fake reviews and testimonials** (in effect Oct 2024); **FTC rule on unfair or deceptive fees** covering live-event tickets and short-term lodging (in effect May 2025); the FTC "click-to-cancel" Negative Option Rule was **vacated by the 8th Circuit in July 2025**, but ROSCA and state auto-renewal laws (e.g. California's amended ARL, effective July 2025) still apply; CPRA (California) treats consent obtained via dark patterns as invalid.
- **Loot boxes and gambling-like mechanics** are regulated in some jurisdictions (e.g. Belgium's ban; disclosure-of-odds rules elsewhere).

**Recommended house rule:** use behavioural principles to *reduce friction and confusion for the customer's own goals*, never to create false beliefs or to exploit inattention. A good test is Thaler's three principles of good nudging: be transparent and never misleading, make it easy to opt out, and believe the behaviour you're encouraging will improve the welfare of the person being nudged.

---

## Verification backlog

This v0.1 was compiled from established literature without a line-by-line source check. Before external use:

- [ ] Spot-check every citation (author, year, finding) against the original paper or a review
- [ ] Re-verify the effect sizes quoted (λ for loss aversion, default-effect d, nudge-unit 1.4 pp, StubHub drip pricing %)
- [ ] Re-check the regulatory status in §19, which changes frequently
- [ ] Cross-check against Michie's BCTTv1 (93 techniques) and the Wikipedia/Codex bias lists for gaps relevant to commerce
- [ ] Add DOIs and links

## Suggested next steps

1. **Machine-readable dataset** (`data/principles.json` / `.csv`): one record per principle with `id`, `name`, `aliases[]`, `family`, `mechanism`, `sources[]` (with DOI), `commerce_applications[]`, `funnel_stage[]` (awareness → consideration → checkout → retention), `channel[]` (web, email, store, app), `evidence_grade`, `ethical_risk` (low/med/high) and `related_ids[]`.
2. **Funnel mapping:** a matrix of principles × funnel stage × touchpoint, for designing experiments.
3. **Experiment playbook:** for each A/B-grade principle, one or two ready-to-test hypotheses with the metric to watch.
4. **Living review:** a quarterly sweep of new meta-analyses and replications that updates the grades.
