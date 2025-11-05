import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://web.tubeonai.com/login")
    page.get_by_role("button", name="Continue with email & password").click()
    page.get_by_role("textbox", name="Email*").click()
    page.get_by_role("textbox", name="Email*").fill("a.setu@tubeonai.com")
    page.get_by_role("textbox", name="Password*").click()
    page.get_by_role("textbox", name="Password*").fill("Secret@12")
    page.get_by_test_id("login-submit-button").click()
    page.get_by_test_id("youtube_summary").click()
    page.get_by_test_id("summary-tool-url-input").click()
    page.get_by_test_id("summary-tool-url-input").fill("binary search")
    page.goto(
        "https://web.tubeonai.com/search?q=binary%20search&source=Youtube&model=undefined&detail=Comprehensive&tone=Neutral"
    )
    page.get_by_test_id("summary-card-4").get_by_test_id("summary-card-image").locator(
        "img"
    ).click()
    page.goto("https://web.tubeonai.com/summaries/9ffdc27f-b119-4c19-93a5-1cba5e64f2fe")
