import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://web.tubeonai.com/login")
    page.get_by_role("button", name="Continue with email & password").click()
    page.get_by_role("textbox", name="Email*").click()
    page.get_by_role("textbox", name="Email*").fill("afsanasetu222@gmail.com")
    page.get_by_role("textbox", name="Password*").click()
    page.get_by_role("textbox", name="Password*").fill("secret")
    page.get_by_test_id("login-submit-button").click()
    page.get_by_role("textbox", name="Search Youtube or Paste any").click()
    page.get_by_role("button", name="Close").click()

    #youtube summary
    page.get_by_role("textbox", name="Search Youtube or Paste any").click()
    page.get_by_role("textbox", name="Search Youtube or Paste any").fill(
        "https://youtu.be/Fi3_BjVzpqk?si=0jD1qT87NhQHoc9K"
    )
    page.get_by_role("textbox", name="Search Youtube or Paste any").press("Enter")
    page.get_by_role("link", name=" Summarize Content").click()

    #Google drive summary
    page.get_by_test_id("google_drive_summary").click()
    page.get_by_test_id("summary-tool-url-input").click()
    page.get_by_test_id("summary-tool-url-input").click()
    page.get_by_test_id("summary-tool-url-input").fill(
        "https://drive.google.com/drive/folders/1g7frgeHpqPihr4uBU3cNdd75W6iwiGeu?usp=sharing"
    )
