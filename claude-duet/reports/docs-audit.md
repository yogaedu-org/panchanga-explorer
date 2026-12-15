# Documentation audit: yogaedu-org/panchanga-explorer

> TL;DR Gap map of this repo's documentation, checked against its code, config and history on 2026-12-15. Proposals only: nothing in the docs was changed. Tracked in kaanchan/mooladhara epic #1284.

- Default branch at audit: `main`, last commit 2026-10-24; 65 tracked files, 2 operational docs (README, CLAUDE.md/AGENTS.md, docs/, specs, setup guides; content such as chapters and transcripts excluded).
- Sources: a mechanical pass (`docaudit.py`, 0.0 s for this repo) over every operational doc, plus, where present below, a judgment pass by a Claude reviewer who read the main docs and checked claims against code. Mechanical leads are leads, not verdicts: in the repos reviewed by hand, roughly half of the path and push leads were false alarms (relative paths, other repos, runtime files).
- Full machine-readable findings: `claude-duet/reports/docs-audit-findings.json` on this branch.

## Judgment pass (claims checked by reading docs and code)

### What the docs say vs what is there
Partly. The 33-line README gives features and a correct way to serve the app; CONTEXT.md has an accurate file tree (every js/ component it lists is tracked) and the calculation docs. Missing from the README: the 12 Python Playwright tests and how to run them, the two other entry pages (`index-split.html`, `api.html`), and any real deployment URL (CONTEXT.md's deploy section is a template with `USERNAME`). CLAUDE.md is a one-line pointer to global rules. The PM file still lists three branches as "unpushed, unmerged" that were merged on 2026-10-24. `.claude/settings.local.json` is tracked.

### Checked claims
| Doc:line | Claim (short) | Result | Evidence |
|---|---|---|---|
| README.md:19 | serve with `python -m http.server 8000` | OK | tests assume port 8000 (tests/test_playwright.py:10, tests/test_tabs.py:25) |
| README.md:21 | or `npx serve` | WRONG (port) | `npx serve` defaults to port 3000, while README.md:24 opens :8000 and the tests hardcode :8000 |
| README.md:5 | start here -> CONTEXT.md, CALCULATIONS.md, NOTES.md | OK | all three tracked (384, 443, 165 lines) |
| README.md:13 | debug view for verification | OK | js/components/DebugView.js; CONTEXT.md:266-279 manual verification steps |
| CONTEXT.md:99-116 | file tree (index-split, api.html, components, services, Profiler, main-split) | OK | every listed path tracked |
| CONTEXT.md:101 | tests/ = Playwright tests + check_doc_links.py | OK | 12 test_*.py + tests/check_doc_links.py |
| CONTEXT.md:143 | astronomy-engine 2.1.19 from jsDelivr | OK | index.html:12, api.html:5 |
| CONTEXT.md:313-315 | GitHub Pages at `https://USERNAME.github.io/panchanga-explorer` | UNVERIFIABLE (placeholder) | no workflow, no real URL anywhere in the repo |
| .claude/pm/PENDING-TASK.md:6-9 | swarm/20260907-2, -12, swarm/20261012-wave unpushed and unmerged | STALE | merges d0de846 (-2), 9234613 (-12), 622d5f6 PR #17 (wave) |

### Missing documentation
- How to run the tests: needs `pip install playwright` + browser install and a server already running on :8000 (tests/test_playwright.py:112 prints that hint only on failure). Not in README or CONTEXT.
- No CI (.github/ absent), so the 12 UI tests and the doc-link check never run automatically.
- Live deployment: whether Pages is enabled for yogaedu-org/panchanga-explorer and its URL.
- index.html loads `cdn.tailwindcss.com` (index.html:9) and index-split.html loads `unpkg.com/lucide@latest` (index-split.html:15): unpinned CDN dependencies, not listed in CONTEXT.md.
- `tests/zoom_screenshots/` (27 PNGs + report) are committed test outputs; no doc says whether they are baselines or leftovers.

### KA rules
- Rule 1 (push): stale wording in PM only: PENDING-TASK.md:6 "local, unpushed, unmerged branches". CLAUDE.md silent (defers to global rules).
- Rule 2 (timing): unknown / likely not. Tests print progress, but no test reports its own run time (grep time.time/perf_counter in tests/: none). js/utils/Profiler.js measures app calculation spans, not the suite.
- Rule 3 (config): partly. No config file; app has user settings in the UI; test base URL `http://localhost:8000` hardcoded in tests (test_playwright.py:10, test_tabs.py:25); CDN URLs hardcoded in HTML. No notification pipeline (static page).

### Mechanical leads reviewed
- No mechanical findings for this repo (Counter empty). Findings above are from reading README/CONTEXT and the test files.
- `.claude/settings.local.json` tracked -> noted: local settings file (holds `permissions`), usually gitignored.

## KA rule 1: pushing is mandatory (old "never push" rule retired)

No push-rule wording found in this repo's docs or PM files.

## Mechanical findings

None.

| Kind | Count |
|---|---|

## Proposed next steps (for KA to accept or decline)

1. No doc change needed beyond adopting the common standard when the repo is next touched.

The common docs standard and the cross-repo summary are on kaanchan/mooladhara, branch `claude-duet/inbox`, folder `claude-duet/proposals/` (see the epic).
