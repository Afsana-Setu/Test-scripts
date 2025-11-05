# first_test.py
# pip install pytest pytest-playwright
# playwright install

import re
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout

EMAIL = "setuafsana066@gmail.com"
PASSWORD = "01@abcdEf"
YOUTUBE_LINK = "https://www.youtube.com/watch?v=O9v10jQkm5c"

def wait_through_human_check(page, max_time_ms=120_000):
    """Wait until the login form shows up. If a 'Verifying you are human' page appears,
    just wait until it disappears or the email input becomes visible."""
    try:
        # If the verify text appears, wait until it's gone or the form shows.
        page.wait_for_selector("text=Verifying you are human", timeout=5_000)
        page.wait_for_function(
            """() => !!document.querySelector("input[placeholder*='email' i]") ||
                   !document.body.innerText.includes("Verifying you are human")""",
            timeout=max_time_ms,
        )
    except PWTimeout:
        # If we never saw the verify text, just wait for the email field directly.
        page.wait_for_selector("input[placeholder*='email' i]", timeout=max_time_ms)

def test_notegpt_login_and_summarize():
    with sync_playwright() as p:
        # Using headed Chromium helps pass some bot checks. Keep it visible during development.
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(
            viewport={"width": 1400, "height": 900},
            ignore_https_errors=True,
            # A normal UA can help with some edge bot checks:
            user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        )
        page = context.new_page()

        # 1) Open homepage
        page.goto("https://notegpt.io/", wait_until="domcontentloaded", timeout=90_000)

        # 2) Click LOGIN (robust selector)
        page.get_by_role("link", name=re.compile(r"^\s*login\s*$", re.I)).click(timeout=30_000)

        # 3) Handle the human verification interstitial and wait for the form
        wait_through_human_check(page, max_time_ms=180_000)

        # 4) Fill credentials
        page.get_by_placeholder("Please enter your email").fill(EMAIL, timeout=30_000)
        page.get_by_placeholder("Please enter your password").fill(PASSWORD, timeout=30_000)

        # 5) Click Login
        page.get_by_role("button", name=re.compile(r"^\s*login\s*$", re.I)).click(timeout=30_000)

        # 6) Wait for workspace
        try:
            page.wait_for_url(re.compile(r"/workspace"), timeout=120_000)
        except PWTimeout:
            page.wait_for_function(
                """() => location.href.includes('/workspace') ||
                       /get started|summarize/i.test(document.body.innerText)""",
                timeout=120_000,
            )

        # 7) Paste YouTube link and click "Summarize Now"
        page.locator("input[placeholder^='Enter the YouTube video link']").fill(YOUTUBE_LINK, timeout=30_000)
        page.get_by_role("button", name=re.compile(r"^\s*Summarize Now\s*$", re.I)).click(timeout=30_000)

        # Optional: small wait so you can see the action start
        page.wait_for_timeout(2000)

        context.close()
        browser.close()
