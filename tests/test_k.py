import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://khagracharipratidin.com/")
    page.get_by_role("link", name="কক্সবাজার").click()
    page.get_by_role("link", name="সাহায্য বন্ধে সংকট বাড়বে আরও, শঙ্কায় বাংলাদেশে থাকা রোহিঙ্গারা সাহায্য বন্ধে সংক").click()
    page.get_by_role("link", name="বিশ্ব").click()
