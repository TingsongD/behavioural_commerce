# Research Guide for Building Principle Records

This guide is for anyone (human or agent) writing records in `data/principles/`. It puts [`curation-plan.md`](curation-plan.md) into practice. The template is [`data/principles/PRC-01.json`](../data/principles/PRC-01.json): match its structure and depth.

The records will be used to **write and publish a consumer book**. Accuracy beats completeness: a short, true record is better than a rich, wrong one.

## Inputs

- `data/triage.json`: one entry per v0.1 term, with its `decision`, `section_hint`, v0.1 sources, and `merged_from` (terms to absorb as aliases).
- `docs/archive/principles-catalog-v0.1.md`: the original catalog, for context.

## Tools (use them; don't rely on memory for bibliographic facts)

```bash
python3 scripts/oa.py resolve "Kahneman Tversky 1979 prospect theory analysis of decision under risk"   # find a DOI
python3 scripts/oa.py check 10.2307/1914185 [more DOIs]   # metadata, retraction status, core source, OA, abstract
python3 scripts/oa.py search "default effect choice architecture" --meta --n 10           # meta-analyses, reviews, replications
python3 scripts/oa.py search "left-digit bias field experiment" --since 2015 --n 10
python3 scripts/validate.py data/principles/XXX-NN.json --audit-numbers
```

- Results are cached. Make search queries **specific**: name the effect and the domain (e.g. "anchoring effect willingness to pay", not "anchoring").
- Crossref's `resolve` returns look-alikes. Match on **authors + year + venue + type** (`journal-article`), not on title alone.
- If a classic source has no DOI (e.g. a pre-1950 article or a book), use the earliest DOI'd source that defines or tests the term. Books can be cited with an `isbn` and `tier: 2`, but every record still needs ≥1 Tier 1 DOI. Preprints and working papers (SSRN, NBER, PsyArXiv) use `tier: 3`: they are supporting evidence only and never count toward the gate or the grade.

## Hard rules

1. **Every reference must have been run through `oa.py check`** in this session. Set `"verified_by_tool": true` only then. Never write a DOI you haven't checked.
2. **Copy bibliographic details** (authors, year, volume, issue, pages) **from `check` output**, not from memory. Use the print year if there is one, otherwise the issued year.
3. **Never use a retracted paper as support** (`"retracted": true` in `check` output). Retracted findings may appear only in `myths_and_misconceptions`, as a myth, with `"role": "retracted"` on the reference.
4. **Provenance on every factual claim:**
   - `verified-abstract`: the claim is directly supported by the abstract text returned by `check`. Numbers must appear in that abstract.
   - `verified-fulltext`: only if you actually read the full text (an open-access PDF you could fetch).
   - `unverified-memory`: anything from your background knowledge that you could not confirm. **Never put these in `by_the_numbers`.** Add each one to `verification.outstanding`.
   - `editorial`: framing, advice or judgment that isn't a research claim.
5. **Gate (curation plan §2):** a term is admitted only if it is defined in a Tier 1/2 source, tested in ≥1 Tier 1 empirical study, and not resting on retracted work. If it fails, write an excluded record instead (see below).
6. **Grade (curation plan §3):**
   - **A, Route 1:** a meta-analysis or multi-lab replication that is significant after bias correction, plus a field study.
   - **A, Route 2:** ≥2 independent large-scale field studies with consistent results.
   - **B:** ≥2 independent supporting studies, or 1 meta-analysis.
   - **C:** mixed replications, or effects that disappear after bias correction.
   - **D:** a failed RRR/multi-lab replication or a retraction. Section = `Replication watchlist`.
   - State the route or reason in `evidence.grade_route`.
7. **Actively search for disconfirming evidence:** failed replications, critiques, re-meta-analyses. If you find it, the grade and `myths_and_misconceptions` must reflect it.
8. **Section:** start from `section_hint`. Use `Commerce & marketing` if there is **any** Tier 1 evidence in a commerce setting (purchases, prices, product choice, retail, e-commerce, advertising, marketing outcomes); otherwise use the domain of the best evidence: `Personal finance`, `Health`, `Public policy & prosocial`, `Neuroscience` or `General / lab psychology`. **Exception:** neuroscience terms (NEU- family, or a brain-imaging/neural mechanism as the core claim) go in `Neuroscience` even with commerce evidence.
9. **Naming:** `display_name` is reader-friendly (it's for a consumer book). `scientific_name` is the term used in the literature. Merged terms (`merged_from`) become aliases, and their v0.1 sources should be considered as references.
10. **Reader-facing blocks** (`in_everyday_life`, `how_businesses_use_it`, `how_to_protect_yourself`) must carry a `type` label saying they are illustrative or advice. Don't present untested tips as proven.
11. **Don't touch files you weren't assigned. Don't run git.**

## Record depth (per term)

- `classic_study`: the founding or defining study, told as a story (who, when, what they did, what they found).
- `key_studies`: **3–5**, preferring a meta-analysis, a large field study or experiment, a commerce application, and a replication or critique.
- `by_the_numbers`: 2–5 quotable facts, each verified from an abstract.
- `when_it_works_and_when_it_doesnt`: boundary conditions with sources.
- `myths_and_misconceptions`: 1–3 items, when there are real ones.
- `evidence.open_questions`: 1–3.
- `references`: everything cited, in APA style, with `doi`, `tier`, `role`, `retracted`, `open_access` and `verified_by_tool`.
- `verification.outstanding`: what a human fact-checker still needs to do (full-text reads, unverified-memory items).
- Write in a clear, warm, non-academic voice for `summary`, `why_it_happens` and `why_it_matters_for_readers`.

## Excluded / merged records (`data/excluded/ID.json`)

```json
{
  "id": "MOT-16",
  "term": "Hook model",
  "decision": "excluded",
  "reason": "Trade book (Eyal 2014) with no Tier 1 empirical test found. Searched: 'hook model habit-forming products'.",
  "searched": ["hook model habit-forming products", "..."],
  "covered_by": ["MOT-07", "MOT-08"],
  "checked": "2026-11-10"
}
```

Use `"decision": "merged"` with `"merged_into": "ID"` for merges, and `"not-a-term"` for meta-notes.

## Finish each record by running the validator

`python3 scripts/validate.py <your files> --audit-numbers` must show **0 errors**. For any number-audit warnings, either fix the claim or explain them in `verification.outstanding` (e.g. "abstract says 'twenty' in words").
