# bot/browser.py
from playwright.sync_api import sync_playwright

def start_browser(headless=True):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=headless)
    
    # We'll load storage state later via context
    context = browser.new_context()
    page = context.new_page()
    
    return playwright, browser, context, page

def close_browser(playwright, browser):
    browser.close()
    playwright.stop()