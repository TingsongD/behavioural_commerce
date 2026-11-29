# Chapter 11: Choice Architecture

You are booking a weekend away online. The site greets you with three room types, and the middle one, "Most popular," is already highlighted. You click through. The next page offers breakfast, and the box for "Breakfast for two" is pre-checked. You leave it alone. Then come travel insurance, a late checkout, and a newsletter, each with its own little checkbox. Some are checked, some are blank, and you never pause to ask why.

The price on the opening screen was $189 a night. On the final screen, after a "resort fee" and taxes appear, the total is noticeably higher. By then you have spent fifteen minutes comparing photos and typing dates, and starting over on another site feels like a chore. You pay.

Every click along that path was legally yours. Yet an unseen designer decided which box started checked, which room sat at the top of the screen, when the fees came out of hiding, how many clicks it would take to back out, and when a reminder email would land. *Researchers call this choice architecture*, and the small design changes that steer people one way or another are known as nudges.

Every choice we make happens inside a physical or digital layout that either works for us or works on us. Before we inspect the blueprint, one hard statistical reality deserves attention. Choice architecture carries a huge reputation built partly on small, selective academic studies. When economists Stefano DellaVigna and Elizabeth Linos compared nudges published in scholarly journals against trials actually run at scale by two government "nudge units," the average effect was 8.7 percentage points in the journals—and just 1.4 percentage points in the real-world rollouts.[^ch11-7] Selective publication—what researchers call publication bias, printing exciting positive results while dull ones stay in file drawers—explained about 70 percent of that gap.[^ch11-7] Knowing which structural tools pack real weight and which ones barely move the needle lets you spot the traps built into a checkout page—and build better defaults into your own week.


![Figure 11.1: Why heavy structural levers beat tiny nudges—academic nudge trials (+8.7 pp) shrink sixfold inside government nudge units (+1.4 pp), while cutting administrative hassle tripled SNAP food-aid enrollment from 6% to 18%.](figures/fig-11-nudges-scale-friction.png)

## The Power of the Pre-Ticked Box
<!-- CHO-01 -->

Install a new app, join a mailing list, or enroll in a workplace retirement plan, and a dozen settings have already been chosen on your behalf. Most of us never open the menu to change them.

A default is the option you get if you do nothing. Whatever starts checked tends to stay checked, winning far more often than if people had to pick it themselves. *Researchers call this the default effect*. Three overlapping forces give it its grip: switching takes effort, a pre-selected setting looks like advice from whoever designed the form, and the default quickly feels like the status quo, so leaving it feels like giving something up.[^ch11-1][^ch11-2][^ch11-3]

Brigitte Madrian and Dennis Shea captured the effect at a large US corporation that changed one rule in its 401(k) retirement plan.[^ch11-3] Previously, new hires had to opt in; after the switch, they were enrolled automatically and could opt out. Nothing else about the plan changed. Comparing workers hired before and after, Madrian and Shea found participation was significantly higher under automatic enrollment—and many automatically enrolled workers stayed at both the default contribution rate and the default fund, a combination very few earlier hires had picked on their own.[^ch11-3] Inertia and reading the default as the company's advice kept employees right where the form placed them.[^ch11-3]

Pooling 58 studies with 73,675 participants, a meta-analysis (a study that combines the results of many earlier studies) confirmed that defaults have a substantial average effect.[^ch11-2] Across that pool, however, results varied widely: most trials found a positive effect, several found none, and two pushed people the opposite way, with defaults working better for consumer choices than environmental ones and strongest when read as a recommendation or the status quo.[^ch11-2]

Defaults can also shift individual clicks while leaving the bottom line flat. In a large field experiment on charitable giving, default amounts strongly shaped what individuals donated, yet total donations did not change.[^ch11-4] Low default amounts can draw in more donors while shrinking the average gift so the two cancel out.[^ch11-8] In an online shopping study, eco-friendly organic defaults changed that specific pick without spilling over into later, similar choices people made for themselves.[^ch11-9] And the poster child of nudge books—organ donation—is shakier than popular accounts suggest. While Eric Johnson and Daniel Goldstein found large default effects on donor consent rates,[^ch11-10] a 2025 cross-country panel study found that switching countries to opt-out produced a non-significant 7% rise in deceased donors alongside a significant 29% drop in living donors.[^ch11-6]

In retail checkouts, defaults clearly move upgrades. Across two field experiments with travelers, pre-selecting a higher-grade room and meal plan led couples to book pricier rooms and extra meals, though solo travelers were unaffected.[^ch11-5] Pre-checked newsletter boxes, standard shipping speeds, auto-enrolled pensions, and payment screens with one tip percentage already lit up all run on the same inertia.

**How to use this in daily life**

Put inertia on your payroll by setting defaults for your own future self. Arrange an automatic payday transfer into savings so building a reserve happens even when you forget. At work, build your team's checklist directly into the starter template. Just keep the 401(k) trap in mind:[^ch11-3] because people cling to the default *level* as tightly as the default option, a timid default transfer locks in a timid savings rate. And if you set defaults for others, remember the donation trial where default buttons moved individual gifts without changing total giving;[^ch11-4] pick a level you can defend on its merits and keep opting out effortless.

Next time you finish an online order, count how many of your "decisions" were boxes somebody else checked before you arrived.

**Keeping it from clouding your judgment**

These practical habits—and any tested findings noted below—help keep the architecture working for you:

- **Ask who set the default and why.** Because defaults look like advice from the form's author,[^ch11-1] separate a pension default from a retailer's pre-checked travel insurance.
- **Run the blank-form test.** Before clicking on, ask what you would choose if every box on the screen started empty.
- **Check the pre-set number, not just the yes-or-no.** Default contribution rates, tip buttons, and donation tiers anchor what looks normal. Pick your own figure before looking at theirs.
- **Audit your "set and forget" contracts once a year.** Pension contributions, insurance coverage, and subscription tiers accepted years ago may no longer fit.

**How companies and governments use it**

- **Automatic retirement enrollment.** The US corporate switch to automatic enrollment raised retirement participation without changing any financial terms,[^ch11-3] a model now common across workplace pensions.
- **Travel upselling.** Making the higher-grade room and board the default in two field experiments led couples to book better rooms and extra meals, while solo travelers brushed it off.[^ch11-5]
- **Implied defaults in wording.** In a large field experiment, phrasing that implied a feature was already switched on raised mobile-app adoption without a physical checkbox at all.[^ch11-x1] Lines like "Your plan includes…" do the work of a check mark.
- **Organ donation as a policy caution.** Countries that switched to opt-out did not reliably gain deceased donors and saw a 29% drop in living donors.[^ch11-6] A default that shines in a survey can disappoint as national policy.
- **Legal bans on pre-checked charges.** In the EU, a merchant needs the consumer's express consent for any extra payment; if consent came from a default option such as a pre-ticked box, the buyer is entitled to a refund.[^ch11-x2]

**Try this:** before clicking "Continue" on any booking or checkout page, pause for five seconds to scan from top to bottom for pre-checked boxes.

*How sure are we?* Large real-world studies find that defaults change individual choices. The outcomes designers really care about, like totals or long-term behavior, don't always follow. The commercial examples rest on fewer studies than the pension evidence.

## Make Me Choose
<!-- CHO-03 -->

A prompt blocks the screen: "Would you like to receive our promotional offers? [Yes] [No]." Neither button is pre-selected, and you cannot proceed until you pick one. It feels mildly annoying—and in the right setting, it works for you.

Rather than pre-selecting an answer, some forms stop the flow and require an explicit choice before you move on. Putting things off disappears as an option, so people who privately meant to act finally do. *Researchers call this active choice*.

Gabriel Carroll and his colleagues studied a company that required new hires to make an explicit decision about joining its retirement plan within thirty days, comparing it with the usual opt-in setup where doing nothing meant staying out.[^ch11-12] Requiring a decision raised initial enrollment by 28 percentage points, giving employees at three months the savings rates they would otherwise have reached only after 30 months.[^ch11-12] Their model offers a clear rule of thumb: active choice works best when people procrastinate heavily and have genuinely different needs, while a sensible default does better when people lack the knowledge to choose well, as with financial novices.[^ch11-12]

Health and civic choices show the same lift. In a large field experiment on blood donation, requiring people to actively check yes or no substantially increased actual donations among those who hadn't previously made up their minds.[^ch11-13] Punam Anand Keller and colleagues introduced "enhanced active choice," which requires a decision while highlighting what you lose by picking the option the designer doesn't prefer, proposing it for settings where automatic enrollment is impractical or heavy-handed.[^ch11-14] Mandatory yes/no prompts now appear on license-renewal donor screens, sign-up forms, and cookie banners with equal "Accept" and "Reject" buttons.

**How to use this in daily life**

When you keep putting a decision off, set a deadline for the *verdict* itself: "By Friday at 5 p.m. I will decide, yes or no, whether to raise my retirement contribution." In a household or team meeting, trade "Does anyone want to…?" for asking each person directly for a yes or a no—the same move that lifted retirement enrollment by 28 percentage points and mobilized undecided blood donors.[^ch11-12][^ch11-13]

Match the approach to the person's expertise, as Carroll's model warns.[^ch11-12] Handing a relative twenty complicated fund choices and demanding an answer by Friday only creates stress; set them up with a sensible recommendation and talk it through. And when a mandatory yes/no prompt irritates you, recognize that annoyance as the friction of being knocked off autopilot.

**Keeping it from clouding your judgment**

Use these practical habits (with one tested card-replacement finding below) to stay in control:

- **Separate "decide now" from "say yes."** A mandatory prompt demands *an* answer. When you aren't sure you want an add-on, "No" is the cleanest choice.
- **Translate loaded button wording.** Because "enhanced active choice" spells out what you lose by declining the designer's preferred option,[^ch11-14] restate both buttons in plain, neutral English before clicking.
- **Verify that both buttons carry equal weight.** A genuine active choice makes "Yes" and "No" equally easy to click. When "No" is pale gray or buried behind "More options," it is a default in disguise.
- **Use forced interruptions to clean house.** Payment-card data show cancellations spiking whenever expiring cards force an active renewal—and passive inattention pads subscription revenues by 14% to over 200% (see Chapter 17).[^ch11-x4]

**How companies and governments use it**

Active choice steers with a noticeably lighter hand than a default: rather than picking an outcome for you, it simply insists that you get off the fence and decide.

- **Retirement plans and blood drives.** The corporate pension study and the blood-donation field trial provide the best real-world evidence.[^ch11-12][^ch11-13] Organ-donor prompts at driver's-license renewal apply the same logic.
- **Why subscription sellers avoid it.** Across ten subscription services, consumer inattention lifted seller revenues by 14% to more than 200%, with forced card replacements triggering waves of delayed cancellations (see Chapter 17).[^ch11-x4]
- **Replacing banned pre-ticked boxes.** Where pre-checked boxes for paid extras are illegal—as in the EU, where any extra payment requires express consent[^ch11-x2]—airlines and booking sites often switch to a mandatory yes-or-no insurance prompt.
- **Online privacy consent.** EU law requires consent to data tracking to be "freely given, specific, informed and unambiguous" via "clear affirmative action."[^ch11-x3] That standard sits behind cookie banners, while regulators and courts police designs that make rejecting harder than accepting.

**Try this:** whenever a pop-up forces a choice with guilt-laden text ("No thanks, I'll risk traveling unprotected"), translate the button in your head as "Keep my $30" before you click.

*How sure are we?* Studies show this works well, especially for savings and health decisions where people tend to procrastinate. It has not been tested much in everyday shopping.

From who makes the choice, we move to something even more ordinary: how much effort the choice takes.

## The Hassle Factor
<!-- CHO-04 -->

A $40 rebate form sits on your kitchen counter. Claiming the money requires a printed receipt, a cardboard barcode sliced off the box, an envelope, and a stamp. Three weeks later, the form is still on the counter.

Friction is the time, physical effort, and paperwork required to get something done. Even when the reward is large, a small dose of administrative hassle makes people stall or quit; remove the hassle and follow-through jumps. *Researchers call this friction*, or hassle costs.

Eric Bettinger and his colleagues made the case with low-income families getting tax help at H&R Block.[^ch11-15] Researchers randomly offered some families immediate hands-on help completing the federal student-aid form (FAFSA) using their tax data alongside estimated aid figures, while another group received only the aid information.[^ch11-15] Hands-on form help substantially boosted aid applications and actual college attendance: high-school seniors whose parents got the form help were 8 percentage points more likely to complete two years of college, rising from 28% to 36%.[^ch11-15] Families given information alone saw no gain at all.[^ch11-15] The barrier was the form, not a lack of motivation.

Subsequent trials confirmed the pattern. In a field experiment with 30,000 people eligible for food aid (SNAP), 6% of an uncontacted group enrolled within nine months, compared with 11% of those sent information and 18% of those also offered hands-on application help.[^ch11-16] Friction also changes *who* gets through. When local Social Security offices closed, disability benefit receipt nearby fell by a persistent 16 percent—mainly through congestion at neighboring offices—hitting applicants with moderately severe conditions and less education hardest.[^ch11-17]

In online retail, friction is dialed down on the way in and dialed up on the way out. Across two large experiments, Jamie Luguri and Lior Strahilevitz showed that "dark patterns"—interface designs that confuse or pressure users—more than doubled sign-ups for a dubious paid service in their mild form and nearly quadrupled them in their aggressive form, with making "No" harder to click ranking among the most effective tactics.[^ch11-18] A broad meta-analysis likewise found that interventions altering how much effort an action takes worked better than those targeting internal motivation, though the authors noted that publication bias may have inflated the numbers.[^ch11-19] One-click ordering and guest checkouts grease the slide in; mail-in rebates and in-person gym cancellations block the exit.

**How to use this in daily life**

Because friction works without daily willpower, re-engineer the small hassles at home. Add twenty seconds of friction to habits you want to curb—delete the saved card from the shopping app you overuse and put cookies in a tin on a high cupboard shelf—and strip friction off the habits you want to keep by laying out your running shoes the night before. When someone you care about is stuck on an important form, take the student-aid study literally:[^ch11-15] sit down at the table and fill it out with them.

Keep two warnings in mind. First, one-click ease speeds up impulse regrets just as fast as useful purchases. Second, if you run a program or business, remember how the benefits-office closures screened out qualified people with less education and real health needs:[^ch11-17] adding hurdles to deter the wrong people usually costs you the right ones too.

**Keeping it from clouding your judgment**

Keep these practical habits in mind (including one tested finding on application help):

- **Separate a hard choice from an annoying form.** When a task sits untouched on your counter, ask whether you are truly undecided or just avoiding twenty minutes of paperwork.
- **Get hands-on help instead of another brochure.** In the food-aid trial, enrollment climbed from 11% with information alone to 18% when people got application help.[^ch11-16] A tax preparer, navigator, or patient friend beats another leaflet.
- **Put friction back into fast checkouts.** Delete saved card numbers from stores where you browse when bored. Walking across the room for your wallet gives you thirty seconds to reconsider.
- **Measure the way in against the way out.** When joining takes one tap and leaving takes a phone call, that gap is a deliberate design choice—explored next in "Sludge."

**How companies and governments use it**

- **Frictionless buying.** Saved cards, stored addresses, guest checkout, and one-click reordering cut every pause between wanting and paying.
- **Friction at the exit.** Making "No" tedious to click was one of the strongest dark-pattern tactics in consumer experiments.[^ch11-18]
- **Public-sector barriers and fixes.** Closing local disability offices cut benefit receipt by 16% through congestion at neighboring offices,[^ch11-17] whereas giving people hands-on application help lifted student-aid and food-aid uptake.[^ch11-15][^ch11-16]
- **Pre-filled tax returns.** Tax agencies that pre-populate returns with information they already hold remove paperwork directly.
- **Real barrier removal versus light nudges.** Across the trials run by two government nudge units, light wording nudges moved behavior by just 1.4 percentage points on average;[^ch11-7] removing a real paperwork hurdle delivers far larger gains.

**Try this:** delete your saved credit card from your two favorite online stores today so every unplanned purchase requires fetching your wallet.

*How sure are we?* Research consistently shows, in large real-world studies, that small hassles have large effects.

## Sludge
<!-- CHO-05 -->

You joined the streaming service in thirty seconds on your phone. Leaving requires a phone call during weekday business hours to a number buried three menus deep.

Sludge is excessive or unjustified friction: labyrinthine forms, hold queues, dense jargon, and confusing websites that make it harder to claim what you are owed or cancel what you no longer want. Some sludge is accidental, like a neglected municipal site with outdated instructions; in commerce, it is often built to wear you down. Economists Sina Shahab and Leonhard Lades link it directly to transaction costs—the hassle and time costs of an exchange beyond its price.[^ch11-20]

Luguri and Strahilevitz's dark-pattern experiments show how commercial sludge operates.[^ch11-18] Representative samples of American consumers were shown an offer for a dubious paid service using either a clean screen, mild dark patterns, or aggressive ones—including obstruction, which makes declining harder. Mild dark patterns more than doubled sign-ups, and aggressive ones nearly quadrupled them; obstruction, hidden information, and trick questions were among the strongest tactics, with less-educated participants more vulnerable to the mild versions.[^ch11-18] Once dark patterns were used, the actual price of the service barely affected sign-ups—though aggressive tactics sparked a sharp consumer backlash that mild ones avoided.[^ch11-18]

Pooling 184 field experiments with over two million participants, a meta-analysis found that sludge (adding friction) and nudges (removing it) had similar effect sizes, with the authors again noting possible publication bias.[^ch11-19] The disability-office closures illustrate public-sector sludge screening out eligible applicants through congestion at neighboring offices.[^ch11-17] And in a survey on who feels most vulnerable to sludge, respondents pointed to outdated websites with broken links, unfriendly staff, jargon-heavy documents, and confusing navigation, with people experiencing poor mental health reporting significantly higher vulnerability.[^ch11-21] Sludge hits hardest those with the least time and energy to spare. Luguri and Strahilevitz argue that many such commercial designs already breach US laws against unfair and deceptive practices.[^ch11-18]

**How to use this in daily life**

Run a quarterly sludge audit on your own recurring bills: list your subscriptions, memberships, and auto-renewals, and find the cancellation path today while you are calm. If you run a club, small business, or team process, walk through your own sign-up, refund, and cancellation steps on a phone. Keep in mind that protective friction—like a confirmation screen before a large bank transfer or a cooling-off period on a contract—serves the user. Sludge is unjustified friction, and as the consumer backlash against aggressive dark patterns showed,[^ch11-18] trapping customers on the way out damages trust.

That weariness you feel on page three of a cancellation flow is the design doing exactly what it was built to do.

**Keeping it from clouding your judgment**

Use these practical safeguards (starting with a tested finding on dark-pattern awareness):

- **Learn the names of the main traps.** In an online experiment with 589 people inspecting mobile apps, most failed to spot dark patterns on their own, yet did significantly better once briefed on how they work.[^ch11-x8] Watch specifically for obstruction, hidden fees, and trick questions.[^ch11-18]
- **Read every opt-out line twice.** Double negatives ("Uncheck to not decline") are built to trip fast readers. Slow down on the exact screen that wants you to rush.
- **Evaluate the price as if saying no took one click.** Because dark patterns made shoppers largely insensitive to price in the experiments,[^ch11-18] ask whether you would pay that fee on a clean page.
- **Put a 30-minute "cancel block" on your calendar.** Schedule a specific half-hour to make the cancellation call so you aren't fighting a retention script between errands.

**How companies and governments use it**

- **Turnkey dark-pattern widgets.** A crawl of roughly 53,000 product pages across 11,000 shopping websites found 1,818 dark-pattern instances and 22 third-party vendors selling dark patterns as a ready-made service.[^ch11-x5] An audit of 240 popular mobile apps found that 95% contained at least one.[^ch11-x8]
- **Cancellation mazes.** A cross-country audit of subscription flows documented deliberate exit barriers—forcing phone calls or typing out statements—alongside sign-ups that obscured recurring charges.[^ch11-x6] See "The Subscription You Forgot" in Chapter 17.
- **Public-sector sludge.** Government services generate sludge through office closures and congestion[^ch11-17] alongside broken links, dense jargon, and unhelpful staff that hit people with poor mental health hardest.[^ch11-21]
- **Regulatory battles.** In the US, the Federal Trade Commission's 2024 "click-to-cancel" rule was struck down by a federal appeals court in July 2025 before most provisions took effect; the FTC restored its older rule and opened a new rulemaking in March 2026.[^ch11-x7] Legal scholars argue many dark patterns already violate existing laws against unfair and deceptive acts.[^ch11-18]

**Try this:** before starting any subscription or free trial, search the company's name plus "cancel" in a browser tab to see how hard leaving will be.

*How sure are we?* Studies show clearly that adding hassle reduces follow-through, especially when the hassle sits on the way out. Field data from everyday commerce are still thin.

## Keep It Simple
<!-- CHO-10 -->

An official letter arrives about money you might be owed. It runs four dense pages, opens with a twelve-digit reference code, and mentions "eligibility criteria" twice before ever naming the dollar amount. You set it on the counter for the weekend—and never open it again.

Simplification means making forms and notices effortless to grasp: shorter, plainer, with the dollar amount and action step in the first two lines. It is the friendly opposite of sludge. *Researchers call this simplification*.

Saurabh Bhargava and Dayanand Manoli ran the classic test with the US Internal Revenue Service, sending experimental follow-up notices to 35,050 tax filers who had left money on the table by failing to claim the Earned Income Tax Credit despite an earlier notice.[^ch11-37] Receiving a follow-up mailing, receiving a simplified one that stripped out dense worksheet clutter, and receiving one that displayed the dollar benefit prominently at the top each drove substantial new claiming.[^ch11-37] By contrast, letters trying to reduce social stigma, downplay application costs, or calm audit fears failed to help.[^ch11-37] Confusion and low awareness, not shame, were keeping people from their money.[^ch11-37]

Larger rollouts, however, expose clear limits. Across two field experiments with 265,570 California students, Elizabeth Linos and colleagues found that simpler letters raised initial scholarship registrations by 9% (and belonging messages raised them by 11%), yet neither changed whether students actually received a scholarship; in a companion test, a simplified letter that placed net college cost comparisons side by side raised enrollment at the lowest-cost campus by 10.4%.[^ch11-38] And across six large preregistered experiments (trials whose analysis plans were registered in advance) reaching one million low-income households, varying the wording, visual design, messenger, and delivery of letters produced no detectable effect on whether households outside the normal tax-filing system claimed the credit.[^ch11-39] A clearer letter cannot reach families blocked from filing taxes in the first place. A systematic review of benefit take-up studies confirmed that most report positive effects, with clear information framing and hands-on help standing out.[^ch11-40] One-page insurance summaries and plain-English terms build on this logic.

**How to use this in daily life**

Whenever you write a note or email asking people to act—to your child's school, your landlord, or your team—put the request, the dollar amount, and the deadline in the very first two lines, and keep it to one screen. Just as the IRS letters worked by cutting clutter and headlining the benefit while stigma reassurances fell flat,[^ch11-37] clarity beats pep talks.

Keep the California boundary in view, though. Because simplified letters moved initial registrations without changing final scholarship awards[^ch11-38] and failed across a million non-filing households,[^ch11-39] a clearer letter won't rescue someone who never opens the mail or is stuck on the underlying tax form—offer them the hands-on help from "The Hassle Factor" instead. And when you look at your own pile of unopened mail, recognize that stalling is usually a response to murky writing rather than poor character.

**Keeping it from clouding your judgment**

Apply these practical checks (including one tested finding on cost tables):

- **Circle the three essentials first.** On any dense letter or contract, find the dollar amount, the deadline, and the required action, and write all three across the top of the envelope.
- **Check what the one-page summary left out.** A seller's simple overview helps only if the exclusions, fees, and penalties sit on that page too.
- **Treat murky writing as a warning sign.** If an offer still makes no sense after two careful reads, pause and ask for a one-sentence explanation before signing.
- **Ask for a side-by-side cost table.** Because putting clear cost comparisons on the page lifted enrollment in the lowest-cost college option by 10.4%,[^ch11-38] line up competing providers in a single total-cost column before choosing.

**How companies and governments use it**

Plain-English tax and benefit letters are the staple of government nudge teams, and the evidence shows real gains alongside modest scale-up limits.

- **Tax-credit notices.** The IRS experiment is the clear win: simpler mailings headlining the benefit amount drove substantial new claiming among eligible filers.[^ch11-37]
- **First steps versus final awards.** In California, simpler notices lifted scholarship registrations by 9% without changing final awards, while side-by-side cost tables steered 10.4% more students to the cheapest campus.[^ch11-38]
- **The million-household null result.** Six preregistered trials reaching one million households found no effect of redesigned letters on tax-credit claiming among non-filers.[^ch11-39]
- **The wider nudge reality check.** Academic journal nudges averaged 8.7 percentage points against 1.4 in government nudge-unit trials,[^ch11-7] and a re-analysis of a major nudge meta-analysis adjusting for publication bias reported no reliable evidence for an overall pooled nudge effect.[^ch11-x10] Simplification helps in targeted settings without being a cure-all.
- **In retail.** We found no published trial of a business testing simplification against sales. **Illustration:** An insurer could, for instance, print the annual price, the deductible, and the biggest exclusion in bold across the top three lines of every policy summary. Whether that would shift what shoppers buy remains untested here.

**Try this:** on the next multi-page contract or benefit notice you receive, take a highlighter and mark only the price, the deadline, and the exit fee before reading another word.

*How sure are we?* Studies show that simpler messages reliably get people to take a first step, especially people already in the system. The effect on final outcomes is weaker. The government trials above show how much smaller effects become at scale.

## Bite-Sized Steps
<!-- CHO-11 -->

Glance at this ten-digit string for two seconds: `4915552037`. Now glance at `491-555-2037`. The second sticks immediately because your eyes read three blocks instead of ten loose digits.

Short-term working memory holds only a few separate items at once. We bypass that limit by grouping details into meaningful blocks, or chunks, like reading a phone number in three parts. *Researchers call this chunking*.

Psychologist George Miller put the concept on the map in 1956, reviewing experiments on how many distinct items people can judge and recall in immediate memory.[^ch11-41] While raw immediate memory hits a severe bottleneck, Miller showed, people stretch that capacity by recoding loose details into familiar chunks.[^ch11-41]

His famous title phrase—"the magical number seven, plus or minus two"—turned out to be too generous. In a major 2001 review, Nelson Cowan showed that when people cannot rehearse or lean on prior associations to group items on the fly, working memory holds a central limit of roughly *four* chunks, noting that Miller's seven was partly a figure of speech.[^ch11-42]

What does that mean for online shopping? Less than designers often claim. Splitting checkouts into short numbered screens is common, yet untested in our commercial sources. The closest experimental evidence comes from web surveys: a meta-analysis of 32 randomized trials found that a steady progress bar did *not* significantly reduce how many people quit partway.[^ch11-43] Bars that advanced fast at the start and slowed later reduced drop-offs, bars that started slowly increased them, and when incentives were small, a steady progress bar actually increased quitting.[^ch11-43] Card numbers printed in four blocks of four, recipes split into stages, and product pages trimmed to three headline benefits all lean on that four-chunk ceiling.

**How to use this in daily life**

Because working memory maxes out around four chunks,[^ch11-42] break any dreaded Saturday chore into three or four concrete packets: "do my taxes" becomes "pull last year's return," "download this year's bank statements," and "fill in the income screen at 2 p.m." When giving instructions to a child or colleague, cap the list at three or four steps.

Keep the progress-bar catch in mind when designing tasks for others:[^ch11-43] chopping a long form into screens doesn't automatically curb quitting, and a slow early bar drives people away. Put the quickest wins on screen one, and never disguise a twenty-minute form as "three quick steps." When your own head swims halfway down a long comparison page, take that fog as your four-chunk limit telling you to grab a pen.

**Keeping it from clouding your judgment**

Use these practical safeguards (none of them tested as standalone remedies) when information gets dense:

- **Move comparisons onto paper.** Weighing three phone plans or mortgages across four features means juggling twelve numbers—three times Cowan's four-chunk limit.[^ch11-42] Draw a quick table on a notepad.
- **Ask what got cut to make the "Top 3 Benefits."** When a product page boils forty specs down to three icons, the seller picked the three most flattering chunks. Click the full spec sheet before deciding.
- **Distrust progress bars that leap ahead on page one.** Because fast-starting progress bars reduced quitting in the survey meta-analysis even on long forms,[^ch11-43] judge a sign-up flow by how much real work remains.
- **Compare in small brackets.** Pit three options against each other, pick the winner, and compare it with the next two rather than keeping ten tabs open.

**How companies and governments use it**

In business, chunking is a design convention rather than a tested sales lever, and we found no published studies in our sources testing checkout chunking directly.

- **Everyday interface conventions.** Card numbers in groups of four, checkouts split into numbered steps, and feature lists trimmed to three bullets all respect the four-chunk memory limit,[^ch11-42] though none has been tested in commerce in our sources.
- **What survey progress bars show.** Across 32 online survey experiments, a steady progress indicator failed to help; whether a bar reduced quitting depended on whether it moved fast at the start.[^ch11-43]
- **Illustration:** A government benefits portal could, for instance, split a long application into four short pages, each asking for one document type, with the easiest questions first. Whether that would raise completion has not been tested in the studies here.
- **Link to comparison tables.** The four-chunk memory limit and what it means for product grids are covered in "The Magical Number Four" in Chapter 5.

**Try this:** whenever you compare more than three quotes or plans, draw a three-column grid on paper and write down only the annual cost, contract length, and cancellation fee.

*How sure are we?* Studies show this solidly in memory research. Claims about how it should shape checkout design are untested.

Effort decides whether we finish a choice; what catches our eye decides which option we reach for.

## Out of Sight, Out of Budget
<!-- CHO-06 -->

In most US stores, the price on the shelf tag isn't the price you pay at the door: sales tax gets added only at the register. Everybody knows the tax exists, yet almost nobody does the percentage math while reaching for the shelf.

Salience is how sharply a cost or feature stands out at the moment of choice. Shoppers place heavy weight on costs visible right on the tag and underweigh costs that are hidden, tacked on at the register, or deducted silently in the background. *Researchers call this salience*, or price salience. In the economic theory of Pedro Bordalo, Nicola Gennaioli, and Andrei Shleifer, an attribute grabs attention when it stands out sharply against the competing options on offer, leading shoppers to overweight that feature and neglect the quiet ones.[^ch11-23]

Raj Chetty, Adam Looney, and Kory Kroft ran the classic field experiment inside a grocery store, adding tags to 750 products showing the price *including* sales tax alongside the regular pretax price.[^ch11-22] The tax itself didn't change by a cent, yet making it visible on the shelf cut demand for those products by roughly 8 percent.[^ch11-22] Analyzing decades of state alcohol sales, they also showed that excise-tax hikes built directly into shelf prices reduced drinking significantly more than equal sales-tax hikes added at the register.[^ch11-22]

Online and on the road, hidden fees distort choices just as strongly. In an experiment with 2,998 online shoppers, Dmitry Taubinsky and Alex Rees-Jones found that people reacted to hidden sales taxes as if they were only 25% of their true size, with wide individual variation—and tripling the tax rate nearly doubled the attention shoppers paid to it, showing that big costs wake us up while small ones slip past.[^ch11-25] On the ticket site StubHub, a large field experiment found that showing mandatory fees upfront on the search page reduced both how many tickets people bought and how expensive they were, whereas hiding fees until the end (drip pricing) made people spend more.[^ch11-24] And when US highways switched from cash tollbooths to electronic transponders, drivers became less aware of toll prices and tolls ended up 20 to 40 percent higher than they would otherwise have been.[^ch11-26] Register taxes, last-screen hotel "resort fees," and automatic toll tags all rely on low salience.

**How to use this in daily life**

Make the costs you want to curb impossible to miss. Because taxes built into shelf prices cut buying where register taxes were ignored,[^ch11-22] add up your monthly subscriptions or takeout runs and write the single *yearly* total where you will see it on payday. And because Taubinsky and Rees-Jones found that tripling a tax rate nearly doubled attention while small percentages were discounted by three-quarters,[^ch11-25] combining twelve small monthly charges into one annual figure wakes up your internal budget filter.

Whenever a headline ticket or hotel price looks thrillingly low, treat that number as a cue to ask what was left off the tag.

**Keeping it from clouding your judgment**

Keep these practical habits in mind when prices are split across screens:

- **Click to the final payment screen before comparing.** Take two competing sites all the way to the final checkout page so taxes, shipping, and booking fees are visible side by side.
- **Multiply monthly fees by twelve.** A $9.99 monthly charge looks trivial; $120 a year looks like real money.
- **Check the quiet rows when one spec is in lights.** Because salience theory shows that one dramatic feature pulls focus away from everything else,[^ch11-23] compare products on the unadvertised dimensions too.
- **Audit your silent auto-pays once a quarter.** Because electronic tolls climbed 20 to 40 percent faster once drivers stopped handing over cash,[^ch11-26] inspect your toll, transit, and subscription statements every three months.

**How companies and governments use it**

- **Drip pricing.** On StubHub, showing fees upfront cut both ticket volume and price tiers purchased;[^ch11-24] holding fees until the last screen sells more. See "Drip Pricing" and "Hidden Add-On Prices" in Chapter 6.
- **Spotlighting the winning feature.** Salience theory explains why sellers trumpet the one attribute where their product beats rivals while leaving secondary costs in fine print.[^ch11-23]
- **Electronic highway tolls.** Switching from cash booths to automated transponders dulled driver sensitivity and allowed tolls to rise 20 to 40 percent higher.[^ch11-26]
- **Visible public-health taxes.** The alcohol finding runs the other way: when a tax is meant to curb consumption, building it into the posted shelf price works far better than adding it at the register.[^ch11-22]
- **Regulatory crackdowns.** In the US, a Federal Trade Commission rule in force since May 12, 2025 requires live-event ticket and short-term lodging sellers to display the total price, including mandatory fees, upfront. In the UK, the Digital Markets, Competition and Consumers Act 2024 makes the total price, including mandatory fees, taxes, and charges, required upfront material information whenever a business invites a purchase.[^ch11-x9]

**Try this:** before booking any ticket or hotel online, click all the way to the final credit-card screen on two competing sites and compare only the bottom-line total next to "Pay."

*How sure are we?* Large real-world studies consistently find that costs hidden from the posted price get too little weight.

## First on the List
<!-- CHO-07 -->

Search for a hotel in a major city and the booking site returns 300 listings. Most travelers inspect only the first four or five boxes near the top of page one and never scroll to the bottom.

When options arrive in a vertical list, the ones at the start—and sometimes at the very end—get chosen far more often. Scanning down a list takes effort, so we inspect the top first and stop as soon as we find a plausible fit. *Researchers call these position effects*, or ranking effects.

Eran Dayan and Maya Bar-Hillel demonstrated the pattern on restaurant menus, first in the lab and then inside a real Tel Aviv café.[^ch11-29] Moving the exact same dishes and drinks to the top or bottom slots of their menu category made them up to twice as popular as when those identical items sat buried in the middle of the section.[^ch11-29]

Online, a field experiment separated *looking* from *booking*. Analyzing Expedia searches where hotel rankings were experimentally randomized, Raluca Ursu showed that rankings strongly determined which hotels shoppers clicked on to inspect.[^ch11-27] Once a shopper had opened and examined a hotel, however, its rank on the search page had no direct effect on whether they booked it.[^ch11-27] The average search-friction value of a higher position was $1.92—lower than earlier observational estimates that couldn't separate a hotel's underlying appeal from its rank.[^ch11-27] Top placement buys attention, not automatic sales.

Position effects bite hardest when people know the least. On California election ballots, where candidate order rotates across districts, the first-listed candidate received a small, consistent vote boost that grew larger in low-profile races, high-turnout years, and wide-margin contests.[^ch11-28] Smart ordering can also help consumers: in health-insurance marketplace experiments, listing plans from best to worst fit for the customer alongside clear category groupings improved plan choices—whereas grouping plans when the best options were *not* at the top discouraged further searching and hurt choices.[^ch11-30] A systematic review of food-placement studies similarly found that changing food order or proximity shifts choices, while calling for higher-quality studies on actual consumption.[^ch11-31] Paid "Sponsored" top results, lead tiles on streaming rows, and high-margin dishes parked at the top of a menu box all cash in on position one.

**How to use this in daily life**

Whenever you control the order of a list, put the best option in slot one: place vegetables at the top of the dinner menu, put the most important decision at the top of the meeting agenda, and list the most affordable venue first when emailing options to a friend on a budget. As the health-insurance experiments showed, ranking options from best to worst fit genuinely helps people choose well—provided your ranking is right, because putting poor matches at the top of a grouped list made people stop searching too soon.[^ch11-30] Remember California's ballot results, too:[^ch11-28] list order steers people most heavily when they are unfamiliar with the options.

In your own online browsing, notice how early your thumb stops scrolling.

**Keeping it from clouding your judgment**

Use these practical habits to keep list order from choosing for you:

- **Re-sort the list by your own priority immediately.** Switch the dropdown from "Featured" or "Recommended" to price, customer rating, or distance before inspecting the first tile.
- **Check why item one sits at the top.** Look for the "Sponsored" label indicating the merchant bought the slot.
- **Open three options from the middle of the page.** Because Ursu's Expedia study showed rank works by deciding which listings you *examine* rather than which examined listing you book,[^ch11-27] deliberately click a few mid-page contenders.
- **Read up ahead of time in unfamiliar territory.** Because ballot-order effects peak in low-profile races where names are unfamiliar,[^ch11-28] five minutes of homework blunts the pull of slot one.

**How companies and governments use it**

- **Selling the top search slot.** Search engines and retail portals auction top-of-page placements; the randomized Expedia study valued a higher position at $1.92 in attention value rather than a guaranteed sale.[^ch11-27]
- **Restaurant menus.** In a real restaurant, dishes at the very top or bottom of a menu box were up to twice as popular as when parked in the middle.[^ch11-29]
- **Election ballots.** Because first position on California ballots gave candidates a reliable boost—especially in down-ballot offices[^ch11-28]—many jurisdictions rotate candidate order across precincts.
- **Consumer-friendly insurance portals.** Ordering health-insurance plans by expected customer fit improved choices when the ranking algorithm put the truly best plans on top.[^ch11-30]
- **Sponsored-ranking disclosures.** Consumer rules across major markets require paid top placements to carry clear "Sponsored" or "Ad" labels so shoppers don't mistake bought rank for neutral advice.

**Try this:** the instant any shopping or travel search page loads, click the "Sort by" dropdown and switch it from "Featured" to price or rating before looking at result number one.

*How sure are we?* Large real-world studies find that position shifts attention and choice. Once you've actually looked at an option, its rank may matter little.

## First and Last Impressions
<!-- CHO-08 -->

At a wine tasting, the host pours five glasses one after another. When the fifth glass is empty, which ones stand out in your head? Almost always the first glass—and often the final one still on your palate. The three in the middle blur together.

When we experience options sequentially over time, we remember—and often prefer—the opening item and the closing item, while the middle gets lost. *Researchers call this the serial position effect*: the advantage for the start is *primacy*, and the advantage for the end is *recency*.

Psychologist Bennet Murdock mapped the curve precisely in 1962 by testing free recall of word lists and plotting recall probability by list position.[^ch11-32] Memory was strong for the first 3 or 4 words, dropped to a low flat plateau across the middle, and rose steeply over the final 8 words.[^ch11-32]

Antonia Mantonakis and her colleagues showed that this memory curve carries over into consumer preference.[^ch11-33] Participants tasted sequences of wine glasses (secretly poured from the exact same bottle!) and picked a favorite: overall, the very first glass tasted enjoyed a large primacy advantage.[^ch11-33] Among participants with high wine knowledge tasting longer flights, however, the pattern flipped into a recency effect, favoring the final glasses instead.[^ch11-33] Which end wins depends on sequence length and the judge's expertise. In retail marketing, advice to put the key benefit at the start and end of an ad or product carousel is widespread, though untested in our commercial sources.

**How to use this in daily life**

Whenever you judge options in sequence—interviewing job candidates, touring apartments, or reviewing contractor bids—write a quick 1-to-10 score immediately after each one, before the next contender arrives. Because Murdock's recall curve shows how easily the middle gets erased[^ch11-32] and Mantonakis's wine trial shows that sequence length and expertise can flip the advantage from first to last,[^ch11-33] there is no single "best slot" you can correct for mentally. Real-time notes make the order matter less.

When presenting an honest pitch yourself, putting your main takeaway at the opening and echoing it at the close matches how memory works, even if untested in retail sales. And when you feel certain the first house or candidate you saw was the best, ask whether it was simply first.

**Keeping it from clouding your judgment**

Try these practical habits whenever you evaluate options one after another:

- **Score each option before seeing the next.** A number and five words written on the spot beat a memory blurred by everything that followed.
- **Re-inspect the middle contenders.** Because middle slots sit in the flat trough of Murdock's recall curve,[^ch11-32] review options two and three deliberately before deciding.
- **Re-test finalists in reverse order.** Taste or view your top two picks in the opposite sequence; if your favorite flips, order was doing the choosing.
- **Put the closing pitch in writing.** Because recency makes a salesperson's final offer ring loudest, write its numbers down beside the earlier options.

**How companies and governments use it**

Our sources contain no published field study of a business systematically manipulating serial position to lift sales; the empirical record comes from memory laboratories and controlled tasting trials.

- **Ad copy and carousels.** Copywriting advice to place key benefits at the start and end of an ad or swipe carousel is common, though untested in our sources.
- **Tasting and demo slots.** In pitch competitions, demos, and tastings, slot order matters: in the wine experiment, identical wine poured first had a large advantage in final choice.[^ch11-33]
- **Illustration:** A wine bar could, for instance, pour its highest-margin wine first in a tasting flight so primacy helps it become the bottle customers buy. We know of no study testing whether businesses do this.
- **Public consultations.** Ballot order on printed lists is covered in "First on the List." **Illustration:** A municipal council reading options aloud at public hearings could, for instance, rotate their order across meetings so no option always goes first or last.

**Try this:** whenever you view apartments, interview candidates, or sample options in sequence, jot a 1-to-10 score and three words on your phone within sixty seconds of finishing each one.

*How sure are we?* Studies show this very clearly in memory research, especially for lists. In shopping, the evidence is much thinner.

## Divide and Steer
<!-- CHO-09 -->

A bakery offers a "build your own box of six" across a counter divided into croissants, muffins, and tarts. You walk out with two of each. Had the counter been split into two bins of croissants (plain and almond) and one combined bin of "muffins & tarts," you would very likely have walked out with four croissants.

People feel a strong pull to spread their choices evenly across whatever categories sit in front of them—so regrouping the exact same options changes what people pick, even when the grouping is arbitrary. *Researchers call this partition dependence*.

Craig Fox, Rebecca Ratner, and Daniel Lieb demonstrated this across six studies in which people divided donations among charities, scheduled enjoyable activities across future periods, or picked items from a menu while researchers redrew the category groupings.[^ch11-34] Across all three decisions, choices shifted toward an even split across the visible headings, with the bias weaker among people who had stronger prior preferences or deeper experience.[^ch11-34] The authors trace it to naive diversification: our simplest rule of thumb for variety is handing every bucket a share.[^ch11-34]

In retirement plans, that shortcut can reshape a portfolio. Shlomo Benartzi and Richard Thaler showed that many savers divide contributions roughly evenly across the funds on their plan's menu—so the share they put into stocks depends heavily on how many stock versus bond funds the employer lists.[^ch11-35] The menu silently steers the risk mix.[^ch11-35]

Warning people that the brackets are arbitrary doesn't erase the effect. Across two experiments on dividing university financial aid among income brackets, partition dependence persisted even when participants saw both possible groupings side by side on the same screen.[^ch11-36] Thoughtful grouping can help, too: in the health-insurance marketplace studies, grouping plans into tiers helped people focus on the best options when the best plans sat at the top—though grouping discouraged further searching and hurt choices when the best plans sat lower down.[^ch11-30] Pick-and-mix displays, pension menus, and budgeting apps with preset categories all steer choices by where they draw the lines.

**How to use this in daily life**

Draw the category lines in your own household to favor your real priorities. Because people spread choices across the visible headings,[^ch11-34] set three separate vegetable dishes on the dinner table alongside one dessert. In your monthly budget, split savings into three named lines—"Emergency Fund," "Summer Trip," and "Next Car"—while lumping splurges into a single "Fun Money" line so each savings bucket claims a share.

Keep two limits in mind: the pull is weaker for people with strong prior preferences or experience,[^ch11-34] and as the side-by-side financial-aid trials proved,[^ch11-36] simply knowing a grouping is arbitrary won't stop it—you have to physically redraw the buckets yourself. Next time you grab "one from each section," notice the dividers doing the choosing.

**Keeping it from clouding your judgment**

Use these practical habits to keep category lines from steering your budget:

- **Fix your overall split before looking at the menu.** Decide what percentage you want in stocks—or how many dark chocolates you want in the box—before inspecting the seller's brackets.
- **Count how many buckets each side gets.** A pension menu listing eight stock funds and two bond funds is a shelf layout, not advice to hold 80% in stocks.
- **Rewrite the options under your own headings.** Because seeing both groupings side by side didn't stop partition dependence in the aid experiments,[^ch11-36] jot the raw options onto paper under two or three categories of your own.
- **Look inside lower category boxes.** Remember the insurance study warning: category groupings can lull you into picking from the top box without checking better options below.[^ch11-30]

**How companies and governments use it**

- **Retirement-plan menus.** While Benartzi and Thaler showed plan menus can shape savers' stock allocation,[^ch11-35] a larger study of over half a million 401(k) savers by Gur Huberman and Wei Jiang qualified the picture: people spread money evenly across the funds they *use*, yet typically pick only three or four funds regardless of menu size, leaving their overall stock share much less sensitive to large menus.[^ch11-x12] See "The Variety Trap" in Chapter 1.
- **Insurance comparison sites.** Grouping plans by tier helped shoppers focus on the best plans when those were listed first, and hurt when they weren't.[^ch11-30]
- **Public and charity budgets.** The financial-aid experiments involved dividing money across income brackets,[^ch11-36] showing how splitting a program into multiple budget headings can win it a larger share of funds.
- **Illustration:** A candy shop could, for instance, divide its pick-and-mix counter into six bins of cheap gummies and two bins of expensive chocolates so shoppers filling a bag "evenly" take mostly gummies. We know of no study testing whether shops do this.

**Try this:** before allocating money across a retirement menu or budget tool, write your target percentage split on a blank slip of paper first and pick funds to match your percentages.

*How sure are we?* Studies consistently find this in experiments, especially among people without strong preferences. Real-world evidence comes mostly from retirement plans and insurance menus.

## Within Arm's Reach
<!-- CHO-18 -->

You are waiting in the supermarket checkout lane. Six inches from your elbow, racked at the exact height of your hand and a child's eyes, sit rows of chocolate bars. You didn't walk into the store for chocolate.

People take noticeably more of what sits within easy reach and in plentiful supply. Stretching ten inches further or walking one aisle over imposes a tiny physical cost, while whatever sits right in front of us grabs our eye first. *Researchers call these availability and proximity effects*.

Paul Rozin and his colleagues tested how sensitive we are to ten inches of reach at an adult cafeteria with a pay-by-weight salad bar.[^ch11-64] Making individual foods slightly harder to reach—moving them about 10 inches further back—or swapping the serving spoon for tongs modestly and reliably cut how much people took, by 8% to 16%.[^ch11-64]

A larger test reshaped whole supermarkets. In a matched pilot trial, stores moved fruit and vegetables to the front entrance and removed candy and chocolates from checkouts and aisle ends.[^ch11-65] Store fruit and vegetable sales climbed by roughly 9,820 extra portions per store per week at six months, and store confectionery sales fell at three months.[^ch11-65] Tracking regular customers' full household shopping, however, exposed an important catch: while the remodeled stores sold less confectionery, tracked households' total confectionery buying did not significantly drop.[^ch11-65] A systematic review reached a similar caution: changing food position or proximity influences immediate picks, yet high-quality trials measuring what people actually eat overall—and whether they make up for it later—are still lacking.[^ch11-31] Checkout candy racks, end-cap displays, cafeteria fruit bowls by the register, and "Frequently Bought Together" items parked right beside the online buy button all work on arm's-reach proximity.

**How to use this in daily life**

Re-arrange your kitchen counter tonight. Because moving food 10 inches back or swapping a spoon for tongs cut intake by 8% to 16% at Rozin's salad bar,[^ch11-64] put a bowl of washed fruit at the front of the counter and store cookies in an opaque tin at the back of a high cupboard. Keep a water pitcher on the table and move desk snacks to another room.

Remember the supermarket trial's household finding, though:[^ch11-65] store checkout candy sales fell, yet tracked households bought just as much candy overall. Putting treats on a high shelf at home works best when you also bring fewer of them through the front door. And whenever you leave a shop holding something you didn't come in for, recognize the floor layout at work.

**Keeping it from clouding your judgment**

Keep these practical habits in play whenever you walk through a store layout:

- **Shop with a written list.** Treat any unplanned end-cap or checkout item as something to put back unless you would have walked across the store to find it.
- **Look above and below eye level.** Arm's reach and eye height are where high-margin items sit, not necessarily where the best value lives.
- **Slow down in the three impulse zones.** Checkout lanes, aisle ends, and the space right beside an online "Buy" button are engineered for impulse clicks.
- **Measure by the full week, not the single trip.** Skipping checkout candy in one store means little if you grab extra snacks later;[^ch11-65] check your weekly total.

**How companies and governments use it**

- **Checkout lanes and aisle ends.** Grocers pack impulse snacks at registers and aisle ends, while online retailers place "Frequently Bought Together" add-ons right beside the buy button.
- **Healthier store layouts.** Moving produce to the entrance and clearing candy off checkouts lifted store fruit and vegetable sales by nearly 9,820 portions per store per week.[^ch11-65] See also "Shelf Position" in Chapter 5.
- **Assortment share beats shelf height.** In a combined lab and hospital-canteen checkout study, raising the share of healthy snacks on the counter to 75% significantly increased healthy picks, whereas changing which shelf height they sat on made no significant difference.[^ch11-x13]
- **Public-health placement rules.** Policies restricting sugary foods at checkouts and aisle ends are growing; the review evidence stresses tracking what households actually buy and eat overall rather than single-store register sales.[^ch11-31]

**Try this:** tonight, move one snack you want to eat less of into an opaque container on your highest cupboard shelf, and put washed fruit in a bowl at the center of the counter.

*How sure are we?* Studies show that placement shifts what people take, especially in cafeterias and shops. How big the effect is on what people actually eat overall is uncertain.

## Fewer Products, Same Choice
<!-- CHO-60 -->

Your supermarket used to stock fourteen kinds of jam. Last week it trimmed the shelf to nine, spreading the remaining jars across the same three feet of wood. As long as your apricot jam survived, you almost certainly never noticed.

Shoppers don't count the items on a shelf; we check whether our personal favorite is there and whether the section looks full. *Researchers call this assortment perception*, and pruning slow-moving items is known as SKU reduction (a stock-keeping unit, or SKU, is one distinct product and size on a store's list).

Across two studies, Susan Broniarczyk, Wayne Hoyer, and Leigh McAlister tested how shoppers judge a grocery category when items are removed.[^ch11-66] Retailers could make substantial cuts without hurting shoppers' sense of variety or store choice, provided only less-popular items were dropped and the category kept its original shelf space.[^ch11-66] Two quick cues drove perception: whether a favorite item remained available and how much shelf space the category held.[^ch11-66]

When an online grocer later cut items across 94% of its categories, Peter Boatwright and Joseph Nunes analyzed the natural experiment.[^ch11-67] Across 42 categories examined, sales rose by an average of 11%, climbing in more than two-thirds of them, and 75% of tracked households increased their overall spending.[^ch11-67] Shoppers welcomed the removal of near-identical duplicates, while reacting differently when package sizes were cut.[^ch11-67]

A follow-up correction note and a broader statistical re-analysis of that same online grocer's assortment cut by Sharad Borle, Boatwright, Nunes, and colleagues, however, reached the opposite verdict across the whole customer base: the reduction lowered overall store sales, as some customers shopped less often and bought less per trip.[^ch11-68] Cuts that look painless inside a single aisle can still cost a store loyal customers whose favorites disappeared. Discount grocers with compact ranges, supermarkets pruning slow flavors, and streaming platforms trimming back-catalog titles all walk that line.

**How to use this in daily life**

Use Broniarczyk's two variety shortcuts to simplify choices at home without feeling deprived.[^ch11-66] Keep a tight rotation of weeknight meals or pantry staples that includes everyone's favorite, and give a child three clear options rather than the whole cupboard. If you run a small shop, café, or club menu, you can trim slow-moving duplicates safely as long as you keep the favorites and maintain the display space.[^ch11-66]

Weigh both halves of the online-grocer studies before cutting too deep, though: dropping redundant flavor clones lifted sales in the 42 focal aisles,[^ch11-67] yet cutting sizes or pruning so broadly that households lost a staple drove overall shopping frequency and total store revenue down.[^ch11-68] Trim the clones, never the options people genuinely choose between.

**Keeping it from clouding your judgment**

Use these practical checks when a store quietly trims its shelves:

- **Verify your exact item is still on the rack.** A wide, full-looking shelf can still be missing the specific low-sodium or unscented version you came for.
- **Check the unit price when sizes change.** Because shoppers reacted sensitively to size cuts in the online-grocer study,[^ch11-67] check the price per ounce if your usual economy pack disappears.
- **Watch shelf prices after a range cut.** Fewer rival brands on the shelf can mean softer price competition; compare with another store periodically.
- **Welcome a tighter range when it serves you.** Fewer near-duplicates genuinely saves time, as long as your favorite survived and the price stayed fair.

**How companies and governments use it**

- **Keeping shelf width constant during SKU cuts.** Retailers drop slow sellers while spreading top sellers across the same shelf width—the exact setup where shoppers didn't notice the cut.[^ch11-66]
- **When pruning lifts aisle sales.** At the online grocer, cutting redundant items across 42 analyzed categories coincided with an 11% average sales rise.[^ch11-67] Discount supermarkets with compact ranges rely on the same perception shortcut.
- **When pruning hurts customer retention.** Borle's store-wide analysis of that same cut found lower overall sales because some households shopped less often and spent less per order.[^ch11-68]
- **Public food counters.** While governments don't run retail SKU-reduction programs, the hospital-canteen study from the previous entry showed that shifting the snack mix toward 75% healthy items shifted what people bought.[^ch11-x13]
- **Illustration:** A supermarket could, for instance, drop three near-identical strawberry jams while keeping the jam display just as wide so few shoppers notice. Whether that helps or hurts the store depends on whether buyers of the dropped jars switch brands or switch stores.

**Try this:** next time a store aisle looks freshly reorganized, check the price per ounce on your staple item to see whether a cheaper size or value brand was quietly dropped.

*How sure are we?* The evidence is mixed. Shoppers clearly use shortcuts to judge variety, but some studies find that cutting products helps sales and others find it hurts.

So far, an outside designer has been arranging the setting around you. The next four tools turn choice architecture inward so you can help your own future self follow through.

## Just a Reminder
<!-- CHO-12 -->

You meant to move $100 into savings on the first of the month, book the dentist, and cancel your trial subscription before it billed. You didn't skip them because you stopped caring; you skipped them because Tuesday's emails pushed them out of working memory.

A reminder is a prompt arriving near the moment of action that pulls an existing intention back to the top of your attention. *Researchers call these reminders*, or prompts. They work because attention is limited and today's demands crowd out future plans.[^ch11-44]

Dean Karlan and colleagues ran the classic test across three banks, sending monthly reminder messages to clients who had recently opened goal-based savings accounts.[^ch11-44] Reminders raised total savings and increased the share of clients who reached their savings goals.[^ch11-44] Messages mentioning *both* the client's specific goal and a financial reward were especially effective, whereas gain-versus-loss framing made no significant difference and extra late reminders added nothing.[^ch11-44]

At population scale, reminders deliver real, modest gains. In a "megastudy" of 47,306 patients testing 19 different text reminders sent before a primary-care appointment, texts raised flu vaccination by an average of 5%.[^ch11-45] The top message reminded patients twice that a flu shot had been *reserved for them*, outperforming casual, interactive, or surprising texts.[^ch11-45] Similarly, mailing deadline reminder letters to 87,000 households raised health-insurance enrollment by 1.3 percentage points (a 16% relative increase).[^ch11-46] A systematic review of text reminders for routine childhood vaccinations likewise found consistent positive effects with no sign that publication bias was inflating the results.[^ch11-48]

Online shopping tells a different story. In a field experiment with shoppers who had abandoned items in their online carts, plain reminders about the product did not significantly increase purchases; what worked was following up with free shipping or free returns.[^ch11-47] Appointment texts, bill alerts, and "back in stock" pings all vie for the top of your screen.

**How to use this in daily life**

Set your own reminders for the exact minute you can act—8:00 a.m. on payday morning, never "sometime this week." Because the bank savers responded best when the prompt named both the goal and the payoff,[^ch11-44] write "Move $50 -> vacation fund, 3 weeks left" in the calendar alert rather than "Savings." When reminding a relative about a checkup, borrow the winning megastudy line[^ch11-45] and note that their appointment slot is reserved for them.

Skip the extra nagging: in the bank study, extra late reminders added zero savings,[^ch11-44] and in the flu-shot megastudy, plain direct texts beat cute or surprising ones.[^ch11-45] One well-timed prompt beats a stream of noise.

**Keeping it from clouding your judgment**

Use these practical filters (including two tested findings below) when notifications arrive:

- **Ask whose goal the reminder serves.** A calendar alert you set for a renewal serves you; a "Your cart misses you!" ping serves the store.
- **Ignore manufactured urgency.** In the dark-pattern experiments, adding "Must act now!" pressure did not make people more likely to buy.[^ch11-18]
- **Separate the product from the sweetener.** Because abandoned-cart reminders failed to lift sales without free shipping or free returns attached,[^ch11-47] ask whether you want the item or just the shipping perk.
- **Mute retail app notifications.** Turn off shopping pings so the few reminders you set for yourself don't drown in noise.

**How companies and governments use it**

- **Healthcare appointment texts.** Across 47,306 patients, pre-appointment texts raised flu vaccination by 5% on average, and by 11% for the top "reserved for you" script.[^ch11-45]
- **Public insurance deadlines.** Reminder letters to 87,000 households lifted health-insurance sign-ups by 1.3 percentage points (16%), bringing in healthier enrollees across the pool.[^ch11-46]
- **Retail cart retargeting.** In the abandoned-cart field trial, the economic offer (free shipping or returns) rather than the reminder itself drove purchases.[^ch11-47]
- **Modest scale-up size.** A 1 to 2 percentage-point lift matches the 1.4 percentage-point average across government nudge-unit trials:[^ch11-7] reminders are cheap and worthwhile at scale, never a miracle cure.
- **Pre-charge renewal warnings.** Rules on whether free trials must warn you before billing are covered in "The Subscription You Forgot" in Chapter 17.

**Try this:** open your phone settings today, turn off notifications for every shopping app, and set one recurring payday-morning alarm labeled with a specific savings goal.

*How sure are we?* Large real-world studies find that reminders help with savings and health, but the effects are modest, and plain shopping reminders may not work.

## If-Then Planning
<!-- CHO-13 -->

"I'll get a flu shot this fall" regularly fails. "I'll get it Tuesday at 9:00 a.m. on my walk past the clinic" much more often happens.

A specific plan linking a situational cue to an action—"When situation X happens, I will do Y"—makes follow-through far likelier than a general intention. The situation itself becomes the trigger on the day, so you don't have to remember or deliberate from scratch. *Researchers call these implementation intentions*, or if-then plans.

Katherine Milkman and colleagues ran the classic field test at a large firm offering free on-site flu-shot clinics.[^ch11-50] All employees received a reminder mailing listing clinic times; randomly assigned mailings also invited employees to write down either the *date* they planned to get vaccinated, or both the *date and the exact time*. In the control group without a planning prompt, 33.1% got the shot. Writing down just a date raised vaccination by 1.5 percentage points, which was not statistically significant (meaning it could easily have been chance); writing down both a date and a time raised it by a significant 4.2 percentage points.[^ch11-50] Pinning down the hour mattered.

The wider evidence base is massive. A 2025 meta-analysis of 642 tests by Paschal Sheeran, Olivia Listrom, and Peter Gollwitzer confirmed that if-then plans work across many domains, with larger effects when plans took a strict "if-then" form, when people were genuinely motivated, and when they rehearsed the plan.[^ch11-49] At scale, though, simple ownership framing can sometimes rival a planning box: in the 47,306-patient text megastudy from the previous section, the top-performing texts told patients twice that a vaccine dose was "reserved for you," outperforming more elaborate planning prompts.[^ch11-45] Delivery slots picked at checkout, "Book your first class" buttons, and gym hours written onto a calendar all put if-then planning to work.

**How to use this in daily life**

Pin your next goal to an exact moment and rehearse the sentence out loud once, since the 642-test meta-analysis showed that a true "if-then" structure, motivation, and rehearsal each strengthen the effect:[^ch11-49] "When my paycheck lands on Friday morning, I will move $50 to savings." And remember the flu-shot gap between writing down a date alone (a non-significant 1.5 points) and writing down both the date *and the hour* (4.2 points):[^ch11-50] "sometime Tuesday" is too loose to fire automatically.

Keep in mind that an if-then plan simply amplifies follow-through on whatever goal you aim it at, without judging whether the goal itself is wise.

**Keeping it from clouding your judgment**

Try these practical habits (including one tested finding on rehearsal) to keep your plans your own:

- **Build defensive if-then rules against impulse triggers.** Decide your rule before opening a sale: "If a site says 'Only 2 left,' then I close the tab until tomorrow morning."
- **Rehearse your rule once before shopping.** Because rehearsed plans produced stronger effects in the 642-test meta-analysis,[^ch11-49] repeat your spending rule once before walking into the store.
- **Spot sellers planning on your behalf.** "Let's put Thursday at 2 p.m. in your calendar for your second session" uses implementation intentions to lock in the seller's pitch. Make sure you want the offer before picking a slot.
- **Audit the goal before locking in the plan.** Spend a minute verifying that the subscription or routine is actually worth your money before building a schedule around it.

**How companies and governments use it**

- **Workplace vaccination clinics.** Adding a "write down your date and time" prompt to a firm's free clinic mailing raised employee flu shots by 4.2 percentage points.[^ch11-50]
- **Planning prompts versus "reserved for you" texts.** In the 47,306-patient hospital megastudy, simple messages framing the shot as already reserved for the patient beat more elaborate planning scripts.[^ch11-45]
- **In retail.** We found no published study of a business testing implementation-intention prompts to lift sales. **Illustration:** A gym could, for instance, ask new members at sign-up to pick the exact days and hours of their first three workouts and add them straight to their phone calendar.
- **In public administration.** **Illustration:** A tax agency could, for instance, print a box on the envelope inviting residents to write down the exact date and hour they plan to file; the flu-shot study suggests the hour would be the crucial detail.[^ch11-50]

**Try this:** pick one chore you have put off all week and write a single sentence on a sticky note: "When I finish my morning coffee at [exact hour] tomorrow, I will [exact first step]."

*How sure are we?* Studies show this across many experiments, especially for plans that name a specific time and place. Real-world effects are real but modest.

## Tying Yourself to the Mast
<!-- CHO-14 -->

In Homer's story, Odysseus wanted to hear the Sirens sing without steering his ship onto the rocks—so while his head was clear, he had his crew tie him to the mast.

A commitment device is an arrangement you choose today that makes it harder or costlier for your future self to cave in to temptation, such as a savings account locked until you hit a target. *Researchers call these commitment devices*.

Nava Ashraf, Dean Karlan, and Wesley Yin borrowed Odysseus for the title of their classic field experiment with a Philippine bank.[^ch11-51] They designed a savings account that restricted withdrawals until the client reached a self-chosen target date or target balance, and offered it to a randomly selected 710 of 1,777 surveyed clients; 202 (28.4 percent) opened one.[^ch11-51] After twelve months, average savings balances across the group offered the account had climbed by 81 percentage points compared with the control group, and women whose survey answers showed they struggled with short-term temptation were more likely to sign up.[^ch11-51]

Hard stakes can help with health habits, too. In a field experiment, smokers were offered a zero-interest deposit contract whose balance they would forfeit if they failed a six-month nicotine test.[^ch11-53] Only 11 percent signed up, yet those offered the contract were 3 percentage points more likely to pass the six-month test, and the quit advantage held in surprise nicotine tests at 12 months.[^ch11-53]

Now look at the sobering side. In another field experiment where bank clients designed their own installment savings commitments and picked their own forfeiture penalty, average savings rose substantially—yet 55% of clients defaulted on their own schedule and lost money, apparently because partially naive savers picked penalties too mild to overcome temptation in the moment.[^ch11-52] People who underestimate their self-control struggles choose commitments weak enough to break and costly enough to hurt.[^ch11-52] Furthermore, a famous 2002 classroom study of self-imposed deadlines by Dan Ariely and Klaus Wertenbroch has been formally retracted,[^ch11-55] and a 2026 replication found that altering deadline structures had a negligible effect on performance.[^ch11-54] Drop the self-imposed-deadline claim from your toolkit. Holiday savings clubs, locked banking pots, prepaid class packs, and annual gym contracts sold as "motivation" all use commitment mechanics.

**How to use this in daily life**

Start with soft commitments that add friction without confiscating your cash if life goes sideways: set an automatic payday transfer into a separate bank account with no debit card in your wallet, or ask a friend to check your progress every Sunday. If you put real money on the line—as in the smoking deposit contract that kept quitters smoke-free at a year[^ch11-53]—take the 55% savings-default study seriously:[^ch11-52] a mild penalty fails to stop you and simply costs you money. Remember, too, that 89% of smokers declined the hard contract;[^ch11-53] if a commitment feels painless to sign, its penalty is probably too weak to hold you when temptation hits.

**Keeping it from clouding your judgment**

Apply these practical checks before locking your money or time into a commitment contract:

- **Ask who pockets the penalty if you slip.** In the Philippine goal account, your savings stayed yours;[^ch11-51] on an annual gym contract or prepaid class pack, the seller profits every time you stay home.
- **Set the stakes for your real track record.** Because 55% of savers defaulted on penalties they chose for themselves,[^ch11-52] judge any contract by what you actually did last month rather than your January ambitions.
- **Test the routine with small, reversible stakes first.** Prove you will attend twice a week for a month before locking away a year's fees.
- **Never pay a seller for willpower.** An annual contract locks in your payments, not your attendance; see "Paying Not to Go to the Gym" in Chapter 7.

**How companies and governments use it**

- **Locked goal savings accounts.** The Philippine bank experiment proved that voluntary withdrawal restrictions lifted group savings balances by 81 percentage points at twelve months,[^ch11-51] the model behind locked savings pots in modern banking apps.
- **Smoking-cessation contracts.** Voluntary forfeiture contracts produced lasting 12-month quitting gains among the small minority (11%) who opted in.[^ch11-53]
- **Commercial contracts that profit from failure.** Prepaid class bundles and non-refundable annual memberships are marketed as motivation; when most buyers default on their plan, as in the self-designed savings trial,[^ch11-52] cash transfers straight from struggling consumers to the provider.
- **Public-sector absence.** We found no published study in our sources of a government offering hard forfeiture devices directly to citizens.
- **Retracted deadline claims.** Because the 2002 self-imposed-deadline paper has been retracted[^ch11-55] and a 2026 replication found negligible effects,[^ch11-54] disregard productivity products citing it as proof that self-penalizing deadlines cure procrastination.

**Try this:** to build a no-forfeiture savings lockbox, open a free savings account at a separate online bank, set an automatic payday transfer, and delete the app from your phone so withdrawals require a desktop login.

*How sure are we?* Studies show commitment devices can work, especially for people who know they struggle with temptation. But most people decline them, and some lose money on the ones they choose.

## Audiobooks Only at the Gym
<!-- CHO-15 -->

A cliffhanger thriller sits paused at chapter four on your headphones. Across town sits a gym treadmill you have avoided all month. What happens if you only allow yourself to press play on that thriller while your feet are moving on the treadmill?

Temptation bundling means letting yourself enjoy an instant indulgence you crave (a "want") only while doing a worthwhile chore you keep putting off (a "should"). The treat makes the chore appealing right now while taking the guilt off the indulgence. *Researchers call this temptation bundling*.

Katherine Milkman, Julia Minson, and Kevin Volpp tested the idea with gym-goers.[^ch11-56] One group could listen to page-turner audiobooks only on iPods locked at the gym; a second group was encouraged to save their audiobooks for the gym on their own devices; a third served as the comparison group.[^ch11-56] Initially, the gym-locked group visited the gym 51% more often than the comparison group, and the self-encouraged group 29% more often.[^ch11-56] The boost faded over the semester, especially after the gym closed for Thanksgiving, yet when the study ended, 61% of participants chose to pay for gym-only audiobook access.[^ch11-56]

A much larger follow-up with 6,792 gym members tried teaching the strategy at scale.[^ch11-57] Giving participants a free audiobook plus instructions to bundle it with workouts raised the chance of a weekly gym visit by 10% to 14%, both during the four-week program and across seventeen weeks afterward.[^ch11-57] Comparing that full package against simply giving people a free audiobook without bundling instructions, however, revealed that the encouragement added only a modest bump beyond the free audiobook itself.[^ch11-57] Much of the lift came simply from having something enjoyable to listen to while exercising. Saving a favorite show strictly for the ironing board or a great podcast for the Sunday cleanup applies the same pairing.

**How to use this in daily life**

Pair one treat you genuinely crave with one chore you dread—the drama series only while folding laundry, the thriller audiobook only on your brisk walk—and keep the rule strict, since the gym-locked version (51% initial lift) beat soft encouragement (29%).[^ch11-56] Around the house, save a favorite family playlist strictly for the fifteen-minute evening tidy-up.

Plan for two real limits: the boost fades over time and breaks easily over holidays like Thanksgiving,[^ch11-56] and in the 6,792-person trial, most of the gain came simply from having an engaging audiobook to enjoy.[^ch11-57] Line up your next show or book before the current one ends so the chore stays pleasant.

**Keeping it from clouding your judgment**

Keep these practical safeguards in mind when pairing treats with chores:

- **Price the chore and the treat separately.** When an expensive gym or program markets itself around entertainment perks or café vouchers, ask whether you would buy the membership if you paid for your own streaming at home.
- **Watch out for "I've earned a splurge" afterward.** Pairing a podcast with a workout helps *during* the walk; using the walk to justify an expensive purchase afterward is moral licensing, covered in Chapter 15's "I've Earned It."
- **Reset the bundle right after any holiday.** Because Thanksgiving collapsed the original gym boost,[^ch11-56] pick a fresh show or audiobook the Monday you return from a trip.
- **Keep the bundle homemade.** You already have access to podcasts, library audiobooks, and shows; you never need to buy a commercial product to pair them with a chore.

**How companies and governments use it**

Our sources contain no published study of a company or government agency deploying temptation bundling on its own; the controlled trials in the literature were designed and run by academic researchers.

- **Research field trials.** The original campus gym experiment and the 6,792-person fitness-chain study make up the tested evidence base.[^ch11-56][^ch11-57]
- **In business.** Fitness bikes with entertainment screens follow the same pairing shape. **Illustration:** A gym chain could, for instance, stream a hit show only on its treadmill screens so members have to show up to watch the next episode.
- **In public health.** **Illustration:** A community walking program could, for instance, give participants a free audiobook credit for their walks—which the 6,792-person follow-up suggests captures most of the benefit anyway.[^ch11-57]
- **Realistic durability.** Because effects fade and depend on the novelty of the treat,[^ch11-56] be skeptical of any commercial program selling temptation bundling as a permanent habit fix.

**Try this:** pick one show or podcast you are hooked on right now and make a rule tonight that you can only press play while walking, stretching, or doing household chores.

*How sure are we?* Studies show a real but modest boost, especially when the treat is truly restricted. It is mostly tested on exercise, and the effects fade.

The final two tools in this chapter hold up a mirror: one shows you your own past behavior, and the other compares your numbers with your neighbors'.

## Seeing Your Own Numbers
<!-- CHO-16 -->

Your banking app flashes a pie chart of last month's spending, and "Restaurants & Takeout" is twice the slice you expected. Does seeing your own numbers change what you spend next month?

Feedback is structured information reflecting your own past behavior back to you: your energy use, your daily steps, your spending by category. It makes invisible habits visible. On average it helps—and surprisingly often, it backfires. *Researchers call these feedback interventions*.

In a landmark historical review and meta-analysis, Avraham Kluger and Angelo DeNisi pooled 607 results covering 23,663 observations on feedback and task performance.[^ch11-58] While feedback improved performance on average, more than a third of all feedback interventions actually made performance *worse*.[^ch11-58] Feedback lost power—or backfired—the more it directed attention toward the self and ego ("How smart or disciplined am I?") rather than toward the concrete mechanics of the task ("What specific step do I adjust?").[^ch11-58]

Household energy use is where feedback has been tested most heavily. A meta-analysis by Beth Karlin and colleagues found that feedback cut energy consumption overall, though by a small average percentage with wide variation across frequency, medium, duration, and whether goals or incentives were included.[^ch11-59] The largest real-world test comes from Opower's Home Energy Reports, studied by Hunt Allcott and Todd Rogers across more than six million households.[^ch11-60] Households cut back right after each report arrived and then drifted back up between mailings, yet after two years of reports, durable habits and equipment changes took hold: when reports were halted for a randomized group, the savings persisted and decayed by only 10% to 20% per year.[^ch11-60]

Opower also taught researchers a sharp lesson about trusting early pilot trials. Comparing Opower's first 10 utility sites against the next 101 sites nationwide, Hunt Allcott showed that predictions based on the early pilots substantially overstated later savings, because the utilities and communities that volunteered first had more responsive, environmentally minded residents.[^ch11-61] Smart-meter displays, fitness rings, and banking app summaries all put feedback on your screen.

**How to use this in daily life**

Pick one concrete number that matters to you—monthly takeout spend, weekly steps, electric kilowatt-hours—and review it on a fixed schedule using Kluger and DeNisi's task rule:[^ch11-58] translate the score immediately into one physical action ("Takeout hit $220; let's cook pasta on Thursdays") rather than an ego judgment ("I'm hopeless with money"). Use the same task focus when giving feedback to a child or colleague.

Because over a third of feedback interventions backfired in the big review[^ch11-58] and Opower households slid back between early mailings before repeated reports locked in habits,[^ch11-60] rely on a calm monthly check-in rhythm rather than a single shock.

**Keeping it from clouding your judgment**

Use these practical filters when an app or bill hands you a personal scorecard:

- **Look for what to change, not a vanity grade.** A dashboard that hands you a score without showing which specific line item to adjust gives you a feeling, not a plan.
- **Check the comparison baseline.** When an app boasts "You saved $87 this year!", ask compared with what—a seller's chosen baseline can flatter any subscription.
- **Schedule the next check before the slide starts.** Because effects decay between reports,[^ch11-60] put a recurring first-of-the-month review on your calendar.
- **Discount glowing pilot claims.** Just as Opower's first 10 volunteer sites looked rosier than the next 101,[^ch11-61] any app advertising "Our pilot users saved 25%!" was tested on its keenest early fans.

**How companies and governments use it**

- **Home energy reports.** Opower's reports reached over six million households and produced savings that decayed by just 10% to 20% a year after mailings stopped.[^ch11-60] See "Keeping Up with the Neighbors" next and Chapter 19.
- **Modest average savings.** Across energy studies, feedback reduced consumption by a small average amount with wide variation across frequency, medium, and duration.[^ch11-59]
- **The pilot-to-scale drop.** Comparing Opower's first 10 sites with the next 101 proved that early volunteer sites systematically overstate what a program will achieve across the wider population.[^ch11-61]
- **Banking spending summaries.** Monthly category charts and "You've saved $X" alerts are widespread, though we found no published trials in our sources testing their effect. **Illustration:** A bank could, for instance, highlight a customer's high travel spending right next to an offer for its travel-insurance or premium credit card, turning feedback into an upsell.

**Try this:** next time you check your monthly bank or utility statement, write down one physical change you will make next week (like packing Thursday lunch) instead of just staring at the total.

*How sure are we?* Large real-world studies find that feedback changes behavior, but the average effects are small and backfires are common.

## Keeping Up with the Neighbors
<!-- CHO-17 -->

Your energy bill arrives with a bar chart comparing your electricity use against "All Neighbors" and "Efficient Neighbors." You are 25% above average, feel a pinch of sheepishness, and turn down the thermostat. What if the chart had shown you were 25% *below* your neighbors' average?

Social comparison feedback shows how your behavior stacks up against peers like you. It nudges heavy users down—yet left alone, it can pull thrifty low users *up* toward the middle, and comparisons against peers who are miles ahead can demoralize people into quitting. *Researchers call this social comparison feedback*, and the upward drift among people already doing better than average is known as the *boomerang effect*.

In the classic field experiment, P. Wesley Schultz and colleagues placed door hangers on California homes showing each household's weekly electricity use alongside their neighborhood's average.[^ch11-62] High-using households cut back. Low-using households, however, did the opposite—they started using *more* electricity, drifting up toward the neighborhood average! When the researchers added a simple injunctive cue beside the numbers—a smiley face for low users and a frowning face for high users—that boomerang completely disappeared.[^ch11-62]

Pairing neighbor comparisons with an approval signal became the foundation of Opower's reports across more than six million households, generating savings that lasted after mailings stopped and decayed by just 10% to 20% per year[^ch11-60]—though as we just saw, the environmentally minded early utility sites looked stronger than the broader rollout across later sites.[^ch11-61]

Peer comparisons can also backfire through discouragement. In a field experiment on retirement savings, John Beshears and colleagues sent low-saving employees a quick-enrollment form that told a randomly chosen subset how many of their same-age co-workers were already saving in the plan.[^ch11-63] Among employees who weren't yet enrolled, seeing peer savings information actually *decreased* savings, and showing higher peer savings rates drove enrollment down further.[^ch11-63] Learning that your peers are already far ahead can make giving up feel easier than catching up.[^ch11-63] Utility bill charts, fitness-app leaderboards, and "Top 10% of runners" badges all pull on peer comparisons.

**How to use this in daily life**

Whenever you share how a household, class, or team compares against an average, pair the numbers with explicit praise for those already doing well—the exact smiley-face fix that stopped low-energy households from drifting upward in Schultz's trial.[^ch11-62]

Watch out for the discouragement trap at the bottom of the ladder. Because showing non-savers high co-worker savings rates reduced their retirement sign-ups in Beshears's trial,[^ch11-63] never hit a beginner with a leaderboard full of veterans (Chapter 9's "The Backfire of 'Average'" explores norm backfires further). When you are starting from behind, compare yourself strictly against *your own number from last month*.

**Keeping it from clouding your judgment**

Keep these practical habits in mind whenever a bill or app compares you with the crowd:

- **Check whether the peer group actually matches your life.** A neighbor comparison means little if four people work from home in your house while the neighbors sit in offices all day.
- **Never treat "below average" as a reason to coast.** If you are already doing better than the norm, hold your own standard rather than drifting up to the middle.[^ch11-62]
- **Switch off leaderboards when they discourage you.** If a peer benchmark makes catching up look hopeless, hide the peer chart and aim for one small personal step.[^ch11-63]
- **Ask who selected the peer group.** An app or seller chooses which comparison bucket to show you, and a different bucket can make the exact same behavior look thrifty or stingy.

**How companies and governments use it**

- **Utility reports at scale.** Across two large field experiments, peer-comparison energy reports cut household energy use by 1.2% to 2.1%,[^ch11-x11] and Opower's six-million-household program produced savings decaying by only 10% to 20% a year after reports ended.[^ch11-60] A 1% to 2% cut across millions of homes adds up to substantial energy savings.
- **Early-site overstatement.** Opower's first 10 volunteer sites overstated how well the reports performed across the next 101 sites because early adopters were greener and more responsive.[^ch11-61]
- **Workplace pension backfires.** Beshears's retirement trial warns employers that mailing high peer-saving rates to non-savers can actively reduce their enrollment.[^ch11-63]
- **App leaderboards and badges.** Fitness leaderboards and "Top 10%" badges use the same mechanism, though we found no published trials in our sources testing their commercial effect.
- **Connections across the book.** How social norms work in reviews and "most popular" tags is covered in Chapter 9 and in the "You're Out of Step" signal entry in Chapter 19.

**Try this:** next time a bill or app compares you with "people like you," cover the neighbor bar with your thumb and check only whether your own usage improved over your own number from last month.

*How sure are we?* Large real-world studies find that peer comparison changes behavior on average, but with real risks of backfiring for some people. The energy-report evidence comes from very large field experiments.


### Chapter 11 at a Glance: Heavy Levers vs. Light Nudges

| Effect | Key Study & Scale | What the Evidence Actually Found | Verdict |
|---|---|---|---|
| **The Power of the Pre-Ticked Box** | 58-study review (73,675 people) & 401(k)/organ-law data | Defaults strongly shift choices overall, yet opt-out organ laws showed non-significant +7% deceased and −29% living donors | **Strong** |
| **The Hassle Factor** | FAFSA aid trial & 30,000-senior SNAP RCT | Direct form help lifted 2-year college completion (28% → 36%) and tripled food-aid enrollment (6% → 18%) | **Strong** |
| **Out of Sight, Out of Budget** | Tax-inclusive shelf tags, StubHub & E-ZPass tolls | Hiding taxes, fees, or automated tolls reliably dulls buyer price sensitivity | **Strong** |
| **Just a Reminder** | 47,306 primary-care patients & 87,000 households | Timely health & savings reminders work at scale (+5% flu shots), whereas bare abandoned-cart retail reminders fizzled | **Strong** |
| **Make Me Choose** | New-hire 401(k) active-choice field trial | Requiring an explicit yes/no raised 401(k) enrollment by 28 percentage points vs. opt-in | **Solid, with caveats** |
| **Nudges at Government Scale** | DellaVigna & Linos Econometrica comparison | Published academic nudges averaged +8.7 percentage points vs. +1.4 percentage points across nudge-unit trials at scale | **Strong** |

## The Takeaways

- **Doing nothing is a choice somebody else pre-selected.** Defaults are among the strongest structural levers in this book; scan every screen for pre-checked boxes and treat a default as the seller's suggestion.
- **Effort is a lever that can be pulled for you or against you.** Small form hassles block families from claiming college and food aid, while deliberate commercial sludge traps subscribers on the way out. Check the exit before you walk in.
- **What stands on the front tag gets overweighed.** Hidden checkout fees, the top slot on a search page, the first glass in a tasting, and the chocolate bar at arm's reach by the register all grab more or less weight than they deserve. Click through to the all-in price and re-sort every list by what you care about.
- **Grouping and ordering are never neutral.** How options are sorted and divided shapes what you pick; decide your own split before looking at the menu.
- **You can design the setting for your own future self.** Well-timed reminders naming a concrete reward, specific when-then plans with an exact hour, soft commitments, and strict temptation bundles help good intentions survive a busy week.
- **Mirrors and neighbor charts can backfire.** Feedback and peer comparisons help on average when they point to a specific task adjustment, yet over a third of feedback interventions backfire when they sting your ego or make you feel hopelessly behind.
- **Real-world nudges at scale are much smaller than the headlines.** Published journal results average 8.7 percentage points against 1.4 percentage points in government nudge-unit rollouts. Fix real prices and paperwork hurdles rather than counting on a clever phrase.

### Shopping smarter: a checklist

Before you click "Buy" or "Sign Up," run through these questions:

- Did any box, tier, or add-on start pre-checked—and would I have picked it on a blank form?
- Do I know how to cancel, and does leaving take as few clicks as joining?
- Have I clicked all the way to the final checkout page to see the full price with taxes and mandatory fees included?
- Did I re-sort the results by my own criteria and look past the top few listings?
- Am I dividing my money or picks evenly just because of how the seller grouped the categories?
- Did I set this reminder for myself, or is a store notification pulling me back to buy?
- If I am locking money into a commitment contract or annual membership, who keeps the cash if my willpower slips?
- Is this comparison with "neighbors like you" fair—and is it pointing to a concrete fix or just discouraging me?
- Have I set a calendar alarm with an exact date and hour two days before the trial or renewal expires?

[^ch11-7]: DellaVigna, S., & Linos, E. (2022). RCTs to Scale: Comprehensive Evidence From Two Nudge Units. Econometrica, 90(1), 81–116. https://doi.org/10.3982/ecta18709
[^ch11-1]: Smith, N. C., Goldstein, D. G., & Johnson, E. J. (2013). Choice without Awareness: Ethical and Policy Implications of Defaults. Journal of Public Policy & Marketing, 32(2), 159–172. https://doi.org/10.1509/jppm.10.114
[^ch11-2]: Jachimowicz, J. M., Duncan, S., Weber, E. U., & Johnson, E. J. (2019). When and why defaults influence decisions: a meta-analysis of default effects. Behavioural Public Policy, 3(02), 159–186. https://doi.org/10.1017/bpp.2018.43
[^ch11-3]: Madrian, B. C., & Shea, D. F. (2001). The Power of Suggestion: Inertia in 401(k) Participation and Savings Behavior. The Quarterly Journal of Economics, 116(4), 1149–1187. https://doi.org/10.1162/003355301753265543
[^ch11-4]: Altmann, S., Falk, A., Heidhues, P., Jayaraman, R., & Teirlinck, M. (2019). Defaults and Donations: Evidence from a Field Experiment. The Review of Economics and Statistics, 101(5), 808–826. https://doi.org/10.1162/rest_a_00774
[^ch11-8]: Goswami, I., & Urminsky, O. (2016). When should the Ask be a Nudge? The Effect of Default Amounts on Charitable Donations. Journal of Marketing Research, 53(5), 829–846. https://doi.org/10.1509/jmr.15.0001
[^ch11-9]: Kuhn, S., Ihmels, M., & Kutzner, F. (2021). Organic defaults in online‐shopping: Immediate effects but no spillover to similar choices. Journal of Consumer Behaviour, 20(2), 271–287. https://doi.org/10.1002/cb.1850
[^ch11-10]: Johnson, E. J., & Goldstein, D. (2003). Do Defaults Save Lives?. Science, 302(5649), 1338–1339. https://doi.org/10.1126/science.1091721
[^ch11-6]: Güntürkün, P., Studte, S., Winkler, D., Clement, M., Tan, J. H. W., Merz, E.-M., Huis in ‘t Veld, E., & Ferguson, E. (2025). Crowding-out effects of opt-out defaults: Evidence from organ donation policies. PNAS Nexus, 4(10), pgaf311. https://doi.org/10.1093/pnasnexus/pgaf311
[^ch11-5]: Steffen, A., Weibel, C., Stämpfli, A. E., & von Arx, W. (2020). Upselling by Default: The Effect of Default Options on Travelers’ Board and Lodging Choices. Journal of Travel Research, 59(7), 1253–1267. https://doi.org/10.1177/0047287519877250
[^ch11-x1]: Reeck, C., Posner, N. A., Mrkva, K., & Johnson, E. J. (2023). Nudging App Adoption: Choice Architecture Facilitates Consumer Uptake of Mobile Apps. Journal of Marketing, 87(4), 510–527. https://doi.org/10.1177/00222429221141066
[^ch11-x2]: Directive 2011/83/EU on consumer rights, Art. 22, OJ L 304, 22.11.2011, p. 64, https://eur-lex.europa.eu/eli/dir/2011/83/oj
[^ch11-12]: Carroll, G. D., Choi, J. J., Laibson, D., Madrian, B. C., & Metrick, A. (2009). Optimal Defaults and Active Decisions*. Quarterly Journal of Economics, 124(4), 1639–1674. https://doi.org/10.1162/qjec.2009.124.4.1639
[^ch11-13]: Stutzer, A., Goette, L., & Zehnder, M. (2011). Active Decisions and Prosocial Behaviour: A Field Experiment on Blood Donation. The Economic Journal, 121(556), F476–F493. https://doi.org/10.1111/j.1468-0297.2011.02477.x
[^ch11-14]: Keller, P. A., Harlam, B., Loewenstein, G., & Volpp, K. G. (2011). Enhanced active choice: A new method to motivate behavior change. Journal of Consumer Psychology, 21(4), 376–383. https://doi.org/10.1016/j.jcps.2011.06.003
[^ch11-x4]: Einav, L., Klopack, B., & Mahoney, N. (2025). Selling Subscriptions. American Economic Review, 115(5), 1650–1671. https://doi.org/10.1257/aer.20231612
[^ch11-x3]: Regulation (EU) 2016/679 (General Data Protection Regulation), Art. 4(11), OJ L 119, 4.5.2016, p. 1, https://eur-lex.europa.eu/eli/reg/2016/679/oj; Directive 2002/58/EC, Art. 5(3), as replaced by Directive 2009/136/EC
[^ch11-15]: Bettinger, E. P., Long, B. T., Oreopoulos, P., & Sanbonmatsu, L. (2012). The Role of Application Assistance and Information in College Decisions: Results from the H&R Block Fafsa Experiment*. The Quarterly Journal of Economics, 127(3), 1205–1242. https://doi.org/10.1093/qje/qjs017
[^ch11-16]: Finkelstein, A., & Notowidigdo, M. J. (2019). Take-Up and Targeting: Experimental Evidence from SNAP. The Quarterly Journal of Economics, 134(3), 1505–1556. https://doi.org/10.1093/qje/qjz013
[^ch11-17]: Deshpande, M., & Li, Y. (2019). Who Is Screened Out? Application Costs and the Targeting of Disability Programs. American Economic Journal: Economic Policy, 11(4), 213–248. https://doi.org/10.1257/pol.20180076
[^ch11-18]: Luguri, J., & Strahilevitz, L. J. (2021). Shining a Light on Dark Patterns. Journal of Legal Analysis, 13(1), 43–109. https://doi.org/10.1093/jla/laaa006
[^ch11-19]: Luo, Y., Li, A., Soman, D., & Zhao, J. (2023). A meta-analytic cognitive framework of nudge and sludge. Royal Society Open Science, 10(11), 230053. https://doi.org/10.1098/rsos.230053
[^ch11-20]: Shahab, S., & Lades, L. K. (2024). Sludge and transaction costs. Behavioural Public Policy, 8(2), 327–348. https://doi.org/10.1017/bpp.2021.12
[^ch11-21]: Lades, L. K., Samahita, M., Martin, L., Sunstein, C. R., & Baekgaard, M. (2025). Vulnerability to and acceptability of different types of sludge. Behavioural Public Policy, 1–30. https://doi.org/10.1017/bpp.2025.10020
[^ch11-x8]: Geronimo, L. D., Braz, L., Fregnan, E., Palomba, F., & Bacchelli, A. (2020). UI Dark Patterns and Where to Find Them. Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems, 1–14. https://doi.org/10.1145/3313831.3376600
[^ch11-x5]: Mathur, A., Acar, G., Friedman, M. J., Lucherini, E., Mayer, J., Chetty, M., & Narayanan, A. (2019). Dark Patterns at Scale. Proceedings of the ACM on Human-Computer Interaction, 3(CSCW), 1–32. https://doi.org/10.1145/3359183
[^ch11-x6]: Sheil, A., Acar, G., Schraffenberger, H., Gellert, R., & Malone, D. (2024). Staying at the Roach Motel: Cross-Country Analysis of Manipulative Subscription and Cancellation Flows. Proceedings of the CHI Conference on Human Factors in Computing Systems, 1–24. https://doi.org/10.1145/3613904.3642881
[^ch11-x7]: Federal Trade Commission, Rule Concerning Recurring Subscriptions and Other Negative Option Programs, 16 CFR Part 425, 89 FR 90476 (2024), vacated by the U.S. Court of Appeals for the Eighth Circuit on 8 July 2025; prior rule restored, 91 FR 6507 (2026); advance notice of proposed rulemaking, 91 FR 12318 (2026), https://www.federalregister.gov/documents/2026/03/13/2026-04952/rule-concerning-the-use-of-prenotification-negative-option-plans
[^ch11-37]: Bhargava, S., & Manoli, D. (2015). Psychological Frictions and the Incomplete Take-Up of Social Benefits: Evidence from an IRS Field Experiment. American Economic Review, 105(11), 3489–3529. https://doi.org/10.1257/aer.20121493
[^ch11-38]: Linos, E., Reddy, V., & Rothstein, J. (2024). Demystifying college costs: how nudges can and can't help. Behavioural Public Policy, 8(3), 497–518. https://doi.org/10.1017/bpp.2022.1
[^ch11-39]: Linos, E., Prohofsky, A., Ramesh, A., Rothstein, J., & Unrath, M. (2022). Can Nudges Increase Take-Up of the EITC? Evidence from Multiple Field Experiments. American Economic Journal: Economic Policy, 14(4), 432–452. https://doi.org/10.1257/pol.20200603
[^ch11-40]: Daigneault, P., Ouimet, M., Fortier‐Chouinard, A., Tadida, E. Z. N., & Baby‐Bouchard, A. (2025). How effective are behavioral interventions to increase the take‐up of social benefits? A systematic review of field experiments. Journal of Policy Analysis and Management, 44(3), 997–1059. https://doi.org/10.1002/pam.70005
[^ch11-x10]: Maier, M., Bartoš, F., Stanley, T. D., Shanks, D. R., Harris, A. J. L., & Wagenmakers, E.-J. (2022). No evidence for nudging after adjusting for publication bias. Proceedings of the National Academy of Sciences, 119(31), e2200300119. https://doi.org/10.1073/pnas.2200300119
[^ch11-41]: Miller, G. A. (1956). The magical number seven, plus or minus two: Some limits on our capacity for processing information. Psychological Review, 63(2), 81–97. https://doi.org/10.1037/h0043158
[^ch11-42]: Cowan, N. (2001). The magical number 4 in short-term memory: A reconsideration of mental storage capacity. Behavioral and Brain Sciences, 24(1), 87–114. https://doi.org/10.1017/s0140525x01003922
[^ch11-43]: Villar, A., Callegaro, M., & Yang, Y. (2013). Where Am I? A Meta-Analysis of Experiments on the Effects of Progress Indicators for Web Surveys. Social Science Computer Review, 31(6), 744–762. https://doi.org/10.1177/0894439313497468
[^ch11-23]: Bordalo, P., Gennaioli, N., & Shleifer, A. (2013). Salience and Consumer Choice. Journal of Political Economy, 121(5), 803–843. https://doi.org/10.1086/673885
[^ch11-22]: Chetty, R., Looney, A., & Kroft, K. (2009). Salience and Taxation: Theory and Evidence. American Economic Review, 99(4), 1145–1177. https://doi.org/10.1257/aer.99.4.1145
[^ch11-25]: Taubinsky, D., & Rees-Jones, A. (2018). Attention Variation and Welfare: Theory and Evidence from a Tax Salience Experiment. The Review of Economic Studies, 85(4), 2462–2496. https://doi.org/10.1093/restud/rdx069
[^ch11-24]: Blake, T., Moshary, S., Sweeney, K., & Tadelis, S. (2021). Price Salience and Product Choice. Marketing Science, 40(4), 619–636. https://doi.org/10.1287/mksc.2020.1261
[^ch11-26]: Finkelstein, A. (2009). E-ZTAX : Tax Salience and Tax Rates *. Quarterly Journal of Economics, 124(3), 969–1010. https://doi.org/10.1162/qjec.2009.124.3.969
[^ch11-x9]: Federal Trade Commission, Trade Regulation Rule on Unfair or Deceptive Fees, 16 CFR Part 464, 90 FR 2066 (2025), https://www.federalregister.gov/documents/2025/01/10/2024-30293/trade-regulation-rule-on-unfair-or-deceptive-fees; Digital Markets, Competition and Consumers Act 2024 (c. 13), s. 230, https://www.legislation.gov.uk/ukpga/2024/13/contents; Digital Markets, Competition and Consumers Act 2024 (Commencement No. 2) Regulations 2025 (SI 2025/272), https://www.legislation.gov.uk/uksi/2025/272/made
[^ch11-29]: Dayan, E., & Bar-Hillel, M. (2011). Nudge to nobesity II: Menu positions influence food orders. Judgment and Decision Making, 6(4), 333–342. https://doi.org/10.1017/s1930297500001947
[^ch11-27]: Ursu, R. M. (2018). The Power of Rankings: Quantifying the Effect of Rankings on Online Consumer Search and Purchase Decisions. Marketing Science, 37(4), 530–552. https://doi.org/10.1287/mksc.2017.1072
[^ch11-28]: Pasek, J., Schneider, D., Krosnick, J. A., Tahk, A., Ophir, E., & Milligan, C. (2014). Prevalence and Moderators of the Candidate Name-Order Effect. Public Opinion Quarterly, 78(2), 416–439. https://doi.org/10.1093/poq/nfu013
[^ch11-30]: Dellaert, B. G. C., Johnson, E. J., Duncan, S., & Baker, T. (2024). Choice Architecture for Healthier Insurance Decisions: Ordering and Partitioning Together Can Improve Consumer Choice. Journal of Marketing, 88(1), 15–30. https://doi.org/10.1177/00222429221119086
[^ch11-31]: Bucher, T., Collins, C., Rollo, M. E., McCaffrey, T. A., De Vlieger, N., Van der Bend, D., Truby, H., & Perez-Cueto, F. J. A. (2016). Nudging consumers towards healthier choices: a systematic review of positional influences on food choice. British Journal of Nutrition, 115(12), 2252–2263. https://doi.org/10.1017/s0007114516001653
[^ch11-32]: Murdock, B. B. (1962). The serial position effect of free recall. Journal of Experimental Psychology, 64(5), 482–488. https://doi.org/10.1037/h0045106
[^ch11-33]: Mantonakis, A., Rodero, P., Lesschaeve, I., & Hastie, R. (2009). Order in Choice. Psychological Science, 20(11), 1309–1312. https://doi.org/10.1111/j.1467-9280.2009.02453.x
[^ch11-34]: Fox, C. R., Ratner, R. K., & Lieb, D. S. (2005). How Subjective Grouping of Options Influences Choice and Allocation: Diversification Bias and the Phenomenon of Partition Dependence. Journal of Experimental Psychology: General, 134(4), 538–551. https://doi.org/10.1037/0096-3445.134.4.538
[^ch11-35]: Benartzi, S., & Thaler, R. H. (2001). Naive Diversification Strategies in Defined Contribution Saving Plans. American Economic Review, 91(1), 79–98. https://doi.org/10.1257/aer.91.1.79
[^ch11-36]: Xing, C., Williams, K., Hom, J., Kandlur, M., Owoyemi, P., Paul, J., Alexander, R., Shackney, E., & Barth, H. (2020). Partition dependence in financial aid distribution to income categories. PLOS ONE, 15(4), e0231135. https://doi.org/10.1371/journal.pone.0231135
[^ch11-x12]: HUBERMAN, G., & JIANG, W. (2006). Offering versus Choice in 401(k) Plans: Equity Exposure and Number of Funds. The Journal of Finance, 61(2), 763–801. https://doi.org/10.1111/j.1540-6261.2006.00854.x
[^ch11-64]: Rozin, P., Scott, S., Dingley, M., Urbanek, J. K., Jiang, H., & Kaltenbach, M. (2011). Nudge to nobesity I: Minor changes in accessibility decrease food intake. Judgment and Decision Making, 6(4), 323–332. https://doi.org/10.1017/s1930297500001935
[^ch11-65]: Vogel, C., Crozier, S., Penn-Newman, D., Ball, K., Moon, G., Lord, J., Cooper, C., & Baird, J. (2021). Altering product placement to create a healthier layout in supermarkets: Outcomes on store sales, customer purchasing, and diet in a prospective matched controlled cluster study. PLOS Medicine, 18(9), e1003729. https://doi.org/10.1371/journal.pmed.1003729
[^ch11-x13]: van Kleef, E., Otten, K., & van Trijp, H. C. (2012). Healthy snacks at the checkout counter: A lab and field study on the impact of shelf arrangement and assortment structure on consumer choices. BMC Public Health, 12(1). https://doi.org/10.1186/1471-2458-12-1072
[^ch11-66]: Broniarczyk, S. M., Hoyer, W. D., & McAlister, L. (1998). Consumers’ Perceptions of the Assortment Offered in a Grocery Category: The Impact of Item Reduction. Journal of Marketing Research, 35(2), 166–176. https://doi.org/10.1177/002224379803500203
[^ch11-67]: Boatwright, P., & Nunes, J. C. (2001). Reducing Assortment: An Attribute-Based Approach. Journal of Marketing, 65(3), 50–63. https://doi.org/10.1509/jmkg.65.3.50.18330
[^ch11-68]: Borle, S., Boatwright, P., Kadane, J. B., Nunes, J. C., & Shmueli, G. (2005). The Effect of Product Assortment Changes on Customer Retention. Marketing Science, 24(4), 616–622. https://doi.org/10.1287/mksc.1050.0121
[^ch11-44]: Karlan, D., McConnell, M., Mullainathan, S., & Zinman, J. (2016). Getting to the Top of Mind: How Reminders Increase Saving. Management Science, 62(12), 3393–3411. https://doi.org/10.1287/mnsc.2015.2296
[^ch11-45]: Milkman, K. L., Patel, M. S., Gandhi, L., Graci, H. N., Gromet, D. M., Ho, H., Kay, J. S., Lee, T. W., Akinola, M., Beshears, J., Bogard, J. E., Buttenheim, A., Chabris, C. F., Chapman, G. B., Choi, J. J., Dai, H., Fox, C. R., Goren, A., Hilchey, M. D., ... Duckworth, A. L. (2021). A megastudy of text-based nudges encouraging patients to get vaccinated at an upcoming doctor’s appointment. Proceedings of the National Academy of Sciences, 118(20), e2101165118. https://doi.org/10.1073/pnas.2101165118
[^ch11-46]: Domurat, R., Menashe, I., & Yin, W. (2021). The Role of Behavioral Frictions in Health Insurance Marketplace Enrollment and Risk: Evidence from a Field Experiment. American Economic Review, 111(5), 1549–1574. https://doi.org/10.1257/aer.20190823
[^ch11-48]: Mekonnen, Z. A., Gelaye, K. A., Were, M. C., Gashu, K. D., & Tilahun, B. C. (2019). Effect of mobile text message reminders on routine childhood vaccination: a systematic review and meta-analysis. Systematic Reviews, 8(1), 154. https://doi.org/10.1186/s13643-019-1054-0
[^ch11-47]: Luo, X., Wang, L., Wu, Q., & Moriguchi, T. (2025). From Stopping to Shopping: A Field Experiment on Free Return and Free Shipping Retargeting Policies in Online Retail Operations. Manufacturing & Service Operations Management, 27(4), 1224–1241. https://doi.org/10.1287/msom.2024.0779
[^ch11-50]: Milkman, K. L., Beshears, J., Choi, J. J., Laibson, D., & Madrian, B. C. (2011). Using implementation intentions prompts to enhance influenza vaccination rates. Proceedings of the National Academy of Sciences, 108(26), 10415–10420. https://doi.org/10.1073/pnas.1103170108
[^ch11-49]: Sheeran, P., Listrom, O., & Gollwitzer, P. M. (2025). The when and how of planning: Meta-analysis of the scope and components of implementation intentions in 642 tests. European Review of Social Psychology, 36(1), 162–194. https://doi.org/10.1080/10463283.2024.2334563
[^ch11-51]: Ashraf, N., Karlan, D., & Yin, W. (2006). Tying Odysseus to the Mast: Evidence From a Commitment Savings Product in the Philippines. The Quarterly Journal of Economics, 121(2), 635–672. https://doi.org/10.1162/qjec.2006.121.2.635
[^ch11-53]: Giné, X., Karlan, D., & Zinman, J. (2010). Put Your Money Where Your Butt Is: A Commitment Contract for Smoking Cessation. American Economic Journal: Applied Economics, 2(4), 213–235. https://doi.org/10.1257/app.2.4.213
[^ch11-52]: John, A. (2020). When Commitment Fails: Evidence from a Field Experiment. Management Science, 66(2), 503–529. https://doi.org/10.1287/mnsc.2018.3236
[^ch11-55]: Ariely, D., & Wertenbroch, K. (2002). Procrastination, Deadlines, and Performance: Self-Control by Precommitment. Psychological Science, 13(3), 219–224. https://doi.org/10.1111/1467-9280.00441 (Retracted.)
[^ch11-54]: Hyndman, K., & Bisin, A. (2026). Replication of “Procrastination, Deadlines, and Performance: Self-Control by Precommitment”. Psychological Science, 37(8), 557–571. https://doi.org/10.1177/09567976261460772
[^ch11-56]: Milkman, K. L., Minson, J. A., & Volpp, K. G. M. (2014). Holding the Hunger Games Hostage at the Gym: An Evaluation of Temptation Bundling. Management Science, 60(2), 283–299. https://doi.org/10.1287/mnsc.2013.1784
[^ch11-57]: Kirgios, E. L., Mandel, G. H., Park, Y., Milkman, K. L., Gromet, D. M., Kay, J. S., & Duckworth, A. L. (2020). Teaching temptation bundling to boost exercise: A field experiment. Organizational Behavior and Human Decision Processes, 161, 20–35. https://doi.org/10.1016/j.obhdp.2020.09.003
[^ch11-58]: Kluger, A. N., & DeNisi, A. (1996). The effects of feedback interventions on performance: A historical review, a meta-analysis, and a preliminary feedback intervention theory. Psychological Bulletin, 119(2), 254–284. https://doi.org/10.1037/0033-2909.119.2.254
[^ch11-59]: Karlin, B., Zinger, J. F., & Ford, R. (2015). The effects of feedback on energy conservation: A meta-analysis. Psychological Bulletin, 141(6), 1205–1227. https://doi.org/10.1037/a0039650
[^ch11-60]: Allcott, H., & Rogers, T. (2014). The Short-Run and Long-Run Effects of Behavioral Interventions: Experimental Evidence from Energy Conservation. American Economic Review, 104(10), 3003–3037. https://doi.org/10.1257/aer.104.10.3003
[^ch11-61]: Allcott, H. (2015). Site Selection Bias in Program Evaluation *. The Quarterly Journal of Economics, 130(3), 1117–1165. https://doi.org/10.1093/qje/qjv015
[^ch11-62]: Schultz, P. W., Nolan, J. M., Cialdini, R. B., Goldstein, N. J., & Griskevicius, V. (2007). The Constructive, Destructive, and Reconstructive Power of Social Norms. Psychological Science, 18(5), 429–434. https://doi.org/10.1111/j.1467-9280.2007.01917.x
[^ch11-63]: Beshears, J., Choi, J. J., Laibson, D., Madrian, B. C., & Milkman, K. L. (2015). The Effect of Providing Peer Information on Retirement Savings Decisions. The Journal of Finance, 70(3), 1161–1201. https://doi.org/10.1111/jofi.12258
[^ch11-x11]: Ayres, I., Raseman, S., & Shih, A. (2013). Evidence from two large field experiments that peer comparison feedback can reduce residential energy usage. Journal of Law, Economics, and Organization, 29(5), 992–1022. https://doi.org/10.1093/jleo/ews020
