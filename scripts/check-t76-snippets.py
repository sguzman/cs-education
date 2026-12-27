#!/usr/bin/env python3
"""Compile self-contained Rust fences in the T76 reading unit independently."""

import argparse
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UNIT = ROOT / "learning" / "T76-rust-backend"
FENCE = re.compile(r"^```(rust[^\n]*)\n(.*?)^```\s*$", re.MULTILINE | re.DOTALL)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="list snippets without compiling")
    args = parser.parse_args()
    checked = 0
    skipped = 0
    with tempfile.TemporaryDirectory(prefix="t76-snippets-") as tmp:
        for chapter in sorted(UNIT.glob("[0-9][0-9]-*.md")):
            for number, match in enumerate(FENCE.finditer(chapter.read_text()), 1):
                language, source = match.groups()
                if language.strip() == "rust,ignore":
                    skipped += 1
                    continue
                if language.strip() != "rust":
                    raise SystemExit(f"Unrecognized fence {language} in {chapter.name}")
                name = f"chapter_{chapter.name[:2]}_snippet_{number}"
                checked += 1
                print(f"{chapter.name} · snippet {number}", flush=True)
                if args.list:
                    continue
                source_path = Path(tmp) / f"{name}.rs"
                source_path.write_text(source)
                subprocess.run(
                    ["rustc", "--edition=2021", "--crate-type=lib", "--emit=metadata",
                     "-A", "dead_code", str(source_path), "--out-dir", tmp],
                    check=True,
                )
    if not checked:
        raise SystemExit("No self-contained Rust snippets found")
    verb = "listed" if args.list else "compiled"
    print(f"{checked} self-contained snippets {verb}; {skipped} schematic snippets skipped")


if __name__ == "__main__":
    main()
