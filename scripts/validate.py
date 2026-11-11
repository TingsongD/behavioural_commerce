#!/usr/bin/env python3
"""Validate principle records against the curation rules.

Usage:
  python3 scripts/validate.py                 # all records in data/principles and data/excluded
  python3 scripts/validate.py data/principles/PRC-01.json [...]
  python3 scripts/validate.py --audit-numbers # also check that quoted numbers appear in cached abstracts

Exit code 1 if any ERROR is found. WARNINGs do not fail.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = {"Commerce & marketing", "Personal finance", "Health", "Public policy & prosocial",
            "Neuroscience", "General / lab psychology", "Replication watchlist"}
GRADES = {"A", "B", "C", "D"}
PROVENANCE = {"verified-fulltext", "verified-abstract", "unverified-memory", "editorial"}
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}.{k}" if path else k)
        yield path, obj
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")


def get(d, dotted):
    for k in dotted.split("."):
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def validate_principle(rec, errors, warns):
    for f in ["id", "naming.display_name", "naming.scientific_name", "classification.section",
              "summary.one_liner", "summary.plain_definition", "summary.technical_definition",
              "why_it_happens.explanation", "classic_study", "key_studies", "evidence.grade",
              "evidence.grade_route", "evidence.grade_for_readers", "references",
              "verification.retraction_checked", "verification.outstanding"]:
        v = get(rec, f)
        if v in (None, "", []) and not (f == "verification.outstanding" and v == []):
            errors.append(f"missing field: {f}")
    sec = get(rec, "classification.section")
    if sec and sec not in SECTIONS:
        errors.append(f"bad section: {sec}")
    g = get(rec, "evidence.grade")
    if g and g not in GRADES:
        errors.append(f"bad grade: {g}")
    if g == "D" and sec != "Replication watchlist":
        warns.append("grade D but not in 'Replication watchlist' section")
    refs = rec.get("references") or []
    ref_dois = set()
    tier1 = 0
    for r in refs:
        doi, isbn = (r.get("doi") or "").lower(), r.get("isbn")
        if doi:
            if not DOI_RE.match(doi):
                errors.append(f"malformed DOI in references: {doi}")
            ref_dois.add(doi)
        elif not isbn:
            errors.append(f"reference without DOI or ISBN: {r.get('apa', '')[:60]}")
        if r.get("tier") not in (1, 2, 3):
            errors.append(f"reference tier must be 1, 2 or 3 (3 = preprint/working paper, supporting only): {doi or isbn}")
        if r.get("tier") == 1 and doi:
            tier1 += 1
        if r.get("retracted") is True and r.get("role") not in ("retracted-original", "retracted"):
            errors.append(f"retracted reference used as support: {doi}")
        if "verified_by_tool" not in r:
            warns.append(f"reference missing verified_by_tool flag: {doi or isbn}")
        elif r.get("verified_by_tool") is not True and doi:
            errors.append(f"reference DOI not verified by scripts/oa.py: {doi}")
    if tier1 == 0:
        errors.append("gate fail: no Tier 1 reference with DOI")
    # every DOI mentioned anywhere must be in references
    for path, node in walk(rec):
        if not isinstance(node, dict):
            continue
        for key in ("doi", "citation_doi"):
            vals = node.get(key)
            if path.startswith("references"):
                continue
            for d in (vals if isinstance(vals, list) else [vals] if vals else []):
                if isinstance(d, str) and d.lower() not in ref_dois:
                    errors.append(f"{path}.{key} cites DOI not in references: {d}")
        p = node.get("provenance")
        if p is not None and p not in PROVENANCE:
            errors.append(f"{path}: bad provenance '{p}'")
    for path, node in walk(rec.get("by_the_numbers") or []):
        if isinstance(node, dict) and node.get("provenance") == "unverified-memory":
            errors.append(f"by_the_numbers{path}: unverified-memory fact in quotable numbers")
    if len(rec.get("key_studies") or []) < 2:
        warns.append("fewer than 2 key_studies")
    if not rec.get("myths_and_misconceptions"):
        warns.append("no myths_and_misconceptions")


def validate_excluded(rec, errors, warns):
    for f in ["id", "term", "decision", "reason"]:
        if not rec.get(f):
            errors.append(f"missing field: {f}")
    if rec.get("decision") not in ("excluded", "merged", "not-a-term"):
        errors.append(f"bad decision: {rec.get('decision')}")
    if rec.get("decision") == "merged" and not rec.get("merged_into"):
        errors.append("merged record needs merged_into")


def audit_numbers(rec, warns):
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import oa  # noqa
    for path, node in walk(rec):
        if not isinstance(node, dict) or node.get("provenance") != "verified-abstract":
            continue
        text = " ".join(str(node.get(k, "")) for k in ("fact", "finding", "reality", "condition"))
        nums = set(re.findall(r"\d[\d,]*\.?\d*", text))
        nums = {n.rstrip(".,") for n in nums if len(n.rstrip(".,")) >= 2}
        dois = node.get("doi") or node.get("citation_doi")
        dois = dois if isinstance(dois, list) else [dois] if dois else []
        if not nums or not dois:
            continue
        abstracts = []
        for d in dois:
            try:
                abstracts.append((oa.check(d).get("abstract") or ""))
            except Exception:
                pass
        blob = " ".join(abstracts).replace(",", "")
        missing = [n for n in nums if n.replace(",", "") not in blob]
        if missing and blob.strip():
            warns.append(f"{path}: numbers not found in abstract {missing}")


def main(argv):
    audit = "--audit-numbers" in argv
    files = [a for a in argv[1:] if not a.startswith("--")]
    if not files:
        files = sorted(glob.glob(os.path.join(ROOT, "data/principles/*.json")) +
                       glob.glob(os.path.join(ROOT, "data/excluded/*.json")))
    total_err = 0
    ids = {}
    for f in files:
        errors, warns = [], []
        try:
            rec = json.load(open(f))
        except Exception as e:
            print(f"ERROR {f}: invalid JSON: {e}")
            total_err += 1
            continue
        if rec.get("id") in ids:
            errors.append(f"duplicate id with {ids[rec['id']]}")
        ids[rec.get("id")] = f
        if "/excluded/" in f:
            validate_excluded(rec, errors, warns)
        else:
            validate_principle(rec, errors, warns)
            if audit:
                audit_numbers(rec, warns)
        for e in errors:
            print(f"ERROR {os.path.relpath(f, ROOT)}: {e}")
        for w in warns:
            print(f"WARN  {os.path.relpath(f, ROOT)}: {w}")
        total_err += len(errors)
    print(f"\n{len(files)} files checked, {total_err} errors")
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
