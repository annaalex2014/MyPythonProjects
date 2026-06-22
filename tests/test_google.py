from playwright.sync_api import sync_playwright

def test_open_google_in_chrome():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=False)
        page = browser.new_page()
        page.goto("https://www.google.com/")

        assert "google" in page.url.lower()

        browser.close()
