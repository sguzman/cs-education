#!/usr/bin/env python3
"""Check the companion edition's navigation and shared working papers."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "learning/T76-rust-backend"
EDITION = ROOT / "learning/T76-rust-backend-victorian"
FENCES = re.compile(r"^\x60{3}[^\n]*\n.*?^\x60{3}", re.MULTILINE | re.DOTALL)
TABLES = re.compile(r"(?:^\|[^\n]*\n)+", re.MULTILINE)
errors = []
chapters = sorted(ORIGINAL.glob("[0-9][0-9]-*.md"))
companions = sorted(EDITION.glob("[0-9][0-9]-*.md"))
if len(chapters) != 26 or [p.name for p in chapters] != [p.name for p in companions]:
    errors.append("The editions must contain the same 26 numbered chapters")
index = (EDITION / "README.md").read_text(encoding="utf-8")
for i, original in enumerate(chapters):
    companion = EDITION / original.name
    if not companion.is_file():
        continue
    old = original.read_text(encoding="utf-8")
    new = companion.read_text(encoding="utf-8")
    for label, pattern in (("code fences", FENCES), ("tables", TABLES)):
        if pattern.findall(old) != pattern.findall(new):
            errors.append(f"{original.name}: {label} differ from the contemporary edition")
    for target in [original.name, "README.md"]:
        if f"]({target})" not in index and target != "README.md":
            errors.append(f"{original.name}: missing from edition index")
    if f"](../T76-rust-backend/{original.name})" not in new:
        errors.append(f"{original.name}: missing contemporary cross-link")
    expected = ["README.md"]
    if i:
        expected.append(chapters[i - 1].name)
    if i + 1 < len(chapters):
        expected.append(chapters[i + 1].name)
    for target in expected:
        if new.count(f"]({target})") < 2:
            errors.append(f"{original.name}: missing repeated navigation to {target}")
    if "## Authorities and related examples" not in new:
        errors.append(f"{original.name}: missing references section")
if "](../T76-rust-backend/README.md)" not in index:
    errors.append("Missing link back to contemporary index")
if "](../T76-rust-backend-victorian/README.md)" not in (ORIGINAL / "README.md").read_text(encoding="utf-8"):
    errors.append("Missing link from contemporary index")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"OK: {len(chapters)} Victorian chapters, shared code and tables, navigation and edition links")
