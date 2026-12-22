# PENDING-TASK

Status: **docs reconcile (unit 1415-T2) on branch `night/1415-T2`** — edits to README.md, CONTEXT.md, CALCULATIONS.md; PR against `main`.

## Start here / resume line
Review and merge the PR from `night/1415-T2`. The earlier #2, #12 and #13 work (36c47cb, cd88c59, 206f084) is already on `main`; those issues are still open.
Next candidate unit: #10 (adaptive solar gradient sampling in TimelineView.js).
Known bug, not filed: Timeline View zoom controls have no handlers on `index.html` (they are only in `js/main-split.js`).
Re-run the doc link check any time: `python tests/check_doc_links.py` (expect 0 broken).
