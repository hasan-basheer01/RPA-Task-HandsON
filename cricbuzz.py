from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    # Go to cricbuzz.com website -> get match screen shot -> get match score -> open notepad -> paste the score in notepad
    page.goto("https://www.cricbuzz.com")
    page.screenshot(path="cricbuzz_screenshot.png") 
    print(page.title())
    page.goto("https://www.cricbuzz.com/live-cricket-scores/144673/sou-vs-wef-2nd-match-the-hundred-mens-competition-2026")
    page.screenshot(path="cricbuzz_score_screenshot.png")       
    
    # Use domcontentloaded instead of networkidle to avoid timeout
    try:
        page.wait_for_load_state("domcontentloaded", timeout=15000)
    except:
        print("Page load state timeout - continuing anyway")
    
    # Give page a moment to render
    time.sleep(2)
    
    # Try to extract text with error handling
    try:
        text_content = page.text_content("div.cb-col.cb-col-100.cb-ltst-scrs-wrp")
        if not text_content:
            print("Text content is empty, using alternative selector")
            text_content = page.text_content("body")
    except:
        print("Could not extract text from selector, using full page text")
        text_content = page.text_content("body")
    
    print("Extracted text:", text_content)
    text_content = text_content.replace("\n", " ")
    print("Extracted text:", text_content)  
    
    # open notepad and paste the data
    import pyautogui
    pyautogui.press("win")
    pyautogui.write("notepad")
    pyautogui.press("enter")
    pyautogui.write(text_content)
