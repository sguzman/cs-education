# Project guide

Maintain a graduate-style self-study program within the scope in [the program](docs/program.md). Start with [the campaign board](docs/campaign-board.md) and its next actionable campaign.

Treat completion as evidence-based. Track attempted work, unverified outcomes, blockers and review needs accurately. Keep the board, campaign pages and evidence links in sync. Never claim a book or course was completed without evidence.

Use primary university, author and publisher sources for curriculum and reading recommendations. Record dates and distinguish suggested resources from verified course requirements. Add books with stable IDs and avoid duplicates.

Keep this public repository free of personal records, private credentials and sensitive data. Store sanitized work under `evidence/`. Respect licenses and research ethics. Run `python3 scripts/check.py` after edits.

Use the project stages and stop at the agreed exit criteria. Do not invent extra campaigns to extend work.

For textbook and pedagogical writing, follow the [textbook writing guide](docs/textbook-writing-guide.md). Keep requested assessments separate from reading material.


For every new literature series, keep a complete Markdown volume and its single-page site view available. Regenerate volumes with `python3 scripts/build-literature-volumes.py` after editing any series, then run `python3 scripts/build-literature-volumes.py --check`. Follow the textbook writing guide for source organization.
