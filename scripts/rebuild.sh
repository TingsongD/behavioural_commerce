#!/usr/bin/env bash
# Rebuild every generated file after editing records, the outline or drafts. Run before committing.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate.py | tail -1
python3 scripts/build_catalog.py
python3 scripts/build_book.py --export
python3 scripts/build_ebook.py || echo "(ebook build reported problems; see above)"
