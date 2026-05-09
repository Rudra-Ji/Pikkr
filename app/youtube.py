from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright
import time


def extract_video_id(url: str) -> str | None:
    parsed = urlparse(url)

    if "youtube.com" in parsed.netloc:
        if parsed.path == "/watch":
            query = parse_qs(parsed.query)
            return query.get("v", [None])[0]

        if parsed.path.startswith("/shorts/"):
            parts = parsed.path.split("/")
            if len(parts) >= 3:
                return parts[2]

    if "youtu.be" in parsed.netloc:
        return parsed.path.strip("/")

    return None


def open_youtube_video(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        print("Opening Shorts page...")
        page.goto(url)

        time.sleep(5)

        print("Opening comments panel...")

        comments_button = page.locator(
            'button[aria-label*="comments"]'
        )

        comments_button.first.click()

        time.sleep(5)

        print("Comments panel opened.")

        comments = page.locator(
            "ytd-comment-thread-renderer"
        )

        count = comments.count()

        print(f"Detected {count} comments")

        input("Press ENTER to close browser...")

        browser.close()
