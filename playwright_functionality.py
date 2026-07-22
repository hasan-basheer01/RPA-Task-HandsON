from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    # Google
    page.goto("https://www.google.com")
    page.screenshot(path="google.png")
    print(page.title())

    # W3Schools
    page.goto("https://www.w3schools.com")
    page.screenshot(path="w3schools_screenshot.png")

    # Click Learn HTML
    page.click("text=Learn HTML")
    page.screenshot(path="learn_html_screenshot.png")

    # Wait for page to load
    page.wait_for_load_state("networkidle")

    # Extract heading
    text_content = page.text_content("h1")
    print("Extracted text:", text_content)

    browser.close()