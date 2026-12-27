# Study Catalog website

The site is a static, searchable view of the repository's tracks, reading material, course pathways, books and assessment banks. GitHub Actions builds and deploys it to GitHub Pages on pushes to main.

## Local development

From the repository root, install Python 3.12 and Node.js 22 or later, then run

~~~sh
python3 -m pip install -r site/requirements.txt
python3 site/build.py
node --test site/tests/*.test.mjs
python3 site/check-links.py _site
python3 -m http.server --directory _site 8000
~~~

Open http://localhost:8000. The generator also accepts `--output PATH`. An existing output directory must contain the generator's marker before it can be replaced.

## Content and navigation

The generator reads the catalog from `docs/`, `learning/`, `reading/`, `campaigns/` and `assessments/`. Update those sources to change the site. It renders Markdown locally, builds track and course indexes, and checks local links. Withdrawn LLVM v1 remains in the repository and is excluded from active assessments.

## Scoring

A keyed answer earns one point. A wrong answer or an explicit **I don’t know** earns zero. The incorrect total includes IDK, which is also displayed as a subset. An explicit skip or an unanswered item is unassessed and excluded from the score denominator. Coverage is reported separately. A screen does not establish a final proficiency grade.

## Local progress

Previously recorded assessment results are published directly on the site under Progress and on their track pages, with answer reviews, a chronological timeline across assessments, and score charts for comparable attempts of the same assessment and version. Track pages also show their own history. Undated records remain visible without an invented date. Reports are generated from completed `evidence/**/results.json` and `records/**/final-report.json` files; add future completed reports in the same format. Undated results are listed without an invented date. New browser attempts and read markers are stored in browser local storage. The site does not send selections to a server or commit them to GitHub. Export JSON from Progress to keep a backup. Import that export, or select multiple existing T76 chat batch JSON files together to combine them into a draft. Review and finish the imported attempt to calculate the score. Browser data can be cleared, and progress does not automatically sync between devices.

The public site includes answer keys for local grading. They are inspectable in the site's data files. This is a self-study tool, not a secure examination system. Completed assessment reports from `records/` and `evidence/` are published in the generated results data, including answers and explanations. Other files in those directories are not published by this results feature.

## Deployment

Enable GitHub Pages with **GitHub Actions** as its source. The `Study Catalog Pages` workflow builds, checks and deploys the site. The project URL is `https://sguzman.github.io/cs-education/` when the deployment succeeds.

## Browser smoke test

After building, install Playwright and its Chromium browser in a development environment, then run `python3 site/tests/browser_smoke.py`. Use `--chromium PATH` for an existing Chromium executable. This test covers navigation, images, local persistence, IDK scoring, assessment timelines, import, export and mobile navigation. The Study Catalog browser checks workflow runs it on site changes.

