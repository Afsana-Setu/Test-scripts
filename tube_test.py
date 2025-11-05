# tube_test.py
from playwright.sync_api import sync_playwright, expect
import re

BASE_URL = "https://web.tubeonai.com/login?next=%2F&email=true"  # correct domain
EMAIL = "afsanasetu222@gmail.com"
PASSWORD = "secret"


def test_open_and_login():
    """Visible Playwright run that opens the site and clicks 'Log In'."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        # Open site
        page.goto(BASE_URL, wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")

        #  Fill in email and password
        page.locator("#login-email-input").fill(EMAIL)
        page.locator("#login-password-input").fill(PASSWORD)

        # Wait for the button to become enabled, then click
        sign_in_btn = page.locator('[data-testid="login-submit-button"]')
        expect(sign_in_btn).to_be_enabled()
        sign_in_btn.click()

        # Optional: wait for navigation or a success indicator
        page.wait_for_load_state("networkidle")
        expect(page).to_have_url(re.compile(r"/https://web.tubeonai.com/"))

        page.wait_for_timeout(20000)  # keep visible briefly
        context.close()
        browser.close()


def test_click_youtube_summary():
    """Log in, then click the 'YouTube Summary' button."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        _open_home_and_set_timeouts(page)
        _login(page)

        # Try multiple robust locators
        candidates = [
            page.get_by_role("button", name=re.compile(r"youtube\s*summary", re.I)),
            page.get_by_text(re.compile(r"youtube\s*summary", re.I)).locator(
                "xpath=ancestor::button[1]"
            ),
            page.get_by_text(re.compile(r"youtube\s*summary", re.I)).locator(
                "xpath=ancestor::a[1]"
            ),
            page.locator(
                '[data-testid="youtube-summary"], [data-qa="youtube-summary"]'
            ),
            page.locator(
                "button:has-text('YouTube Summary'), a:has-text('YouTube Summary')"
            ),
        ]

        yt_btn = None
        for loc in candidates:
            if loc.count() > 0:
                yt_btn = loc.first
                break

        assert (
            yt_btn is not None
        ), "Could not find the 'YouTube Summary' button with any locator."

        expect(yt_btn).to_be_visible()
        expect(yt_btn).to_be_enabled()
        yt_btn.click()

        # Post-click: wait for typical input/heading of the feature
        possible_targets = [
            page.get_by_placeholder(re.compile(r"(youtube|video).*(link|url)", re.I)),
            page.get_by_role("textbox", name=re.compile(r"(youtube|video)", re.I)),
            page.locator("input[placeholder*='YouTube' i]"),
            page.locator("textarea[placeholder*='YouTube' i]"),
            page.get_by_role("heading", name=re.compile(r"youtube\s*summary", re.I)),
        ]
        for tgt in possible_targets:
            if tgt.count() > 0:
                expect(tgt.first).to_be_visible()
                break

        page.wait_for_timeout(20000)
        context.close()
        browser.close()
