import pytest
from playwright.sync_api import sync_playwright


def test_google_search_playwright_in_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=200)
        page = browser.new_page()
        page.goto("https://www.google.com")
        page.fill("textarea[name='q']", "Playwright")
        page.keyboard.press("Enter")
        page.wait_for_selector("text=Playwright")  # wait for search results
        title = page.title()
        print("Search page title:", title)
        assert "Playwright" in title, f"Expected 'Playwright' in title but got {title}"
        browser.close()
