# Curation Plan: Credible-Source-Only Catalog

**Goal:** rebuild `principles-catalog.md` so that it lists only terms whose existence and evidence trace back to credible scholarly sources: peer-reviewed journals and scholarly books. Every inclusion decision should be checkable by someone else.

**Status:** v1.2. Full run completed 2026-11-11: 316 terms admitted (see [docs/catalog](catalog/README.md)). Owner decisions are in [open-decisions.md](open-decisions.md), and the independent audit is in [audit-report.md](audit-report.md).

---

## 1. What counts as a credible source

### Tier 1: peer-reviewed research (required for every term)

- Articles in peer-reviewed journals indexed in **Web of Science or Scopus**. Examples: *Journal of Consumer Research*, *Journal of Marketing Research*, *Journal of Marketing*, *Journal of Consumer Psychology*, *Marketing Science*, *Management Science*, *Econometrica*, *American Economic Review*, *Quarterly Journal of Economics*, *Science*, *Nature Human Behaviour*, *PNAS*, *Psychological Science*, *JPSP*, *Psychological Bulletin*, *Neuron*, *Journal of Neuroscience*.
- Peer-reviewed conference proceedings, **only** in fields where conferences are the main outlet (for HCI: peer-reviewed ACM conferences such as CHI, Persuasive, MobileHCI and SIGDOC).
- Strongest forms of evidence, in order: **registered replication reports and multi-lab replications** (e.g. Many Labs) > **meta-analyses and systematic reviews** > preregistered field experiments > single field experiments > single lab studies.

### Tier 2: scholarly books (can *name* a term, but cannot be its only support)

- Monographs from **university or academic presses** (e.g. Cambridge, Oxford, MIT, Princeton, Yale, Wiley-Blackwell academic handbooks), and edited academic handbooks such as the *Handbook of Consumer Psychology* or *Handbook of Behavioral Economics*.
- **Trade books by active researchers that summarise their own peer-reviewed work.** Examples: Cialdini, *Influence*; Kahneman, *Thinking, Fast and Slow*; Thaler & Sunstein, *Nudge*; Thaler, *Misbehaving*; Ariely, *Predictably Irrational*; Berger, *Contagious*.
- **Rule:** a term that originates in a book (e.g. Cialdini's *Unity*, or Berger's "Rule of 100") stays in the catalog only if at least one Tier 1 study has tested it empirically. Otherwise it goes to the "Excluded" log.

### Not credible enough (used only to discover candidate terms, never as evidence)

- Industry and vendor reports (Spiegel Research Center, Deloitte/Google speed studies, Baymard, NN/g articles)
- Practitioner magazines (*Harvard Business Review* articles are editorially reviewed, not peer-reviewed research)
- Popular and neuromarketing books not based on peer-reviewed work (e.g. Lindstrom, *Buyology*; Eyal, *Hooked*; Underhill, *Why We Buy*)
- Blogs, Wikipedia, The Decision Lab, the Cognitive Bias Codex, Laws of UX
- Preprints and working papers: allowed as *supporting* material only, never as the sole source. Recorded as `tier: 3` and never counted toward the gate or the grade
- Journals on predatory-publisher lists, or journals not indexed in Web of Science or Scopus

### Automatic disqualifiers

- **Retracted** papers, checked against the Retraction Watch database (now in Crossref) and the publisher's page
- Papers with an **expression of concern**, or by authors with established data fabrication in that line of work. These papers can't be the sole support for a term.

---

## 2. Inclusion rule for a term

A term is **included** only if all three conditions hold:

1. **Defined:** it is named and defined in a Tier 1 or Tier 2 source. The *origin citation* is recorded.
2. **Tested:** at least one Tier 1 empirical study supports it. The *best evidence citation* is recorded, preferring a meta-analysis or replication.
3. **Not retracted:** neither the origin source nor the evidence citation is retracted.

**Commerce relevance** is recorded separately as a tag, not used as a gate:

- `commerce-tested`: tested in a commerce setting (purchase, price, choice of products, retail, e-commerce or marketing outcome)
- `adjacent`: tested only in non-commerce domains (health, policy, lab gambles)

A term that passes the gate but whose replications have failed stays visible in the **Replication watchlist** with grade D. It is not listed as a usable principle. That way the catalog warns against it instead of silently omitting it.

---

## 3. Evidence grading rubric (made explicit and reproducible)

| Grade | Criteria (all must hold) |
|---|---|
| **A** | **Route 1:** ≥1 meta-analysis or multi-lab replication with a significant effect after bias correction, **and** ≥1 field or commerce study. **Route 2:** ≥2 independent large-scale field studies or field experiments with consistent results (approved by the owner on 2026-11-10) |
| **B** | ≥2 independent peer-reviewed studies (or 1 meta-analysis) supporting it; known moderators or smaller field effects are allowed |
| **C** | Supporting peer-reviewed evidence exists, but replications are mixed, or the meta-analytic effect becomes unclear after bias correction |
| **D** | A large preregistered replication or RRR failed, **or** the key paper is retracted, **or** (watchlist only) a popular claim with no scholarly support, kept for myth-busting |

Grade **P** (practitioner) is **removed**. Those items either qualify under §2 and get A–D, or they move to the Excluded log.

---

## 4. Per-entry record (data schema)

The catalog will be used to write a **consumer book**, so each record is a research dossier for a short chapter or section, not just a citation list. The reference template is [`data/principles/PRC-01.json`](../data/principles/PRC-01.json) (schema v0.2). Its blocks are:

| Block | Contents |
|---|---|
| `naming` | **Reader-friendly `display_name` first** (e.g. "Charm Pricing") plus a subtitle; the `scientific_name` (e.g. "Left-digit bias") and aliases are kept for citations and search |
| `classification` | Domain section, family, commerce tag, related terms with how they relate |
| `summary` | One-liner hook, plain-language definition, technical definition, target word count |
| `why_it_happens` | The mechanism, in plain language |
| `classic_study` | The founding study as a story: who, when, what they did, what they found |
| `key_studies` | 3–5 studies, each with setting, design, finding, quotable numbers and why it matters for readers |
| `by_the_numbers` | Quotable statistics, each with a DOI |
| `when_it_works_and_when_it_doesnt` | Boundary conditions and moderators |
| `myths_and_misconceptions` | Popular claims checked against the evidence |
| `in_everyday_life`, `how_businesses_use_it`, `how_to_protect_yourself` | Reader-facing material, labelled as illustrative or advice where it isn't an empirical claim |
| `ethics_and_regulation` | Risk level; links to dark-pattern entries |
| `evidence` | Grade, the rubric route used, a plain-language grade, grade history, meta-analyses, replications, open questions |
| `references` | APA references with DOI, tier, role, retraction status and open-access status |
| `further_reading_for_readers` | Accessible sources, open access preferred |
| `verification` | Retraction-check date, outstanding checks, fact-checker and approval |

**Provenance rule (for publishing):** every factual statement carries a `provenance` value: `verified-fulltext`, `verified-abstract`, `unverified-memory` or `editorial`. Nothing marked `unverified-memory` may appear in the book. Numbers quoted in the book should be `verified-fulltext` before final print.

The simplified example below shows only the core research fields.

```json
{
  "id": "PRC-01",
  "term": "Left-digit bias",
  "aliases": ["charm pricing", "9-ending prices"],
  "family": "pricing",
  "definition": "…",
  "origin": { "citation": "Thomas & Morwitz (2005)", "doi": "10.1086/429600", "type": "journal" },
  "best_evidence": [{ "citation": "Anderson & Simester (2003)", "doi": "…", "design": "field-experiment" }],
  "replications": [{ "citation": "…", "doi": "…", "result": "replicated|failed|mixed" }],
  "commerce_tag": "commerce-tested",
  "grade": "A",
  "retraction_checked": "2026-11-10",
  "source_tier": 1,
  "reviewer": "…",
  "notes": "…"
}
```

**Required fields:** at least one DOI or ISBN for each citation, `grade`, and `retraction_checked`. A record missing any of these fails the build check.

---

## 5. Workflow

### Phase 1: Triage the existing 294 entries

For each entry, record its outcome:

- **Keep:** it has a Tier 1 citation.
- **Re-source:** the idea is sound but the cited source is practitioner-grade. Find a Tier 1 replacement.
- **Exclude:** no Tier 1 support exists.

Entries already flagged for the "re-source / exclude" check (they currently rely on practitioner sources or are graded P):

| Entry | Current source problem | Likely outcome |
|---|---|---|
| MOT-16 Hook model | Eyal (2014), a trade book | Exclude; its parts are already covered (MOT-07, MOT-08) |
| MOT-15 Fogg Behavior Model | Fogg (2009), a Persuasive conference paper with few empirical tests | Re-source or exclude |
| ATT-09 Jakob's law | NN/g article | Exclude (or re-source to familiarity/prototypicality research) |
| ATT-12 F-pattern | NN/g eye-tracking, not peer-reviewed | Re-source to peer-reviewed eye-tracking studies, else exclude |
| TIM-07 Doherty threshold | IBM technical report (1982) and industry speed studies | Re-source to peer-reviewed latency research (e.g. Galletta et al., 2004), else exclude |
| SEN-10 Store layout & flow | Underhill (trade book) | Keep only the Hui et al. (2009) path findings |
| SEN-11 Gruen transfer | Attributed term, no empirical source | Exclude |
| SOC-08 Review "4.2–4.5 sweet spot" | Spiegel Research Center (industry) | Keep the Maslowska et al. part; drop the industry number |
| PRC-17 Free-shipping threshold | Partly "industry data" | Keep Lewis, Singh & Fay (2006); drop the industry claim |
| RET-05 Breakage | "Industry accounting" | Re-source (e.g. Shu & Gneezy, 2010) |
| RET-07 Customer effort | HBR (practitioner) | Re-source, else exclude |
| RET-10 Pause instead of cancel | Industry practice | Exclude |
| CHO-05 Sludge, CHO-19 Expect error | Conceptual essays | Keep only if empirical Tier 1 tests exist |
| EMO-01 System 1 / System 2 | A theoretical framework | Keep as a framework, with Evans & Stanovich (2013) as the Tier 1 source |
| NEU-11 "Buy button" | Lindstrom (pop book) | Remove from the catalog; mention only in the watchlist as a myth |
| PRC-19 "Rule of 100" sub-claim | Berger (2013), a trade book | Keep Weber–Fechner/relative-savings research; drop or label the rule |

Every other entry also gets a citation check in Phase 2. Entries that look fine may still have wrong years or attributions.

### Phase 2: Verify every citation

For each citation:

1. **Resolve it to a DOI or ISBN** via the Crossref or OpenAlex APIs, and confirm the authors, year, title and venue match.
2. **Check the venue:** confirm the journal is indexed in Web of Science or Scopus and is not on a predatory list.
3. **Check for retractions:** look the DOI up in the Retraction Watch data in Crossref.
4. **Check the claim:** read the abstract, and the relevant results where needed, to confirm it supports the claim we attribute to it. This includes quoted effect sizes (λ ≈ 1.96, d ≈ 0.68, 1.4 pp vs 8.7 pp, etc.).
5. **Find the best evidence:** search for a meta-analysis or large replication (OpenAlex, Google Scholar, PsyArXiv/OSF replication projects, the FORRT replication database) and update the grade using §3.

Steps 1–3 can be scripted (`scripts/verify_citations.py`). Steps 4–5 need a human, or an agent with a human spot-checking.

> **Environment note:** `api.crossref.org` and `api.openalex.org` are allowed in the `behavioural_commerce` cloud environment. OpenAlex's keyless budget is shared per IP address and runs out, so a full run needs a free OpenAlex API key, saved as an environment secret.

### Phase 3: Fill gaps with a systematic sweep

Use these as candidate *lists*, then admit each term only through §2:

- Michie et al. (2013) BCTTv1 (93 techniques); Münscher, Vetter & Scheuerle (2016); Hollands et al. (2017) TIPPME
- Review articles: *Annual Review of Psychology* and *Annual Review of Economics* chapters on judgment and decision-making, behavioural economics and consumer behaviour; DellaVigna (2009), "Psychology and Economics: Evidence from the Field" (*JEL*)
- Handbooks: *Handbook of Consumer Psychology*; *Handbook of Behavioral Economics* (Elsevier, 2018–19)
- Journal sweeps: a keyword search over JCR, JMR, JM, JCP and Marketing Science for the last 10 years, for named "effects", to find newer terms

Wikipedia's bias list and the Cognitive Bias Codex can be used **only** as checklists ("did we consider this?").

### Phase 4: Review and publish

- A second reviewer checks 100% of A and D grades and a random 20% of the rest
- Generate the Markdown catalog from the JSON, plus `docs/excluded.md`, which lists every rejected term and the reason
- Add a CI check: schema valid, every citation has a DOI/ISBN, no duplicate IDs or aliases

### Phase 5: Maintenance

- Re-run the retraction check and the replication search every quarter
- Keep a changelog of grade changes and the evidence behind each

---

## 6. Deliverables

| Deliverable | Path |
|---|---|
| Source policy (this file, §1–§3) | `docs/curation-plan.md` |
| Structured dataset | `data/principles.json` |
| Generated catalog (credible sources only) | `docs/principles-catalog.md` |
| Rejected terms with reasons | `docs/excluded.md` |
| Citation verification script | `scripts/verify_citations.py` |
| Schema and CI check | `data/schema.json`, `.github/workflows/validate.yml` |

## 7. Acceptance criteria

- 100% of listed terms have ≥1 Tier 1 citation with a resolved DOI
- 0 retracted sources used as support
- Every grade can be reproduced from the recorded citations using the §3 rubric
- Every term removed from v0.1 appears in `excluded.md` with a reason

## 8. Decisions (confirmed by the owner, 2026-11-10)

1. **Excluded terms** go to `docs/excluded.md`, each with the reason it was rejected.
2. **Terms tested only outside commerce** stay in the main catalog, grouped into **domain sections** by where the evidence comes from: Commerce & marketing, Personal finance, Health, Public policy & prosocial, Neuroscience, and General / lab psychology. A term with any commerce evidence goes under Commerce & marketing; otherwise it goes in the domain of its best evidence. Each record has a `section` field.
3. **Trade books by researchers** (Cialdini, Kahneman, Thaler & Sunstein, etc.) count as **Tier 2**.
4. **Network access:** `api.crossref.org` and `api.openalex.org` are allowed in the `behavioural_commerce` cloud environment.
5. **Neuroscience terms stay together** in the Neuroscience section, even when they have commerce evidence (2026-11-11). This overrides the commerce-first rule for neuroscience terms only.
6. **A grades flagged by the audit stay A:** CHO-16, CHO-17 and INF-01 keep A despite concerns that their field studies may not be independent (2026-11-11).
7. **No special rule for authors with integrity concerns** (Ariely, Guéguen): their non-retracted papers can be used as normal, with a flag in `verification.outstanding`. Retracted papers are never support (2026-11-11).
8. **"Jakob's law" (ATT-09) and "Double Jeopardy" (RET-60) stay in the catalog** (2026-11-11).
9. **Grade D** also covers popular claims with no scholarly support, on the watchlist (e.g. NEU-10 mirror-neuron marketing) (2026-11-11).
10. **Peer-reviewed ACM HCI conferences** (e.g. MobileHCI, SIGDOC) count as Tier 1 (2026-11-11).
