#!/usr/bin/env python3
"""Citation verification helper (Crossref + OpenAlex).

Usage:
  python3 scripts/oa.py resolve "Thomas Morwitz 2005 left-digit effect price cognition"
  python3 scripts/oa.py check 10.1086/429600 [more DOIs...]
  python3 scripts/oa.py search "left-digit bias" [--meta] [--n 10] [--since 2010]
  python3 scripts/oa.py notices 10.1086/429600      # retraction / correction notices

All output is JSON on stdout. Responses are cached in .cache/oa/ (gitignored).
The OpenAlex API key is injected by the environment's network proxy; no key is needed here.
"""
import hashlib, json, os, re, sys, tempfile, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "oa")
UA = "behavioural-commerce-catalog/0.2 (research tooling)"


def _get(url, retries=5):
    os.makedirs(CACHE, exist_ok=True)
    key = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".json")
    if os.path.exists(key) and not os.environ.get("OA_NO_CACHE"):
        with open(key) as f:
            return json.load(f)
    delay = 2
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=45) as r:
                data = json.load(r)
            fd, tmp = tempfile.mkstemp(dir=CACHE)
            with os.fdopen(fd, "w") as f:
                json.dump(data, f)
            os.replace(tmp, key)
            return data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == retries - 1:
                raise
        except Exception:
            if attempt == retries - 1:
                raise
        time.sleep(delay)
        delay *= 2


def norm_doi(d):
    d = d.strip()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d, flags=re.I)
    return d.lower()


def _abstract_from_openalex(w):
    inv = w.get("abstract_inverted_index")
    if not inv:
        return None
    pos = sorted((p, word) for word, ps in inv.items() for p in ps)
    return " ".join(word for _, word in pos)


def _clean(s):
    return " ".join(re.sub(r"<[^>]+>", " ", s).split()) if s else None


def _safe_get(url):
    try:
        return _get(url, retries=3)
    except urllib.error.HTTPError as e:
        if e.code in (400, 403, 414):
            return None
        raise


def crossref(doi):
    d = _safe_get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe=""))
    if not d:
        d = _safe_get("https://api.crossref.org/works?" + urllib.parse.urlencode({"filter": f"doi:{doi}", "rows": 1}))
        items = (d or {}).get("message", {}).get("items", [])
        return items[0] if items else None
    return d["message"]


def openalex(doi):
    w = _safe_get("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi, safe=""))
    if not w:
        d = _safe_get("https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": f"doi:{doi}", "per-page": 1}))
        res = (d or {}).get("results", [])
        w = res[0] if res else None
    return w


def notices(doi):
    d = _safe_get("https://api.crossref.org/works?" + urllib.parse.urlencode(
        {"filter": f"updates:{doi}", "rows": 20, "select": "DOI,title,update-to,type"}))
    out = []
    for it in (d or {}).get("message", {}).get("items", []):
        for u in it.get("update-to", []):
            if norm_doi(u.get("DOI", "")) == doi:
                n = {"notice_doi": it["DOI"], "type": u.get("type"), "label": u.get("label")}
                if n not in out:
                    out.append(n)
    return out


def check(doi):
    doi = norm_doi(doi)
    cr = crossref(doi)
    oa = openalex(doi)
    if not cr and not oa:
        return {"doi": doi, "resolves": False}
    rec = {"doi": doi, "resolves": True}
    if cr:
        rec.update({
            "title": (cr.get("title") or [""])[0],
            "authors": [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in cr.get("author", [])],
            "year_issued": (cr.get("issued", {}).get("date-parts") or [[None]])[0][0],
            "year_print": ((cr.get("published-print") or {}).get("date-parts") or [[None]])[0][0],
            "venue": (cr.get("container-title") or [""])[0],
            "volume": cr.get("volume"), "issue": cr.get("issue"), "pages": cr.get("page"),
            "type": cr.get("type"), "publisher": cr.get("publisher"),
            "cited_by_crossref": cr.get("is-referenced-by-count"),
        })
    src = ((oa or {}).get("primary_location") or {}).get("source") or {}
    rec.update({
        "openalex_id": (oa or {}).get("id"),
        "is_retracted_openalex": (oa or {}).get("is_retracted"),
        "source_type": src.get("type"),
        "source_is_core": src.get("is_core"),
        "open_access": ((oa or {}).get("open_access") or {}).get("is_oa"),
        "oa_url": ((oa or {}).get("open_access") or {}).get("oa_url"),
        "cited_by_openalex": (oa or {}).get("cited_by_count"),
    })
    if not rec.get("title") and oa:
        rec["title"] = oa.get("title")
        rec["year_issued"] = oa.get("publication_year")
        rec["venue"] = src.get("display_name")
        rec["authors"] = [a["author"]["display_name"] for a in oa.get("authorships", [])]
    rec["notices"] = notices(doi)
    rec["retracted"] = bool(rec["is_retracted_openalex"]) or any(
        (n.get("type") or "").lower() in ("retraction", "removal", "withdrawal") for n in rec["notices"])
    rec["abstract"] = _abstract_from_openalex(oa or {}) or _clean((cr or {}).get("abstract"))
    rec["abstract_source"] = ("openalex" if (oa or {}).get("abstract_inverted_index")
                              else ("crossref" if (cr or {}).get("abstract") else None))
    return rec


def resolve(q, n=6):
    d = _get("https://api.crossref.org/works?" + urllib.parse.urlencode({
        "query.bibliographic": q, "rows": n,
        "select": "DOI,title,author,issued,container-title,type,is-referenced-by-count"}))
    out = []
    for w in (d or {}).get("message", {}).get("items", []):
        out.append({
            "doi": w["DOI"].lower(), "title": (w.get("title") or [""])[0],
            "authors": [a.get("family", "") for a in w.get("author", [])],
            "year": (w.get("issued", {}).get("date-parts") or [[None]])[0][0],
            "venue": (w.get("container-title") or [""])[0], "type": w.get("type"),
            "cited_by": w.get("is-referenced-by-count")})
    return out


def search(q, n=10, meta=False, since=None):
    params = {"search": q, "per-page": n}
    filters = []
    if meta:
        filters.append("title.search:meta-analysis|meta-analytic|systematic review|replication")
    if since:
        filters.append(f"from_publication_date:{since}-01-01")
    if filters:
        params["filter"] = ",".join(filters)
    d = _get("https://api.openalex.org/works?" + urllib.parse.urlencode(params))
    out = []
    for w in (d or {}).get("results", []):
        src = ((w.get("primary_location") or {}).get("source") or {})
        out.append({
            "doi": norm_doi(w["doi"]) if w.get("doi") else None, "title": w.get("title"),
            "year": w.get("publication_year"), "venue": src.get("display_name"),
            "is_core": src.get("is_core"), "type": w.get("type"),
            "cited_by": w.get("cited_by_count"), "retracted": w.get("is_retracted"),
            "authors": [a["author"]["display_name"] for a in w.get("authorships", [])][:6]})
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    cmd = argv[1]
    if cmd == "check":
        res = [check(d) for d in argv[2:]]
    elif cmd == "resolve":
        res = resolve(" ".join(argv[2:]))
    elif cmd == "notices":
        res = {d: notices(norm_doi(d)) for d in argv[2:]}
    elif cmd == "search":
        args = argv[2:]
        meta = "--meta" in args
        n = int(args[args.index("--n") + 1]) if "--n" in args else 10
        since = args[args.index("--since") + 1] if "--since" in args else None
        words = [a for i, a in enumerate(args) if not a.startswith("--")
                 and (i == 0 or args[i - 1] not in ("--n", "--since"))]
        res = search(" ".join(words), n=n, meta=meta, since=since)
    else:
        print(__doc__)
        return 1
    try:
        json.dump(res, sys.stdout, indent=1, ensure_ascii=False)
        print()
    except BrokenPipeError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
