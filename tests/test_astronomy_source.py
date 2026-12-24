#!/usr/bin/env python3
"""
Regression test for issue #20: both pages always used the fallback formulas.
The script tag loaded a build that needs `exports`, and the Sun call threw once
the library did load.

Needs a server on the repo root: python -m http.server 8000
"""

import json

from playwright.sync_api import sync_playwright

BASE = 'http://localhost:8000/'
LIBRARY = 'https://cdn.jsdelivr.net/npm/astronomy-engine@2.1.19/astronomy.browser.min.js'
LIBRARY_PATTERN = '**/astronomy-engine*/**'
PAGES = ('index.html', 'index-split.html')
DATES = (
    '2026-01-01T00:00:00Z',
    '2026-03-01T12:00:00Z',
    '2026-07-15T06:00:00Z',
    '2026-11-20T18:00:00Z',
)
# Degrees. The fallback Sun error (up to 0.5 arcminute) is far above this.
TOLERANCE = 1e-6

LIBRARY_JS = """(iso) => {
    const d = new Date(iso);
    return {
        sun: Astronomy.SunPosition(d).elon,
        moon: Astronomy.Ecliptic(Astronomy.GeoMoon(d)).elon,
        phase: Astronomy.MoonPhase(d),
    };
}"""

# Renders the page's own debug view for a date and returns the JSON it shows.
RENDERED_JS = """([page, iso]) => {
    const view = page === 'index.html' ? { activeView: 'debug' } : { activeTab: 'debug' };
    window.updateAppState({ currentTime: new Date(iso), ...view });
    return [...document.querySelectorAll('pre')].pop().textContent;
}"""


def angle_gap(a, b):
    return abs((a - b + 180) % 360 - 180)


def library_values(browser):
    """Run the library directly, in a page that never loads the app."""
    page = browser.new_page()
    page.set_content('<html><body></body></html>')  # about:blank, app not loaded
    page.add_script_tag(url=LIBRARY)
    values = {iso: page.evaluate(LIBRARY_JS, iso) for iso in DATES}
    page.close()
    return values


def test_pages_use_library_for_sun_and_moon():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            expected = library_values(browser)
            for name in PAGES:
                page = browser.new_page()
                page.goto(BASE + name)
                page.wait_for_load_state('networkidle')
                for iso in DATES:
                    data = json.loads(page.evaluate(RENDERED_JS, [name, iso]))
                    assert data['calculationSource'] == {'sun': 'astronomy-engine', 'moon': 'astronomy-engine'}, (
                        f"{name} {iso}: source is {data['calculationSource']}"
                    )
                    for body in ('sun', 'moon'):
                        gap = angle_gap(data[body]['tropical'], expected[iso][body])
                        assert gap < TOLERANCE, f"{name} {iso}: {body} differs from the library by {gap} deg"
                    # Both longitudes must be in the same frame (J2000 vs of-date is ~0.36 deg).
                    gap = angle_gap(data['tithi']['angle'], expected[iso]['phase'])
                    assert gap < 0.01, f"{name} {iso}: elongation differs from MoonPhase by {gap} deg"
                assert page.locator('#approx-notice').count() == 0, f"{name}: notice shown with the library loaded"
                page.close()
                print(f"   PASS: {name} uses the library for Sun and Moon")
        finally:
            browser.close()


def test_pages_say_so_when_library_is_unavailable():
    broken = {
        'does not load': lambda route: route.abort(),
        'loads but throws': lambda route: route.fulfill(content_type='text/javascript', body='window.Astronomy = {};'),
    }
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for case, handler in broken.items():
                for name in PAGES:
                    page = browser.new_page()
                    page.route(LIBRARY_PATTERN, handler)
                    page.goto(BASE + name)
                    page.wait_for_load_state('networkidle')
                    notice = page.locator('#approx-notice')
                    assert notice.count() == 1 and notice.is_visible(), f"{name}: no notice when library {case}"
                    assert 'approximate' in notice.text_content().lower()
                    page.close()
                    print(f"   PASS: {name} shows the notice when the library {case}")
        finally:
            browser.close()


if __name__ == '__main__':
    test_pages_use_library_for_sun_and_moon()
    test_pages_say_so_when_library_is_unavailable()
