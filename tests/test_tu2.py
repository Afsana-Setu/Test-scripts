import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://web.tubeonai.com/login")
    page.get_by_role("button", name="Continue with email & password").click()

    #Login
    page.get_by_role("textbox", name="Email*").click()
    page.get_by_role("textbox", name="Email*").fill("afsanasetu222@gmail.com")
    page.get_by_role("textbox", name="Password*").click()
    page.get_by_role("textbox", name="Password*").fill("secret")
    page.get_by_test_id("login-submit-button").click()

    #Subscribe channel
    page.get_by_role("link", name=" Channels").click()
    page.get_by_role("link", name=" Search Channel").click()
    page.get_by_role("textbox", name="Search for a channel...").click()
    page.get_by_role("textbox", name="Search for a channel...").fill("ayman sadik")
    page.get_by_role("button", name=" Search").click()
    page.locator(".inline-flex.items-center.justify-center.gap-2.whitespace-nowrap.rounded-md.text-sm.font-medium.transition-colors.focus-visible\\:outline-none.focus-visible\\:ring-1.focus-visible\\:ring-ring.disabled\\:bg-\\[\\#BDBDBD\\].disabled\\:text-white.dark\\:disabled\\:bg-\\[\\#333\\].dark\\:disabled\\:text-white.disabled\\:cursor-not-allowed.disabled\\:opacity-50.\\[\\&_svg\\]\\:pointer-events-none.\\[\\&_svg\\]\\:size-4.\\[\\&_svg\\]\\:shrink-0.bg-primary").first.click()
    page.get_by_role("link", name=" Summarize Content").click()

    #Youtube summary
    page.get_by_test_id("youtube_summary").click()
    page.get_by_test_id("summary-tool-url-input").click()
    page.get_by_test_id("summary-tool-url-input").click()
    page.get_by_test_id("summary-tool-url-input").fill("https://youtu.be/Fi3_BjVzpqk?si=0jD1qT87NhQHoc9K")
    page.get_by_role("link", name=" Summarize Content").click()

    #Google drive summary
    page.get_by_test_id("google_drive_summary").click()
    page.get_by_test_id("summary-tool-url-input").click()
    page.get_by_test_id("summary-tool-url-input").fill("https://drive.google.com/drive/folders/1g7frgeHpqPihr4uBU3cNdd75W6iwiGeu?usp=sharing")
