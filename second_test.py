# second_test.py
# Requires:
#   pip install pytest pytest-playwright
#   playwright install

from playwright.sync_api import Page

def test_open_google_only(page: Page):
    # Open Google
    page.goto("https://www.google.com", wait_until="domcontentloaded", timeout=60_000)

    # Best-effort: accept consent if shown (text varies by region)
    for sel in [
        "button:has-text('I agree')",
        "button:has-text('Accept all')",
        "button:has-text('Accept')",
        "div[role='dialog'] button:has-text('I agree')",
        "div[role='dialog'] button:has-text('Accept all')",
    ]:
        try:
            if page.locator(sel).first.is_visible():
                page.locator(sel).first.click(timeout=2000)
                break
        except Exception:
            pass

    # Basic sanity check: Google logo or search box exists
    assert page.locator("img[alt='Google'], textarea[name='q'], input[name='q']").first.is_visible()
