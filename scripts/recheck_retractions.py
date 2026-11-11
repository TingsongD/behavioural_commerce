#!/usr/bin/env python3
"""Re-check every reference in the catalog for new retractions, bypassing the cache.

  python3 scripts/recheck_retractions.py

Run this just before the manuscript goes to print. It reports any reference that is now
retracted (or has a new correction or expression-of-concern notice) and which entries use it.
Takes a while: it makes about three API calls per reference.
"""
import glob, json, os, sys
os.environ["OA_NO_CACHE"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oa  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
uses = {}
for f in glob.glob(os.path.join(ROOT, "data/principles/*.json")):
    r = json.load(open(f))
    for x in r.get("references", []):
        if x.get("doi"):
            uses.setdefault(x["doi"].lower(), []).append((r["id"], bool(x.get("retracted"))))
problems = 0
for i, (doi, used) in enumerate(sorted(uses.items()), 1):
    try:
        rec = oa.check(doi)
    except Exception as e:
        print(f"ERROR {doi}: {e}")
        continue
    known = any(k for _, k in used)
    if rec.get("retracted") and not known:
        problems += 1
        print(f"NEWLY RETRACTED {doi} used by {', '.join(u for u, _ in used)}")
    other = [n for n in rec.get("notices", []) if (n.get("type") or "").lower() not in ("retraction", "removal", "withdrawal")]
    if other:
        print(f"notice {doi}: {', '.join(n.get('type') or '?' for n in other)} (used by {', '.join(u for u, _ in used)})")
    if i % 100 == 0:
        print(f"... {i}/{len(uses)} checked", file=sys.stderr)
print(f"\n{len(uses)} references checked; {problems} newly retracted")
sys.exit(1 if problems else 0)
