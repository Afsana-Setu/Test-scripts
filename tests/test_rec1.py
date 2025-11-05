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

