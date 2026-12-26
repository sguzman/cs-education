#!/usr/bin/env python3
"""Check generated local links and HTML IDs without contacting external sites."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for attr in ("href", "src"):
            if attr in attrs:
                self.links.append(attrs[attr])

root = Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()
pages = {}
for path in root.rglob("*.html"):
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    pages[path] = page
errors = []
for path, page in pages.items():
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc or link.startswith("data:"):
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        if target.is_dir():
            target = target / "index.html"
        if not target.is_relative_to(root) or not target.exists():
            errors.append(f"{path.relative_to(root)}: {link}")
        # Some original GitHub anchors have different slug rules. Report them
        # separately rather than silently rewriting the source document.
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f"{path.relative_to(root)}: missing anchor {link}")
if errors:
    print("\n".join(errors[:60]))
    print(f"{len(errors)} broken local links or anchors")
    sys.exit(1)
print(f"OK: {len(pages)} HTML pages and local links")
