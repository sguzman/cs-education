#!/usr/bin/env python3
"""Optional browser smoke test. Install Playwright and Chromium before running."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument("--chromium", default=None, help="Optional Chromium executable path")
args = parser.parse_args()
root = Path(__file__).resolve().parents[2] / "_site"
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
thread = Thread(target=server.serve_forever, daemon=True)
thread.start()
base = f"http://127.0.0.1:{server.server_port}/"
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chromium, headless=True, args=["--no-sandbox"])
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(base)
        assert page.get_by_role("heading", name="Explore the Study Catalog").is_visible()
        page.get_by_role("link", name="Explore tracks").click()
        page.get_by_role("button", name="Physics", exact=True).click()
        assert page.locator("[data-track-card]:visible").count() == 40
        page.keyboard.press("Control+k")
        page.locator("#global-search").fill("T76")
        page.locator(".search-hit").first.click()
        assert "Rust backend architecture" in page.locator("h1").inner_text()
        page.goto(base + "progress/index.html")
        page.get_by_role("heading", name="Recorded assessment results").wait_for()
        assert "75% · 30/40 · Date not recorded" in page.locator("#progress-app").inner_text()
        assert "60% · 24/40 · 2026-12-26" in page.locator("#progress-app").inner_text()
        page.get_by_role("link", name="T76 · Rust backend architecture · View result").click()
        page.get_by_role("heading", name="Answer review").wait_for()
        assert page.locator(".big-score").inner_text() == "75%"
        assert page.locator(".review-item").count() == 40
        assert page.get_by_text("T76-V1-A24 · Incorrect · IDK").is_visible()
        page.goto(base + "tracks/T72/index.html")
        page.get_by_role("link", name="2026-12-26 · 60% · Review recorded result").click()
        page.get_by_role("heading", name="Answer review").wait_for()
        assert page.locator(".big-score").inner_text() == "60%"
        assert "16 incorrect, including 13" in page.locator(".panel").first.inner_text()
        page.goto(base + "read/learning/T72-llvm/00-prologue.html")
        image = page.locator(".prose img").first
        image.wait_for()
        assert image.evaluate("(img) => img.complete && img.naturalWidth > 0")
        for series, last in (("T72-llvm", "33"), ("T76-rust-backend", "25"),
                             ("T76-rust-backend-victorian", "25")):
            page.goto(base + f"read/learning/{series}/COMPLETE.html")
            page.get_by_role("heading", name="Volume contents").wait_for()
            assert page.locator(f"#chapter-{last}").count() == 1
            page.locator(f'.prose a[href="#chapter-{last}"]').first.click()
            assert page.url.endswith(f"#chapter-{last}")
            with page.expect_download() as download:
                page.get_by_role("link", name="Download Markdown").click()
            assert Path(download.value.path()).read_text().startswith("# ")
        page.goto(base + "read/learning/T76-rust-backend/00-prologue.html")
        page.get_by_role("link", name="Read in complete volume").wait_for()
        page.get_by_role("button", name="Mark as read").click()
        assert page.get_by_role("button", name="Marked as read").is_visible()
        page.goto(base + "assessments/take.html?id=rust-backend-architecture--T76")
        page.get_by_role("button", name="Start a new attempt").click()
        page.wait_for_selector(".question")
        for batch in range(4):
            for radio in page.locator(".question").get_by_label("I don’t know").all():
                radio.check()
            if batch < 3:
                page.get_by_role("button", name="Next batch").click()
        page.get_by_role("button", name="Finish and grade").click()
        page.get_by_role("heading", name="Screening result").wait_for()
        assert page.locator(".big-score").inner_text() == "0%"
        assert "40 incorrect, including 40" in page.locator(".panel").first.inner_text()
        page.reload()
        page.get_by_role("heading", name="Screening result").wait_for()
        page.goto(base + "progress/index.html")
        page.get_by_role("heading", name="Assessment trajectory").wait_for()
        page.get_by_role("heading", name="Assessment timeline").wait_for()
        timeline = page.get_by_role("heading", name="Assessment timeline").locator("..")
        assert "T72" in timeline.inner_text()
        assert "T76" in timeline.inner_text()
        page.get_by_label("Assessment history").select_option("rust-backend-architecture--T76")
        assert "Date not recorded · Repository record" in page.locator("#progress-app").inner_text()
        assert "0% · 0/40 correct" in page.locator("#progress-app").inner_text()
        assert page.locator(".trend-chart").is_visible()
        page.goto(base + "tracks/T76/index.html")
        page.get_by_role("heading", name="Assessment trajectory").wait_for()
        assert page.locator(".trend-chart").is_visible()
        page.goto(base + "progress/index.html")
        page.get_by_role("button", name="Export all progress").wait_for()
        with page.expect_download() as download:
            page.get_by_role("button", name="Export all progress").click()
        exported = json.loads(Path(download.value.path()).read_text())
        assert len(exported["state"]["attempts"]) == 1
        assert len(exported["state"]["read"]) == 1
        page.locator('input[type="file"]').set_input_files({
            "name": "batch.json", "mimeType": "application/json",
            "buffer": json.dumps({"assessment":"T76","version":"rust-backend-architecture-v1.0",
                "form":"A","batch":1,"answers":{"T76-V1-A01":"A"}}).encode()
        })
        page.get_by_text("1 attempt(s) imported.").wait_for()
        theme = page.get_by_label("Color theme")
        scheme = lambda: page.locator("html").evaluate("(el) => getComputedStyle(el).colorScheme")
        assert theme.input_value() == "system"
        page.emulate_media(color_scheme="dark")
        assert scheme() == "dark"
        theme.select_option("light")
        assert scheme() == "light"
        page.reload()
        assert page.get_by_label("Color theme").input_value() == "light"
        assert scheme() == "light"
        page.get_by_label("Color theme").select_option("dark")
        page.emulate_media(color_scheme="light")
        assert scheme() == "dark"
        page.reload()
        assert page.get_by_label("Color theme").input_value() == "dark"
        assert scheme() == "dark"
        page.get_by_label("Color theme").select_option("system")
        assert scheme() == "light"
        page.emulate_media(color_scheme="dark")
        assert scheme() == "dark"
        page.emulate_media(color_scheme="light")
        assert scheme() == "light"
        page.set_viewport_size({"width": 390, "height": 844})
        page.get_by_role("button", name="Menu", exact=True).click()
        page.get_by_role("link", name="Tracks", exact=True).click()
        assert page.get_by_role("heading", name="Study tracks").is_visible()
        assert not errors, errors
        browser.close()
    print("OK: browser navigation, filters, reading, IDK scoring, persistence, export/import and mobile")
finally:
    server.shutdown()
    server.server_close()

