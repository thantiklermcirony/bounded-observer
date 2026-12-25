"""Exercise all four versions of the fictional parcel puzzle, entirely offline."""
from pathlib import Path
from argparse import ArgumentParser
from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError('Run without -O so assertions are enabled')
parser = ArgumentParser(description=__doc__)
parser.add_argument("browser", nargs="?", help="Optional path to Chromium or Edge")
args = parser.parse_args()
page_file = Path(__file__).with_name("index.html").resolve()
with sync_playwright() as pl:
    browser = pl.chromium.launch(executable_path=args.browser, headless=True)
    for width in (320, 390, 768, 1200):
        page = browser.new_page(viewport={"width": width, "height": 860}, offline=True)
        page.set_default_timeout(2500)
        issues = []
        page.on("pageerror", lambda e: issues.append(str(e)))
        page.on("request", lambda r: issues.append(r.url) if r.url != page_file.as_uri() else None)
        page.on("console", lambda m: issues.append(m.text) if m.type == "error" else None)
        page.goto(page_file.as_uri())
        def state(expected):
            assert page.get_attribute("main", "data-stage") == expected, expected
            assert page.is_visible("#end") == (expected != "menu")
            assert page.evaluate("document.documentElement.scrollWidth") <= width
            assert not issues, issues

        def advance(name, expected):
            page.locator("#"+name).click()
            state(expected)
            assert page.evaluate("document.activeElement === document.querySelector('h1')")

        def fragment():
            return page.locator("main").inner_html()

        state("menu")
        assert page.locator(".route").count() == 4
        reminders, returns, instructions = set(), set(), set()
        for route in "ABCD":
            ask = route in "AC"
            early = route in "AB"
            advance("route"+route, "plan")
            instructions.add(page.inner_text(".rule"))
            advance("stay", "stay")
            assert not page.is_visible("#open")
            advance("parcel0", "review")
            assert "skips the pause" in page.inner_text("#outcome")
            advance("again", "menu")
            for activity in ("bay", "away"):
                advance("route"+route, "plan")
                advance(activity, "before")
                before = page.inner_text("#message")
                advance("begin", "pause1")
                assert page.is_visible("main svg") == (activity == "bay")
                assert not page.is_visible("#message")
                advance("next", "question" if ask else "pause2")
                if ask:
                    assert page.locator("fieldset").count() == 2
                    assert not page.is_visible("#message")
                    assert page.locator("input:checked").count() == 0
                    if activity == "bay":
                        page.check('[name="attention"][value="Yes"]')
                        page.check('[name="effort"][value="No"]')
                        assert page.locator("input:checked").count() == 2
                    advance("continue", "pause2")
                assert page.locator("input").count() == 0
                advance("next", "after")
                after = page.inner_text("#message")
                assert ("available to open" in before) == early
                assert ("available to open" in after) != early
                reminders.add(before if early else after)
                advance("return", "closed")
                returns.add(fragment())
                assert not page.is_visible(".rule")
                assert page.locator(".parcel").count() == 3
                if activity == "bay":
                    advance("open", "opened")
                    instructions.add(page.inner_text(".rule"))
                    advance("parcel1", "review")
                    assert "opened" in page.inner_text("#outcome")
                else:
                    advance("parcel2", "review")
                    assert "still closed" in page.inner_text("#outcome")
                advance("again", "menu")
        assert len(reminders) == len(returns) == len(instructions) == 1
        advance("routeD", "plan")
        advance("bay", "before")
        advance("begin", "pause1")
        advance("next", "pause2")
        advance("next", "after")
        advance("change", "review")
        assert "plan changed" in page.inner_text("#outcome")
        advance("end", "menu")
        for action in ("end", "reload"):
            advance("routeA", "plan")
            advance("away", "before")
            advance("begin", "pause1")
            advance("next", "question")
            page.check('[name="attention"][value="Skip"]')
            if action == "reload":
                page.reload()
                state("menu")
            else:
                advance("end", "menu")
            assert page.locator("input").count() == 0
        assert page.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
        assert not issues, issues
        page.close()
        print(width, "px. Four routes, two break activities, identical reminder and return.")
        print("  Stay, open, leave closed, skip, change plans, reset, reload. Offline. PASS")
    browser.close()
print("Interface checks only. No human observations.")
