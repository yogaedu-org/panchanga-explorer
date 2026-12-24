# PENDING-TASK

Status: **no active task** once PR #22 is on `main` (PR #19 merged as 19d76ec).

## Start here / resume line
If PR #22 is still open: run the full local tests on `night/1415-T2c`, then merge it at the tested head.
After both merges:
- #2, #12, #13, #16, #20 and #21 are still open; closing them is KA's call.
- The month name is still wrong on many days: #23.
- Some README, CONTEXT and CALCULATIONS lines describe `main` before PR #22; the list is in that PR's description.
Next candidate unit: #10 (adaptive solar gradient sampling in TimelineView.js).
Re-run the doc link check any time: `python tests/check_doc_links.py` (expect 0 broken).
