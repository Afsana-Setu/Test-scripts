import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    # Login
    page.goto("https://web.tubeonai.com/login")
    page.get_by_role("button", name="Continue with email & password").click()
    page.get_by_role("textbox", name="Email*").click()
    page.get_by_role("textbox", name="Email*").fill("afsanasetu222@gmail.com")
    page.get_by_role("textbox", name="Password*").click()
    page.get_by_role("textbox", name="Password*").fill("secret")
    page.get_by_test_id("login-submit-button").click()
    
    page.get_by_role("button", name="Close").click()

    # youtube summary 
    page.get_by_role("textbox", name="Search Youtube or Paste any").click()
    page.get_by_role("textbox", name="Search Youtube or Paste any").fill("https://youtu.be/Fi3_BjVzpqk?si=0jD1qT87NhQHoc9K")
    page.get_by_role("textbox", name="Search Youtube or Paste any").press("Enter")
    page.goto("https://web.tubeonai.com/summaries/9ffced10-d0b9-4fbd-8f46-53de77b50dc1")


    # google drive summary 

    # go to channels and subscribe a channel 

    # crate a collection
    