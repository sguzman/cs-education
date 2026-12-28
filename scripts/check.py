#!/usr/bin/env python3
"""Check local Markdown links and catalog references without network access."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "reading/books.md"
errors = []
catalog_text = CATALOG.read_text(encoding="utf-8")
ids = re.findall(r"^\| (B\d{3}) \|", catalog_text, re.MULTILINE)
if len(ids) != len(set(ids)):
    errors.append("Duplicate book IDs in catalog")
known = set(ids)
for path in sorted(ROOT.rglob("*.md")):
    if ".git" in path.parts or path.is_relative_to(ROOT / "_site"):
        continue
    contents = path.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", contents):
        parts = urlsplit(target)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        resolved = (path.parent / unquote(parts.path)).resolve()
        if not resolved.is_relative_to(ROOT) or not resolved.exists():
            errors.append(f"{path.relative_to(ROOT)}: broken link {target}")
    for book_id in set(re.findall(r"\bB\d{3}\b", contents)):
        if book_id not in known:
            errors.append(f"{path.relative_to(ROOT)}: unknown book {book_id}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: local Markdown links and {len(known)} catalog IDs")
