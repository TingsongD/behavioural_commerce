# Behavioural Commerce

A verified knowledge base of behavioural-science principles behind commerce, built to support writing a consumer book. Every term is backed by peer-reviewed research or scholarly books, every reference has been checked against Crossref and OpenAlex, and every fact carries a note on how it was verified.

## Start here

- **[The catalog](docs/catalog/README.md)**: all admitted terms, grouped by domain section, with evidence grades. Each term has its own page with the classic study, key studies, quotable numbers, myths, reader tips and full references.
- [Excluded terms](docs/catalog/excluded.md) · [Replication watchlist](docs/catalog/watchlist.md) · [Ethics & regulation](docs/catalog/ethics.md) · [Fact-check queue](docs/catalog/fact-check-queue.md)
- [`data/catalog.csv`](data/catalog.csv): a one-row-per-term spreadsheet view.
- [Decisions log](docs/open-decisions.md) · [Independent audit](docs/audit-report.md)

**Current state (2026-11-29):** 317 terms (32 A, 214 B, 63 C, 8 D) backed by 1,479 unique references, all checked against Crossref/OpenAlex, EuropePMC, and Unpaywall. A further 20 terms were excluded or merged, and 58 gap-sweep candidates rejected. All 911 pre-publication fact-check items have been reconciled (`0` open items remaining; per-item audit trail preserved in `verification.resolved_notes`).

## Writing the book

**[`book/`](book/README.md)** is the book workspace:
- an editable chapter outline (20 chapters in 9 parts, covering all 317 entries)
- a generated research manuscript with footnoted citations, exported as Word and EPUB
- a style guide
- a readiness report per entry
- a `drafts/` folder for your own prose, enriched with 23 summary data tables and 22 original figures (`scripts/build_figures.py`)

Rebuild with `python3 scripts/build_book.py --export` and `python3 scripts/build_ebook.py`.

## How it's built

| Path | What |
|---|---|
| `data/principles/*.json` | One research record per term (the source of truth) |
| `data/excluded/*.json` | Rejected, merged and not-a-term entries, each with a reason |
| `data/triage.json` | The triage decision for every term in the v0.1 catalog |
| `data/watchlist.json`, `data/ethics.json` | Replication watchlist and dark-pattern/regulation data |
| `docs/curation-plan.md` | Source policy, inclusion gate, grading rubric |
| `docs/research-guide.md` | How to research and write a record |
| `scripts/oa.py` | Crossref/OpenAlex lookup: DOI resolution, retraction notices, abstracts, meta-analysis search |
| `scripts/validate.py` | Schema and rule checks (`--audit-numbers` checks quoted numbers against abstracts) |
| `scripts/build_catalog.py` | Generates `docs/catalog/` and `data/catalog.csv` from the JSON |
| `docs/archive/principles-catalog-v0.1.md` | The original unverified v0.1 list |

After editing any record:

```bash
python3 scripts/validate.py --audit-numbers
python3 scripts/build_catalog.py
```

## Evidence grades

| Grade | Meaning |
|---|---|
| A | Strong: a meta-analysis that survives bias correction plus field evidence, or ≥2 large consistent field studies |
| B | Solid but context-dependent |
| C | Mixed or contested |
| D | Failed replication or retracted (replication watchlist) |
