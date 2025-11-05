# fourth_test.py
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from playwright._impl._errors import Error as PWError

INDEX_FILE = Path(r"D:\Task manager website\index.html")
FILE_URL = INDEX_FILE.as_uri()

CANDIDATE_SERVER_URLS = [
    "http://127.0.0.1:5500/index.html",
    "http://127.0.0.1:5501/index.html",
    "http://localhost:5500/index.html",
    "http://localhost:5501/index.html",
]

SLOW_MO_MS = 700          # <— tweak this to speed up/slow down (e.g., 300–1000)
STEP_PAUSE_MS = 800       # <— extra pause after each major step

def choose_working_url(page):
    for url in CANDIDATE_SERVER_URLS:
        try:
            page.goto(url, wait_until="load", timeout=8000)
            return url
        except PWError:
            continue
    page.goto(FILE_URL, wait_until="load", timeout=10000)
    return FILE_URL

def test_task_tracker_flow():
    with sync_playwright() as p:
        # slow_mo = delay after every Playwright action
        browser = p.chromium.launch(headless=False, slow_mo=SLOW_MO_MS)
        context = browser.new_context()
        page = context.new_page()

        base_url = choose_working_url(page)
        page.wait_for_timeout(STEP_PAUSE_MS)

        # Click “Enter Task Manager”
        page.get_by_role("button", name="Enter Task Manager").click()
        page.wait_for_timeout(STEP_PAUSE_MS)

        # Verify Task Manager page
        try:
            expect(page.get_by_role("heading", name="Task Manager")).to_be_visible(timeout=5000)
        except PWError:
            expect(page.get_by_text("Task Manager")).to_be_visible(timeout=5000)
        page.wait_for_timeout(STEP_PAUSE_MS)

        # Enter task and add
        try:
            page.get_by_placeholder("Enter a new task").fill("documentation")
        except PWError:
            page.locator("input").first.fill("documentation")
        page.wait_for_timeout(STEP_PAUSE_MS)

        page.get_by_role("button", name="Add Task").click()
        page.wait_for_timeout(STEP_PAUSE_MS)

        # Verify it appears
        expect(page.get_by_text("documentation")).to_be_visible(timeout=5000)

        # Keep the browser open a bit at the end so you can see the result
        page.wait_for_timeout(1500)

        context.close()
        browser.close()
