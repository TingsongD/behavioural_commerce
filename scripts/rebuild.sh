#!/usr/bin/env bash
# Rebuild every generated file after editing records, the outline or drafts. Run before committing.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate.py | tail -1
python3 scripts/build_catalog.py
if [ -x /usr/bin/python3 ] && /usr/bin/python3 -c "import matplotlib" 2>/dev/null; then
  /usr/bin/python3 scripts/build_figures.py
elif python3 -c "import matplotlib" 2>/dev/null; then
  python3 scripts/build_figures.py
fi
python3 scripts/build_book.py --export
python3 scripts/build_ebook.py || echo "(ebook build reported problems; see above)"
python3 scripts/check_epub.py || echo "(EPUB pre-flight reported errors; see above)"
