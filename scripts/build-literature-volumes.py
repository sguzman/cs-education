#!/usr/bin/env python3
"""Build complete Markdown volumes from the learning series, or check for drift."""
from __future__ import annotations

import argparse
from collections import Counter
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "learning"
OUTPUT = "COMPLETE.md"
HEADING = re.compile(r"^( {0,3})(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
LINK = re.compile(r"(!?\[[^\]\n]*\])\(([^)\n]+)\)")


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*_`]", "", text).strip()


def slug(text):
    return re.sub(r"\s", "-", re.sub(r"[^\w\-\s]", "", re.sub(r"<[^>]*>", "", text).lower().strip()))


def anchor(title, counts):
    base = slug(plain(title))
    number = counts[base]
    counts[base] += 1
    return base if not number else f"{base}-{number}"


def lines_outside_fences(text):
    """Yield lines with a flag for Markdown syntax outside fenced code."""
    fence = None
    for line in text.splitlines():
        match = FENCE.match(line)
        if fence:
            yield line, False
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
            yield line, False
        else:
            yield line, True


def series_dirs():
    return sorted(p for p in LEARNING.iterdir() if p.is_dir() and (p / "README.md").is_file())


def sources(directory):
    files = [p for p in directory.rglob("*.md") if p != directory / OUTPUT]
    index = directory / "README.md"
    chapters = sorted(p for p in files if p.parent == directory and re.match(r"^\d{2,}-", p.name))
    rest = sorted(set(files) - set(chapters) - {index}, key=lambda p: (p.parent != directory, p.as_posix()))
    return [index, *chapters, *rest], len(chapters)


def first_title(text, fallback):
    for line, syntax in lines_outside_fences(text):
        match = HEADING.match(line) if syntax else None
        if match and len(match[2]) == 1:
            return plain(match[3])
    return fallback


def make_volume(directory):
    paths, chapter_count = sources(directory)
    texts = {p: p.read_text(encoding="utf-8") for p in paths}
    title = first_title(texts[paths[0]], directory.name)
    wrappers = {}
    for i, path in enumerate(paths):
        if i == 0:
            wrappers[path] = "Reading index"
        elif i <= chapter_count:
            number = re.match(r"^(\d{2,})-", path.name)[1]
            wrappers[path] = f"Chapter {number}"
        else:
            wrappers[path] = f"Appendix {i - chapter_count:02}"

    # Calculate the same heading IDs as the site, in their final document order.
    counts = Counter()
    volume_title = title + " · Complete volume"
    volume_anchor = anchor(volume_title, counts)
    anchor("Volume contents", counts)
    wrapper_anchors, heading_anchors = {}, {}
    for path in paths:
        wrapper_anchors[path] = anchor(wrappers[path], counts)
        original_counts = Counter()
        heading_anchors[path] = {}
        for line, syntax in lines_outside_fences(texts[path]):
            match = HEADING.match(line) if syntax else None
            if match:
                old = anchor(match[3], original_counts)
                heading_anchors[path][old] = anchor(match[3], counts)

    def rewrite_link(match, source):
        label, dest = match.groups()
        parts = urlsplit(dest)
        if parts.scheme or parts.netloc:
            return match[0]
        target = (source.parent / unquote(parts.path)).resolve() if parts.path else source
        if target == directory / OUTPUT and not parts.fragment:
            dest = "#" + volume_anchor
        elif target in wrapper_anchors and not parts.query:
            if not parts.fragment:
                dest = "#" + wrapper_anchors[target]
            elif unquote(parts.fragment) in heading_anchors[target]:
                dest = "#" + heading_anchors[target][unquote(parts.fragment)]
            else:
                relative = Path(os.path.relpath(target, directory)).as_posix()
                dest = urlunsplit(("", "", relative, parts.query, parts.fragment))
        elif parts.path:
            relative = Path(os.path.relpath(target, directory)).as_posix()
            dest = urlunsplit(("", "", relative, parts.query, parts.fragment))
        return f"{label}({dest})"

    output = [
        f"# {volume_title}",
        "This complete volume collects the reading index, every chapter and all Markdown appendices and lab notes. "
        "Links between included documents lead to sections of this volume. Linked source files and external references remain available at their original locations.",
        "## Volume contents",
    ]
    toc = []
    for path in paths:
        label = wrappers[path]
        if path != paths[0]:
            name = first_title(texts[path], path.stem)
            if wrappers[path].startswith("Chapter "):
                name = re.sub(r"^\d{2,}\s*[·—–-]\s*", "", name)
            label += " · " + name
        label = label.replace("[", r"\[").replace("]", r"\]")
        toc.append(f"- [{label}](#{wrapper_anchors[path]})")
    output.append("\n".join(toc))
    for path in paths:
        body = []
        for line, syntax in lines_outside_fences(texts[path]):
            if syntax:
                match = HEADING.match(line)
                if match:
                    line = match[1] + "#" * min(6, len(match[2]) + 2) + " " + match[3]
                line = LINK.sub(lambda m: rewrite_link(m, path), line)
            body.append(line)
        output.extend(["---", f"## {wrappers[path]}", "\n".join(body).strip("\n"),
                       "**[Back to volume contents](#volume-contents)**"])
    return "\n\n".join(output) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if any complete volume is missing or out of date")
    args = parser.parse_args()
    directories = series_dirs()
    if not directories:
        raise SystemExit("No learning series found")
    stale = []
    for directory in directories:
        path = directory / OUTPUT
        content = make_volume(directory)
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT))
        else:
            path.write_text(content, encoding="utf-8")
            print(path.relative_to(ROOT))
    if stale:
        print("Out-of-date volumes:\n" + "\n".join(map(str, stale)), file=sys.stderr)
        return 1
    if args.check:
        print(f"OK: {len(directories)} complete volumes match their sources")
    return 0


if __name__ == "__main__":
    sys.exit(main())
