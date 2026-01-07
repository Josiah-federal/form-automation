# bot/login.py
import os
from bot.utils import human_delay

STATE_FILE = "auth/state.json"

def login(page, username, password, login_url):
    print("Logging in manually...")
    page.goto(login_url)
    page.wait_for_load_state("networkidle")

    # Replace these selectors with client-specific ones
    page.fill("input[name='username'], input#username, input[name='email']", username)
    human_delay()
    page.fill("input[name='password'], input#password", password)
    human_delay()

    page.click("button[type='submit'], input[type='submit'], button:has-text('Login')")
    page.wait_for_load_state("networkidle")

    # Verify login success (customize per site)
    page.wait_for_selector("text=Dashboard, text=Welcome, text=Logout", timeout=30000)

    # Save full authenticated state
    os.makedirs("auth", exist_ok=True)
    page.context.storage_state(path=STATE_FILE)
    print("Login successful & session saved ✅")

def load_session(context):
    """Load saved authenticated state"""
    if os.path.exists(STATE_FILE):
        context.storage_state(path=STATE_FILE)
        print("Authenticated session loaded ✅")
        return True
    else:
        print("No saved session found.")
        return False