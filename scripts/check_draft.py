#!/usr/bin/env python3
"""Lint one or more chapter drafts without building the whole ebook.

  python3 scripts/check_draft.py book/drafts/07-ch07-*.md

Checks: footnotes used but undefined, defined but unused, defined twice; leftover ‡ markers;
entry IDs visible outside HTML comments; and that every ## section has its entry-ID comment.
"""
import re, sys

FAM = r"(?:INF|VAL|HEU|PRC|CHO|SOC|CMP|MOT|TIM|ATT|EMO|PER|SEN|NEU|TRU|RET)-\d{2}"
bad = 0
for path in sys.argv[1:]:
    txt = open(path, encoding="utf-8").read()
    body = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    refs = set(re.findall(r"\[\^([^\]\s]+)\](?!:)", body))
    defs = re.findall(r"^\[\^([^\]\s]+)\]:", body, re.M)
    probs = [f"undefined footnote {x}" for x in sorted(refs - set(defs))]
    probs += [f"unused footnote {x}" for x in sorted(set(defs) - refs)]
    probs += [f"footnote defined twice {x}" for x in sorted({d for d in defs if defs.count(d) > 1})]
    stats = re.findall(r"\b(?:r|d|g|dz|OR|SMD|R²|β)\s?=\s?[−-]?\.?\d", re.sub(r"^\[\^[^\]]+\]:.*$", "", body, flags=re.M))
    if stats:
        probs.append(f"effect-size statistic in reader text ({len(stats)}x): put it in plain words")
    if "‡" in body:
        probs.append("‡ marker left in text")
    probs += [f"visible entry ID {x}" for x in sorted(set(re.findall(r"\b" + FAM + r"\b", body)))]
    notes = []
    lines = txt.splitlines()
    for i, l in enumerate(lines):
        if l.startswith("## ") and not l.startswith("## The Takeaways") and i + 1 < len(lines):
            nxt = lines[i + 1].strip()
            if not re.match(r"<!--\s*" + FAM + r"\s*-->", nxt) and "chapter" not in l.lower():
                notes.append(f"section without entry-ID comment (fine for openers/closers): {l[3:60]}")
    words = len(re.sub(r"^\[\^[^\]]+\]:.*$", "", body, flags=re.M).split())
    print(f"{path}: ~{words:,} words, {len(refs)} footnotes, {len(probs)} problems")
    for p in probs:
        print("  PROBLEM", p)
    for n in notes:
        print("  note", n)
    bad += len(probs)
sys.exit(1 if bad else 0)
