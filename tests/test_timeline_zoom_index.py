#!/usr/bin/env python3
"""
Regression test for issue #21: on index.html the Timeline zoom controls did
nothing, because their handlers were defined only in js/main-split.js.

Needs a server on the repo root: python -m http.server 8000
"""

from playwright.sync_api import sync_playwright

ZOOM_INPUT = 'input[onchange="window.setTimelineZoom(this.value)"]'


def test_timeline_zoom_controls_work_on_index():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto('http://localhost:8000/index.html')
            page.wait_for_load_state('networkidle')
            page.click('button[onclick*="activeView: \'timeline\'"]')

            def zoom():
                return float(page.input_value(ZOOM_INPUT))

            start = zoom()
            page.click('button[onclick="window.adjustTimelineZoom(\'out\')"]')
            assert zoom() == start + 1, f"+ did not add a day: {start} -> {zoom()} {errors}"
            page.click('button[onclick="window.adjustTimelineZoom(\'in\')"]')
            assert zoom() == start, f"- did not remove a day: {zoom()}"

            page.fill(ZOOM_INPUT, '10')
            page.press(ZOOM_INPUT, 'Tab')
            # The unit radio changes the step: month means 30 days per click.
            page.check('input[name="timelineUnit"][value="month"]')
            page.click('button[onclick="window.adjustTimelineZoom(\'out\')"]')
            assert zoom() == 40, f"typed 10 then + one month should give 40, got {zoom()}"
            assert page.is_checked('input[name="timelineUnit"][value="month"]')
            assert not errors, errors
            print("   PASS: zoom buttons, input and unit radios work on index.html")
        finally:
            browser.close()


if __name__ == '__main__':
    test_timeline_zoom_controls_work_on_index()
