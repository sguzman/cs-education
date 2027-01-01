#!/usr/bin/env python3
"""Build the static Study Catalog site from the repository's source material."""
from __future__ import annotations

import argparse
import html
import hashlib
import json
import posixpath
import re
import shutil
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote, urlsplit, urlunsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "site"
REPO = "https://github.com/sguzman/cs-education/blob/main/"
PUBLIC = ("docs/", "learning/", "reading/", "campaigns/", "assessments/")
TRACK = re.compile(r"\bT\d{2}\b")
MEDIA = {".png", ".svg", ".jpg", ".jpeg", ".webp", ".gif"}
SOURCE = {".py", ".cpp", ".h", ".hpp", ".ll", ".mir", ".s", ".txt", ".sh", ".toml", ".yml"}


def site_assets():
    """Fingerprint assets and rewrite the module import to its matching version."""
    assets = {}
    def add(name, content):
        stem, suffix = name.rsplit(".", 1)
        digest = hashlib.sha256(content).hexdigest()[:16]
        assets[name] = (f"{stem}.{digest}.{suffix}", content)
    add("site.css", (HERE / "assets/site.css").read_bytes())
    add("core.mjs", (HERE / "assets/core.mjs").read_bytes())
    app = (HERE / "assets/app.mjs").read_bytes()
    original = b"./core.mjs"
    if app.count(original) != 1:
        raise ValueError("Expected one core module import in app.mjs")
    app = app.replace(original, ("./" + assets["core.mjs"][0]).encode())
    add("app.mjs", app)
    return assets


ASSETS = site_assets()


def esc(value):
    return html.escape(str(value), quote=True)


def slug(text):
    text = re.sub(r"<[^>]*>", "", text).lower().strip()
    return re.sub(r"\s", "-", re.sub(r"[^\w\-\s]", "", text))


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def write(out, path, content):
    target = out / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def root_prefix(route):
    parent = posixpath.dirname(route) or "."
    rel = posixpath.relpath(".", parent)
    return "" if rel == "." else rel + "/"


def read_route(path):
    return "read/" + str(PurePosixPath(path).with_suffix(".html"))


def volume_for(path, public):
    """Find the complete volume belonging to a learning series."""
    if not path.startswith("learning/"):
        return None
    for parent in PurePosixPath(path).parents:
        candidate = str(parent / "COMPLETE.md")
        if candidate in public and str(parent / "README.md") in public:
            return candidate
    return None


def volume_section(path, volume):
    """Link numbered chapters directly to their place in the complete volume."""
    if path == volume:
        return ""
    if PurePosixPath(path).parent != PurePosixPath(volume).parent:
        return ""
    name = PurePosixPath(path).name
    chapter = re.match(r"^(\d{2,})-", name)
    if chapter:
        return "#chapter-" + chapter[1]
    if name == "README.md":
        return "#reading-index"
    return ""


def table_rows(text):
    for line in text.splitlines():
        if line.startswith("|") and line.endswith("|"):
            yield [cell.strip() for cell in line.strip("|").split("|")]


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*_`]", "", text).strip()


def subject(tid):
    n = int(tid[1:])
    if n == 76:
        return "Role-focused"
    if n == 49:
        return "Genetics"
    if 19 <= n <= 48 or 50 <= n <= 59:
        return "Physics"
    return "Computing"


def public_markdown():
    return sorted(
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*.md")
        if (p.relative_to(ROOT).as_posix().startswith(PUBLIC)
            or p.relative_to(ROOT).as_posix() == "README.md")
        and not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
    )


def asset_route(path):
    suffix = PurePosixPath(path).suffix.lower()
    if not path.startswith("learning/") or not (ROOT / path).is_file():
        return None
    if suffix in MEDIA:
        return "media/" + path
    if suffix in SOURCE:
        return "source/" + path + ".html"
    return None


def rewrite(target, source, route, public):
    parts = urlsplit(target)
    if parts.scheme or parts.netloc or not parts.path:
        return target
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(parts.path)))
    if asset_route(path):
        dest = posixpath.relpath(asset_route(path), posixpath.dirname(route) or ".")
    elif path in public:
        dest = posixpath.relpath(read_route(path), posixpath.dirname(route) or ".")
    elif path.startswith("../") or path.startswith("/"):
        return target
    else:
        dest = REPO + quote(path, safe="/")
    return urlunsplit(("", "", dest, parts.query, parts.fragment))


def render_markdown(source, route, public):
    md = MarkdownIt("commonmark", {"html": False}).enable("table").enable("strikethrough")
    tokens = md.parse(read(source))
    counts = {}
    headings = []
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and i + 1 < len(tokens):
            title = tokens[i + 1].content
            base = slug(plain(title))
            count = counts.get(base, 0)
            counts[base] = count + 1
            anchor = base if count == 0 else base + "-" + str(count)
            token.attrSet("id", anchor)
            if token.tag in ("h2", "h3"):
                headings.append((plain(title), anchor, token.tag))
        def update(t):
            for attr in ("href", "src"):
                val = t.attrGet(attr)
                if val:
                    t.attrSet(attr, rewrite(val, source, route, public))
            for child in t.children or []:
                update(child)
        update(token)
    return md.renderer.render(tokens, md.options, {}), headings


ICONS = {
    "home": '<path d="M3 10.5 12 3l9 7.5v9H15v-6H9v6H3z"/>',
    "tracks": '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
    "book": '<path d="M3 5c4-1 6 0 9 2 3-2 5-3 9-2v14c-4-1-6 0-9 2-3-2-5-3-9-2zM12 7v14"/>',
    "quiz": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="m8 9 1.5 1.5L12 8m2 2h3M8 15l1.5 1.5L12 14m2 2h3"/>',
    "chart": '<path d="M4 20h17M7 16v-5m5 5V5m5 11V8"/>',
    "library": '<path d="M4 4h4v16H4zm6 0h4v16h-4zm6 2 4-1 3 14-4 1z"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
    "course": '<path d="m2 9 10-5 10 5-10 5zM6 11v5c4 3 8 3 12 0v-5m4-2v7"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M19 5l-2 2M7 17l-2 2"/>',
}
def icon(name):
    return '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICONS[name] + '</svg>'


NAV = [
    ("Overview", "index.html", "home", "overview"),
    ("Tracks", "tracks/index.html", "tracks", "tracks"),
    ("Reading", "reading/index.html", "book", "reading"),
    ("Courses", "courses/index.html", "course", "courses"),
    ("Assessments", "assessments/index.html", "quiz", "assessments"),
    ("Resources", "resources/index.html", "library", "resources"),
    ("Progress", "progress/index.html", "chart", "progress"),
]


def shell(route, title, section, body):
    root = root_prefix(route)
    nav = "".join(
        '<a class="nav-link' + (' active' if key == section else '') + '" href="' + root + url
        + '"' + (' aria-current="page"' if key == section else '') + '>' + icon(ic) + '<span>' + label + '</span></a>'
        for label, url, ic, key in NAV
    )
    return f'''<!doctype html>
<html lang="en" data-theme="system">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<script>
try {{
  const saved = localStorage.getItem("study-catalog-theme");
  if (saved === "light" || saved === "dark") document.documentElement.dataset.theme = saved;
}} catch {{}}
</script>
<title>{esc(title)} · Study Catalog</title>
<link rel="stylesheet" href="{root}assets/{ASSETS['site.css'][0]}">
</head>
<body data-root="{root}" data-section="{section}">
<a class="skip-link" href="#main">Skip to content</a>
<div class="layout">
<aside class="sidebar" id="sidebar">
<a class="brand" href="{root}index.html"><span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 32 32"><path d="M16 3 29 10v12l-13 7L3 22V10z" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3 10 13 7 13-7M16 17v12M9 7l13 7" fill="none" stroke="currentColor" stroke-width="2"/></svg></span><span>Study Catalog<small>Independent learning</small></span></a>
<div class="nav-caption">WORKSPACE</div><nav aria-label="Main navigation">{nav}</nav>
<div class="sidebar-bottom"><span class="status-dot"></span> Self-study workspace<br><small>Recorded results + local progress</small></div>
</aside>
<div class="workspace">
<header class="topbar"><button id="menu-toggle" class="menu-toggle" aria-controls="sidebar" aria-expanded="false">Menu</button>
<button class="search-trigger" id="search-trigger" aria-label="Search catalog">{icon("search")} <span>Search catalog</span><kbd>⌘ / Ctrl K</kbd></button>
<label class="theme-control">{icon("sun")} <span class="theme-label">Theme</span>
<select id="theme-select" aria-label="Color theme">
<option value="system" selected>System</option><option value="light">Day</option><option value="dark">Night</option>
</select></label></header>
<main id="main" class="main">{body}</main>
<footer class="site-footer">Study Catalog <span>·</span> Independent study <span>·</span> <a href="{root}read/docs/grading-model.html">Scoring policy</a></footer>
</div></div>
<dialog id="search-dialog"><div class="dialog-head"><strong>Search the catalog</strong><button id="search-close" aria-label="Close search">Esc</button></div>
<input id="global-search" type="search" placeholder="Search tracks, chapters and resources" autocomplete="off">
<div id="search-results" class="search-results" aria-live="polite"></div></dialog>
<script type="module" src="{root}assets/{ASSETS['app.mjs'][0]}"></script>
</body></html>'''


def heading(kicker, title, description):
    return f'<div class="page-heading"><div class="eyebrow">{esc(kicker)}</div><h1>{esc(title)}</h1><p>{esc(description)}</p></div>'


def link(root, path, label, cls=""):
    return f'<a class="{cls}" href="{root}{esc(path)}">{esc(label)}</a>'


def extract_tracks():
    tracks = {}
    for row in table_rows(read("docs/tracks.md")):
        match = re.search(r"\b(T\d{2})\s+([^\]\|]+)", row[0])
        if not match:
            continue
        tid, name = match.groups()
        doc = re.search(r"\]\(([^)]+\.md)\)", row[0])
        if not doc:
            raise ValueError("Missing track document for " + tid)
        tracks[tid] = {"id": tid, "name": name.strip(), "subject": subject(tid),
                       "focus": plain(row[1]), "document": "docs/" + doc.group(1),
                       "pathway": plain(row[2])}
    for row in table_rows(read("docs/competency-map.md")):
        match = TRACK.search(row[0])
        if match and match.group() in tracks:
            tracks[match.group()]["competencies"] = [s.strip() for s in row[1].split(";") if s.strip()]
    for row in table_rows(read("docs/course-pathways.md")):
        match = TRACK.search(row[0])
        if match and match.group() in tracks:
            tracks[match.group()]["course"] = [plain(x) for x in row[1:]]
    for p in sorted((ROOT / "docs/proficiency").glob("*.md")):
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#{1,2}\s+(T\d{2})\b(.*)", line)
            if m and m.group(1) in tracks:
                tid = m.group(1)
                tracks[tid]["rubric"] = p.relative_to(ROOT).as_posix()
                tracks[tid]["rubric_anchor"] = slug(tid + m.group(2)) if line.startswith("## ") else ""
    for tid, t in tracks.items():
        t.setdefault("competencies", [])
        t["learning"] = [
            p.relative_to(ROOT).as_posix() for p in sorted((ROOT / "learning").glob(tid + "-*"))
            if p.is_dir()
        ]
    return dict(sorted(tracks.items()))


def extract_books():
    books = []
    for row in table_rows(read("reading/books.md")):
        if not re.fullmatch(r"B\d{3}", row[0]) or len(row) < 6:
            continue
        url = re.search(r"\]\((https?://[^)]+)\)", row[5])
        books.append({"id": row[0], "title": plain(row[1]), "tracks": TRACK.findall(row[2]),
                      "priority": plain(row[3]), "status": plain(row[4]),
                      "url": url.group(1) if url else ""})
    return books


def extract_banks(tracks):
    banks, keys = {}, {}
    for path in sorted((ROOT / "assessments/banks").glob("*.json")):
        raw = json.loads(path.read_text())
        key = json.loads((ROOT / "assessments/keys" / path.name).read_text())
        if raw["version"] != key["version"]:
            raise ValueError("Bank/key version mismatch: " + path.name)
        grouped = {}
        for q in raw["questions"]:
            grouped.setdefault(q["track"], []).append(q)
        for tid, questions in grouped.items():
            bid = path.stem + "--" + tid
            archived = path.stem == "llvm-v1"
            batches, rendered = {}, []
            for q in questions:
                batch = q.get("batch", 1)
                batches.setdefault(batch, []).append(q)
            for batch, group in sorted(batches.items()):
                for start in range(0, len(group), 10):
                    part = group[start:start + 10]
                    for q in part:
                        answer = key["answers"].get(q["id"], {}).get("answer")
                        if answer not in "ABCD" or len(q["options"]) != 4:
                            raise ValueError("Invalid key or options: " + q["id"])
                    rendered.append([{
                        "id": q["id"], "prompt": q["prompt"], "options": q["options"],
                        "competency": q["competency"], "stage": q.get("stage", q.get("level", "screen")),
                        "source": q.get("source", "")
                    } for q in part])
            banks[bid] = {"id": bid, "track": tid, "title": tracks.get(tid, {}).get("name", tid),
                          "version": raw["version"], "archived": archived,
                          "status": raw.get("status", "draft"), "batches": rendered}
            keys[bid] = {q["id"]: key["answers"][q["id"]] for q in questions}
    return banks, keys


def recorded_assessments(banks):
    """Publish completed repository reports; preserve recorded scores and dates."""
    files = sorted((ROOT / "evidence").glob("**/results.json"))
    files += sorted((ROOT / "records").glob("**/final-report.json"))
    records = []
    for path in files:
        report = json.loads(path.read_text(encoding="utf-8"))
        track = report.get("track", report.get("assessment"))
        matches = [b for b in banks.values() if b["track"] == track and b["version"] == report.get("version")]
        if len(matches) != 1:
            raise ValueError("Cannot map recorded assessment to a unique bank: " + str(path))
        bank = matches[0]
        items = report["items"]
        ids = {q["id"] for batch in bank["batches"] for q in batch}
        if len(items) != len(ids) or {item["id"] for item in items} != ids:
            raise ValueError("Recorded assessment items do not match bank: " + str(path))
        def counts(c):
            correct, incorrect = c["correct"], c["incorrect"]
            scored = correct + incorrect
            return {"correct": correct, "incorrect": incorrect, "idk": c.get("idk", 0),
                    "skipped": c.get("skipped", 0), "unanswered": c.get("unanswered", 0),
                    "available": c.get("available", scored + c.get("skipped", 0)),
                    "scored": scored, "percent": 100 * correct / scored if scored else None}
        total = counts(report["overall"])
        if total["correct"] + total["incorrect"] + total["skipped"] + total["unanswered"] != len(items):
            raise ValueError("Recorded totals do not match items: " + str(path))
        normalized = [{"id": item["id"], "selected": item.get("selected", item.get("answer")),
                       "expected": item.get("expected", item.get("keyed_answer")),
                       "outcome": item["outcome"], "competency": item["competency"],
                       "explanation": item.get("explanation", "")} for item in items]
        records.append({"id": path.relative_to(ROOT).as_posix(), "bankId": bank["id"],
                        "date": report.get("date"), "form": report.get("form"),
                        "result": {"total": total,
                                   "byCompetency": {k: counts(v) for k, v in report["by_competency"].items()},
                                   "items": normalized}})
    return records


def cards(tracks, root=""):
    return "".join(
        f'<a class="track-card" data-track-card data-subject="{esc(t["subject"])}" '
        f'data-search="{esc(t["id"] + " " + t["name"] + " " + t["focus"])}" href="{root}tracks/{t["id"]}/index.html">'
        f'<div class="card-top"><span class="track-id">{t["id"]}</span><span class="pill">{esc(t["subject"])}</span></div>'
        f'<h3>{esc(t["name"])}</h3><p>{esc(t["focus"])}</p><span class="card-arrow">Explore track →</span></a>'
        for t in tracks
    )


def filters(kind, categories):
    buttons = "".join(f'<button class="chip{" selected" if c == "All" else ""}" data-filter="{esc(c)}">{esc(c)}</button>' for c in categories)
    return f'<div class="filter-bar" data-filter-group="{kind}"><input type="search" data-filter-search placeholder="Filter {kind}…" aria-label="Filter {kind}"><div class="chips">{buttons}</div></div>'


def build(out):
    if out == ROOT or out in ROOT.parents or out == HERE:
        raise ValueError("Unsafe output directory")
    if out.exists():
        if not (out / ".study-catalog-build").exists():
            raise ValueError("Output exists without a Study Catalog build marker")
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / ".study-catalog-build").touch()
    public = set(public_markdown())
    tracks, books = extract_tracks(), extract_books()
    banks, keys = extract_banks(tracks)
    online_anchors = {}
    for line in read("reading/online-library.md").splitlines():
        m = re.match(r"^##\s+(T\d{2})\b(.*)", line)
        if m:
            online_anchors[m.group(1)] = slug(m.group(1) + m.group(2))
    for name, content in ASSETS.values():
        target = out / "assets" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    # Keep the previous URLs available for cached HTML during deployment.
    for name in ("site.css", "app.mjs", "core.mjs"):
        shutil.copyfile(HERE / "assets" / name, out / "assets" / name)
    def dump(path, obj):
        write(out, path, json.dumps(obj, ensure_ascii=False, separators=(",", ":")))
    dump("data/catalog.json", {"tracks": tracks, "books": books})
    dump("data/banks.json", banks)
    dump("data/keys.json", keys)
    dump("data/recorded-assessments.json", recorded_assessments(banks))
    active = [b for b in banks.values() if not b["archived"]]
    for file in sorted((ROOT / "learning").rglob("*")):
        if not file.is_file():
            continue
        path = file.relative_to(ROOT).as_posix()
        route = asset_route(path)
        if not route:
            continue
        if file.suffix.lower() in MEDIA:
            target = out / route
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, target)
        else:
            raw = out / "files" / path
            raw.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, raw)
            root = root_prefix(route)
            body = (f'<div class="breadcrumbs"><a href="{root}reading/index.html">Reading</a> / Source example</div>'
                    f'<div class="action-row"><a class="button secondary" href="{root}files/{esc(path)}" download>Download source</a></div>'
                    f'<article class="prose"><h1>{esc(file.name)}</h1><p>{esc(path)}</p>'
                    f'<pre><code>{esc(file.read_text(encoding="utf-8"))}</code></pre></article>')
            write(out, route, shell(route, file.name, "reading", body))
    docs = []
    for path in sorted(public):
        route = read_route(path)
        content, headings = render_markdown(path, route, public)
        title_match = re.search(r"^#\s+(.+)$", read(path), re.M)
        title = plain(title_match.group(1)) if title_match else PurePosixPath(path).stem
        section = ("reading" if path.startswith("learning/") else
                   "assessments" if path.startswith("assessments/") else
                   "resources" if path.startswith("reading/") else "tracks")
        root = root_prefix(route)
        volume = volume_for(path, public)
        is_volume = path == volume
        nav_headings = ([h for h in headings if re.fullmatch(r"Reading index|Chapter \d+|Appendix \d+", h[0])]
                        if is_volume else headings[:40])
        toc = "".join(f'<a href="#{esc(a)}" class="toc-{tag}">{esc(t)}</a>' for t, a, tag in nav_headings)
        aside = f'<aside class="toc"><div class="eyebrow">{"VOLUME CONTENTS" if is_volume else "ON THIS PAGE"}</div>{toc}</aside>' if toc else ""
        actions = ""
        if is_volume:
            index_path = str(PurePosixPath(path).parent / "README.md")
            download = root + "files/" + quote(path, safe="/")
            write(out, "files/" + path, read(path))
            actions = ('<div class="action-row">' +
                       link(root, read_route(index_path), "Series index", "button secondary") +
                       f'<a class="button primary" href="{esc(download)}" download>Download Markdown</a></div>')
        elif volume:
            target = read_route(volume) + volume_section(path, volume)
            actions = '<div class="action-row">' + link(root, target, "Read in complete volume →", "button secondary") + '</div>'
        body = (f'<div class="breadcrumbs"><a href="{root}index.html">Overview</a> / '
                f'<a href="{root}{section}/index.html">{section.title()}</a> / {"Complete volume" if is_volume else "Document"}</div>'
                f'{actions}<div class="document-layout"><article class="prose">{content}</article>{aside}</div>')
        if path.startswith("learning/") and not is_volume:
            body = f'<div class="read-control" data-reading-path="{esc(route)}"></div>' + body
        write(out, route, shell(route, title, section, body))
        docs.append({"title": title, "path": path, "route": route, "section": section,
                     "text": plain(read(path))[:16000]})
    root = ""
    home = '''<section class="hero"><div><div class="eyebrow">YOUR LEARNING WORKSPACE</div>
<h1>Explore the Study Catalog</h1><p>Navigate your tracks, read the course material and assess your working knowledge in one place.</p>
<div class="hero-actions"><a class="button primary" href="tracks/index.html">Explore tracks →</a><a class="button secondary" href="progress/index.html">View assessment results</a></div></div>
<div class="hero-art" aria-hidden="true"><svg viewBox="0 0 180 160"><g fill="none" stroke="currentColor" stroke-width="1.4"><path d="m90 10 69 39v65l-69 39-69-39V49z"/><path d="m21 49 69 39 69-39M90 88v65M55 29l69 39M55 69l69-39M21 82l69 39 69-39"/><circle cx="90" cy="88" r="6" fill="currentColor"/></g></svg></div></section>'''
    metrics = [("Tracks", len(tracks), "tracks/index.html"), ("Reading documents", sum(p.startswith("learning/") for p in public), "reading/index.html"),
               ("Books", len(books), "resources/index.html"), ("Active assessments", len(active), "assessments/index.html")]
    home += '<div class="metrics">' + "".join(f'<a class="metric" href="{url}"><span>{esc(label)}</span><strong>{n}</strong></a>' for label, n, url in metrics) + '</div>'
    home += '<div class="section-title"><div><div class="eyebrow">FEATURED TRACK</div><h2>Rust backend architecture</h2></div></div>'
    home += cards([tracks["T76"]])
    home += '<div class="section-title"><div><div class="eyebrow">BROWSE</div><h2>Study by subject</h2></div></div><div class="subject-grid">'
    for sub in ("Computing", "Physics", "Genetics", "Role-focused"):
        home += f'<a class="subject-card" href="tracks/index.html?subject={quote(sub)}"><strong>{esc(sub)}</strong><span>{sum(t["subject"] == sub for t in tracks.values())} tracks →</span></a>'
    home += '</div><div class="section-title"><h2>Study references</h2></div><p><a href="courses/index.html">Explore course pathways →</a> · <a href="resources/index.html">Browse books and online resources →</a></p>'
    home += '<div data-home-progress></div>'
    write(out, "index.html", shell("index.html", "Overview", "overview", home))
    body = heading("CATALOG", "Study tracks", "Explore independently scored specializations and their competency criteria.")
    body += filters("tracks", ["All", "Computing", "Physics", "Genetics", "Role-focused"])
    body += '<div class="card-grid" id="track-grid">' + cards(tracks.values(), "../") + '</div><p class="empty" hidden>No tracks match this filter.</p>'
    write(out, "tracks/index.html", shell("tracks/index.html", "Study tracks", "tracks", body))
    for tid, t in tracks.items():
        route = f"tracks/{tid}/index.html"
        root = root_prefix(route)
        body = f'<div class="breadcrumbs"><a href="{root}tracks/index.html">Tracks</a> / {tid}</div>'
        body += heading(tid + " · " + t["subject"], t["name"], t["focus"])
        body += '<div class="action-row">' + link(root, read_route(t["document"]), "Track documentation →", "button secondary")
        if t.get("rubric"):
            body += link(root, read_route(t["rubric"]) + ("#" + t["rubric_anchor"] if t["rubric_anchor"] else ""), "Grade criteria →", "button secondary")
        body += link(root, "courses/index.html?track=" + tid, "Course pathway →", "button secondary") + '</div>'
        body += '<section class="panel"><h2>Competencies</h2><ol class="competencies">' + "".join(f'<li>{esc(c)}</li>' for c in t["competencies"]) + '</ol></section>'
        related = [b for b in active if b["track"] == tid]
        body += '<section class="panel"><h2>Assessments</h2>'
        body += "".join(link(root, "assessments/take.html?id=" + quote(b["id"]), b["version"] + " →", "resource-link") for b in related) or '<p class="muted">No active question bank is available for this track.</p>'
        body += '</section><section class="panel"><h2>Reading</h2>'
        paths = [p for p in sorted(public) if p.startswith("learning/" + tid + "-") and
                 (p.count("/") == 1 or p.endswith("/README.md"))]
        def reading_label(path):
            if path == "learning/T72-llvm-formal-academic/README.md":
                return "Formal academic reading edition"
            if path == "learning/T76-rust-backend-formal-academic/README.md":
                return "Formal academic reading edition"
            if path == "learning/T76-rust-backend-reader-centered/README.md":
                return "Reader-centered reading edition"
            if path == "learning/T76-rust-backend-victorian/README.md":
                return "Victorian reading edition"
            if path == "learning/T76-rust-backend/README.md":
                return "Contemporary reading edition"
            return "Reading plan" if path.endswith("-outline.md") else "Course index"
        body += "".join(link(root, read_route(p), reading_label(p), "resource-link") for p in paths)
        for index_path in paths:
            volume = volume_for(index_path, public)
            if volume and PurePosixPath(index_path).parent == PurePosixPath(volume).parent:
                label = reading_label(index_path).replace("reading edition", "complete volume").replace("Course index", "Complete volume")
                body += link(root, read_route(volume), label + " →", "resource-link")
        online = read_route("reading/online-library.md")
        if tid in online_anchors:
            online += "#" + online_anchors[tid]
        body += link(root, online, "Online reading for this track →", "resource-link")
        for book in books:
            if tid in book["tracks"]:
                body += link(root, "resources/index.html#" + book["id"], book["id"] + " · " + book["title"], "resource-link")
        body += '</section>'
        body += f'<div data-track-progress="{tid}"></div>'
        write(out, route, shell(route, t["name"], "tracks", body))
    body = heading("LEARNING LIBRARY", "Reading room", "Browse teaching material and study outlines. Open a document to read it in the site.")
    series = [p for p in sorted(public) if p.startswith("learning/") and p.endswith("/README.md")]
    if series:
        body += '<div class="section-title"><div><div class="eyebrow">SERIES</div><h2>Textbook collections</h2></div></div><div class="subject-grid">'
        for path in series:
            title = re.search(r"^#\s+(.+)$", read(path), re.M)
            name = plain(title.group(1)) if title else PurePosixPath(path).parent.name
            count = sum(p.startswith(posixpath.dirname(path) + "/") and p != path for p in public)
            volume = volume_for(path, public)
            body += f'<div class="subject-card"><a href="../{read_route(path)}"><strong>{esc(name)}</strong><span>{count} entries →</span></a>'
            if volume and PurePosixPath(path).parent == PurePosixPath(volume).parent:
                body += f'<a class="resource-link" href="../{read_route(volume)}">Complete volume →</a>'
            body += '</div>'
        body += '</div><div class="section-title"><h2>All reading documents</h2></div>'
    body += filters("reading", ["All", "Textbooks", "Outlines"])
    body += '<div class="list-grid">'
    for d in docs:
        if not d["path"].startswith("learning/"):
            continue
        kind = "Outlines" if d["path"].endswith("-outline.md") else "Textbooks"
        body += f'<a class="list-card" data-track-card data-subject="{kind}" data-search="{esc(d["title"] + " " + d["path"])}" href="../{d["route"]}"><span class="pill">{kind}</span><h3>{esc(d["title"])}</h3><small>{esc(d["path"])}</small></a>'
    body += '</div><p class="empty" hidden>No reading material matches.</p>'
    write(out, "reading/index.html", shell("reading/index.html", "Reading room", "reading", body))
    body = heading("PRACTICE", "Assessments", "Choose a track and take a self-study screen in batches of up to ten questions.")
    body += '<p><a class="button secondary" href="../progress/index.html">Your assessment results and history →</a></p>'
    body += '<div class="notice">Correct answers earn one point. Incorrect and “I don’t know” answers earn zero. Skips and unanswered items remain unassessed.</div>'
    body += filters("assessments", ["All", "Computing", "Physics", "Genetics", "Role-focused"]) + '<div class="list-grid">'
    for b in banks.values():
        if b["archived"]:
            continue
        t = tracks[b["track"]]
        count = sum(map(len, b["batches"]))
        body += f'<a class="list-card" data-track-card data-subject="{esc(t["subject"])}" data-search="{esc(b["track"] + " " + b["title"] + " " + b["version"])}" href="take.html?id={quote(b["id"])}"><span class="pill">{b["track"]} · {esc(t["subject"])}</span><h3>{esc(b["title"])}</h3><small>{count} questions · {len(b["batches"])} batches · {esc(b["status"])}</small></a>'
    body += '</div><p class="empty" hidden>No assessments match.</p>'
    write(out, "assessments/index.html", shell("assessments/index.html", "Assessments", "assessments", body))
    body = '<div id="assessment-app" aria-live="polite"><p class="muted">Loading assessment…</p></div>'
    write(out, "assessments/take.html", shell("assessments/take.html", "Take assessment", "assessments", body))
    body = heading("REFERENCE LIBRARY", "Resources", "Browse the book catalog, online reading and university course pathways.")
    body += '<div class="subject-grid">' + link("../", "courses/index.html", "Course pathways →", "subject-card") + link("../", read_route("reading/online-library.md"), "Online reading library →", "subject-card") + '</div>'
    body += '<div class="section-title"><h2>Book catalog</h2></div>' + filters("books", ["All", "Core", "Recommended", "Reference"]) + '<div class="list-grid">'
    for b in books:
        body += f'<div class="list-card" id="{b["id"]}" data-track-card data-subject="{esc(b["priority"])}" data-search="{esc(b["id"] + " " + b["title"] + " " + " ".join(b["tracks"]))}"><span class="pill">{b["id"]} · {esc(b["priority"])}</span><h3>{esc(b["title"])}</h3><small>{esc(", ".join(b["tracks"]))}</small>'
        if b["url"]:
            body += f'<p><a href="{esc(b["url"])}" rel="noreferrer">Publisher or source ↗</a></p>'
        body += '</div>'
    body += '</div><p class="empty" hidden>No books match.</p>'
    write(out, "resources/index.html", shell("resources/index.html", "Resources", "resources", body))
    body = heading("CURRICULUM", "Course pathways", "Suggested university courses and study sequences mapped to each track.")
    body += filters("courses", ["All", "Computing", "Physics", "Genetics", "Role-focused"]) + '<div class="list-grid">'
    for t in tracks.values():
        if "course" not in t:
            continue
        body += f'<div class="list-card" id="{t["id"]}" data-track-card data-subject="{esc(t["subject"])}" data-search="{esc(t["id"] + " " + t["name"] + " " + " ".join(t["course"]))}"><span class="pill">{t["id"]}</span><h3><a href="../tracks/{t["id"]}/index.html">{esc(t["name"])}</a></h3>'
        for label, val in zip(("Preparation", "Depth", "Reading"), t["course"]):
            body += f'<p><strong>{label}</strong> · {esc(val)}</p>'
        body += '</div>'
    body += '</div><p class="empty" hidden>No courses match.</p><p><a href="../' + read_route("docs/course-pathways.md") + '">Read the complete course pathways with source links →</a></p>'
    write(out, "courses/index.html", shell("courses/index.html", "Course pathways", "courses", body))
    body = heading("YOUR LEARNING", "Assessment results & progress", "Explore recorded results, individual answers and your assessment history over time.")
    body += '<div class="notice">Recorded results are published with this site. New browser attempts and reading progress are stored on this device; export a backup to move them or protect against clearing browser data.</div><div id="progress-app"></div>'
    write(out, "progress/index.html", shell("progress/index.html", "Progress", "progress", body))
    search = [{"title": t["id"] + " " + t["name"], "route": f'tracks/{t["id"]}/index.html', "kind": "Track", "text": t["focus"] + " " + " ".join(t["competencies"])} for t in tracks.values()]
    search += [{"title": d["title"], "route": d["route"], "kind": d["section"].title(), "text": d["path"] + " " + d["text"]} for d in docs]
    search += [{"title": b["id"] + " " + b["title"], "route": "resources/index.html#" + b["id"], "kind": "Book", "text": " ".join(b["tracks"])} for b in books]
    dump("data/search.json", search)
    (out / ".nojekyll").touch()
    print(f"Built {len(tracks)} tracks, {len(docs)} documents, {len(books)} books and {len(active)} active assessment screens")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args()
    build(args.output.resolve())

