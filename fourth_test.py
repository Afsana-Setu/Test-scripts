from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from playwright._impl._errors import Error as PWError

# Adjust this path to your real location if needed
INDEX_FILE = Path(r"D:\Task manager website\index.html")  # raw string is important
FILE_URL = INDEX_FILE.as_uri()  # e.g., file:///D:/Task%20manager%20website/index.html

# If Live Server (or similar) is running, it’s usually on one of these:
CANDIDATE_SERVER_URLS = [
    "http://127.0.0.1:5500/index.html",
    "http://127.0.0.1:5501/index.html",
    "http://localhost:5500/index.html",
    "http://localhost:5501/index.html",
]

def choose_working_url(page):
    # Try known server URLs first
    for url in CANDIDATE_SERVER_URLS:
        try:
            page.goto(url, wait_until="load", timeout=8000)
            return url
        except PWError:
            continue
    # Fallback to file:// if no server is available
    page.goto(FILE_URL, wait_until="load", timeout=10000)
    return FILE_URL

def test_task_tracker_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # 1) Open the app (server URL if available, else file://)
        base_url = choose_working_url(page)

        # 2) Click “Enter Task Manager”
        page.get_by_role("button", name="Enter Task Manager").click()

        # 3) Verify we reached the Task Manager page
        # (works whether you navigate to tasktracker.html or stay on same page)
        try:
            expect(page.get_by_role("heading", name="Task Manager")).to_be_visible(timeout=5000)
        except PWError:
            # tolerate pages that don't have a role heading but show the text
            expect(page.get_by_text("Task Manager")).to_be_visible(timeout=5000)

        # 4) Enter task "documentation" and click Add
        # adjust placeholder if yours differs
        try:
            page.get_by_placeholder("Enter a new task").fill("documentation")
        except PWError:
            page.locator("input").first.fill("documentation")

        page.get_by_role("button", name="Add Task").click()

        # 5) Verify the new task shows up
        expect(page.get_by_text("documentation")).to_be_visible(timeout=5000)

        context.close()
        browser.close()
