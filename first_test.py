import pytest
from playwright.sync_api import sync_playwright

EMAIL = "setuafsana066@gmail.com"
PASSWORD = "01@abcdEf"
YOUTUBE_LINK = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

def test_notegpt_login_and_summarize():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=600)  # headless=False lets you see the browser
        context = browser.new_context()
        page = context.new_page()

        # Step 1: Open homepage
        page.goto("https://notegpt.io/")
        page.wait_for_load_state("networkidle")

        # Step 2: Click the Login button on homepage
        page.click("text=Login")  

        # Step 3: Wait for login form
        page.wait_for_selector("input[placeholder='Please enter your email']", timeout=30000)

        # Step 4: Fill login details
        page.fill("input[placeholder='Please enter your email']", EMAIL)
        page.fill("input[placeholder='Please enter your password']", PASSWORD)

        # Step 5: Click Login button inside popup/form
        page.click("button:has-text('Login')")

        # Step 6: Wait for workspace/dashboard to load
        page.wait_for_url("**/workspace/**", timeout=60000)

        # Step 7: Paste YouTube link
        page.fill("input[placeholder*='Enter the YouTube video link']", YOUTUBE_LINK)

        # Step 8: Click Summarize Now
        page.click("button:has-text('Summarize Now')")

        # Step 9: Wait for summary result (can take a while)
        page.wait_for_selector("text=Summary", timeout=90000)

        # Step 10: Print summary output
        try:
            summary_text = page.inner_text("div:has-text('Summary')")
            print("\n===== SUMMARY OUTPUT =====")
            print(summary_text)
            print("==========================")
        except:
            print("Summary found but could not extract text")

        context.close()
        browser.close()
