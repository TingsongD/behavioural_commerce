# Test Run: PRC-01 Left-Digit Bias (Charm Pricing)

A single-term trial of the [curation plan](../curation-plan.md) pipeline, for review. The full record is in [`data/principles/PRC-01.json`](../../data/principles/PRC-01.json).

**Run date:** 2026-11-10 · **Sources queried:** Crossref API, OpenAlex API

## Outcome at a glance

| | v0.1 catalog | After test run |
|---|---|---|
| **Gate (§2)** | — | **PASS**: defined in Tier 1, tested in Tier 1, nothing retracted |
| **Section** | Pricing | Commerce & marketing (`commerce-tested`) |
| **Grade** | A | **B** under the strict rubric (see review question 1) |
| **Citations** | 3, from memory | 3 verified + 4 added (1 meta-analysis, 2 large field studies, 1 replication) |
| **Side effect** | — | PRC-32 "Price ending signals" needs a downgrade |

## Step-by-step

### Step 1: Resolve citations to DOIs and match metadata

| Citation in v0.1 | DOI found | Authors / year / venue match? |
|---|---|---|
| Thomas & Morwitz (2005) | `10.1086/429600` | ✅ JCR 32(1), 54–64 |
| Anderson & Simester (2003) | `10.1023/a:1023581927405` | ✅ QME 1(1), 93–110 |
| Lacetera, Pope & Sydnor (2012) | `10.1257/aer.102.5.2206` | ✅ AER 102(5), 2206–2236 |

Crossref's search also returned look-alikes that have to be rejected: a 2004 PsycEXTRA conference abstract with almost the same title as Thomas & Morwitz, and an SSRN working paper titled *"Penny Wise, Dollar Foolish"*. **Lesson: matching on DOI type, venue and year is essential. A title match alone isn't enough.**

### Step 2: Check the venue

All three are journal articles, and OpenAlex flags each journal as a "core" source. OpenAlex can't confirm Web of Science or Scopus indexing directly; see review question 3.

### Step 3: Check for retractions

None of the three is retracted (OpenAlex `is_retracted = false`, and Crossref shows no retraction or correction notice on any of them).

### Step 4: Check that each source supports the claim

- **Thomas & Morwitz (2005):** ✅ The abstract confirms the effect, and adds a condition: it occurs *only when the leftmost digit changes*, and also applies to non-price numbers. The definition was updated to say this.
- **Lacetera et al. (2012):** ✅ The abstract confirms it with 22 million used-car transactions.
- **Anderson & Simester (2003):** ⚠️ Neither database has an abstract. The title confirms these were field experiments, but **the finding isn't verified yet**. It needs a full-text read.

### Step 5: Find the best evidence and grade

The search found evidence that wasn't in v0.1:

| New source | Design | Finding |
|---|---|---|
| **Troll et al. (2023)**, *J. Consumer Psychology* 34(2) | **Preregistered meta-analysis**, k = 69 studies, N = 40,541 | Purchase g = **0.13** [0.01, 0.25]; price image g = 0.28; price underestimation g = 0.67; **perceived quality g = 0.00**. "Small and highly heterogeneous"; **bias-corrected effects are smaller and at times non-significant** |
| **List, Muir, Pope & Sun (2023)**, *Rev. Econ. Studies* 90(6) | Field experiment, 21M Lyft passengers | About half of the demand curve's slope occurs right at dollar thresholds |
| **Strulov-Shlain (2023)**, *Rev. Econ. Studies* 90(5) | Scanner data, 3,500 products, 25 chains | A 1¢ rise from .99 acts like a >20¢ rise |
| Park & Lee (2025), *Marketing Letters* | Replication + extension | Replicates Thomas & Morwitz |

**Applying the rubric (§3):** an A needs "a meta-analysis with a significant effect *after bias correction* + a field study". The meta-analysis is significant overall, but its bias-corrected effects are "at times non-significant", so **strictly this is a B**. That's despite three very large field studies pointing the same way.

**Side effect found:** the meta-analysis finds **no effect of price endings on perceived quality**. That undercuts entry **PRC-32** ("`.00` signals quality"), which should be downgraded or narrowed.

## What the run taught us about the pipeline

1. **It works.** Steps 1–3 fully automated in seconds per citation using Crossref.
2. **OpenAlex rate limit:** keyless access shares a daily budget per IP address, and that budget was used up mid-run. **A full run needs a free OpenAlex API key**, saved as a secret on the environment (it goes to OpenAlex only, never in the repo). Crossref alone can cover steps 1–3; OpenAlex adds retraction flags, abstracts and better search.
3. **Abstracts are often missing** (2 of 3 here, mainly from older papers and Springer). Step 4 will need full-text access or a manual read for maybe a third of citations.
4. **Step 5 adds real value:** it found a 2023 meta-analysis and two 2023 field studies that change both this entry's grade and another entry.
5. **Time:** about 10 minutes of tool time for one term, most of it in step 5. Steps 1–3 for 273 terms can be batched. Steps 4–5 are the slow part, so plan on agent passes plus human spot-checks.

## Questions for your review

1. **Rubric: should huge field experiments count toward an A?** As written, a lab meta-analysis whose bias-corrected effect is weak caps the term at B, even with field experiments of 21M people. One option is to add *"or ≥2 independent large-scale field experiments with consistent results"* as an alternative route to A. With that change, PRC-01 would be an **A**.
2. **The term's name:** "Left-digit bias" is now the main name, with "charm pricing" as an alias, since that's the term the scientific literature uses. Do you agree?
3. **Venue check:** OpenAlex's "core source" flag stands in for Web of Science or Scopus indexing, which isn't freely queryable. Is that acceptable, or should the venue lists be checked manually?
4. **Is the level of detail in the JSON record right**, too much, or too little?

---

## Update after owner review (2026-11-10)

| Question | Decision | Effect on PRC-01 |
|---|---|---|
| 1. Field route to A | Approved: "≥2 independent large-scale field studies with consistent results" is now Route 2 in §3 | Grade back to **A** (via Route 2) |
| 2. Naming | Reader-friendly name first, because the catalog will feed a consumer book | `display_name` "Charm Pricing"; `scientific_name` "Left-digit bias" |
| 3. Venue check | The OpenAlex core-source flag is accepted | No change |
| 4. Detail | Make each entry richer for book writing | Record rebuilt as schema v0.2: study stories, quotable numbers, myths, boundary conditions, reader tips, and a provenance flag on every fact |

**OpenAlex key:** saved on the `behavioural_commerce` environment; it was tested and works.

**Full-text access:** of the 7 references, only the meta-analysis is open access, and its host isn't on the network allowlist. So the richer fields are currently verified from **abstracts only**. Four checks are outstanding; they're listed in the record's `verification.outstanding`, and the most important is the unverified Anderson & Simester "$39 vs $34/$44" story.
