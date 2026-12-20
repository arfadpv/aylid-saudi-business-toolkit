"""Run with Python 3, Playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    def check(expected):
        assert page.locator("strong").inner_text() == expected, page.locator("aside").inner_text()
    check("SAR 1,150.00")
    page.select_option("#mode", index=1)
    page.fill("#v0", "١٬١٥٠٫٠٠")
    check("SAR 1,000.00")
    page.fill("#v0", "0.04")
    check("SAR 0.03")
    page.fill("#v1", "101")
    assert page.locator("#error").is_visible()
    page.click("#reset")
    tabs = page.locator("nav button")
    tabs.nth(1).click()
    check("SAR 200.00")
    assert "20.00%" in page.inner_text("aside") and "25.00%" in page.inner_text("aside")
    page.fill("#v1", "0")
    check("SAR -800.00")
    assert "—" in page.inner_text("aside")
    tabs.nth(2).click()
    check("SAR 1,035.00")
    page.fill("#v1", "100")
    check("SAR 0.00")
    for width in (360, 1280):
        page.set_viewport_size({"width": width, "height": 800})
        for _ in range(2):
            page.click("#language")
            for i in range(3):
                tabs.nth(i).click()
                page.click("#reset")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert not errors, errors
    browser.close()
    print("All checks passed")
