# bot/fill_form.py
import os
from bot.utils import human_delay
from bot.logger import log_result

def fill_demo_form(page, data, form_url):
    try:
        page.goto(form_url)
        page.wait_for_load_state("networkidle")
        human_delay(1500, 3500)

        page.fill("input[name='my-text']", data["name"])
        human_delay()
        
        page.fill("input[name='my-password']", data["password"])
        human_delay()
        
        page.fill("textarea[name='my-textarea']", data["message"])
        human_delay(2000, 4000)  # Longer for typing message

        page.select_option("select[name='my-select']", data["select_option"])
        human_delay()

        # Checkbox
        if data.get("checkbox", "").strip().lower() == "true":
            page.check("input[name='my-check']")
        else:
            page.uncheck("input[name='my-check']")
        human_delay()

        # File upload (if provided)
        if data.get("file_path") and os.path.exists(data["file_path"]):
            page.set_input_files("input[name='my-file']", data["file_path"])
            human_delay(1000, 2000)

        page.click("button[type='submit']")
        human_delay(2000, 5000)

        page.wait_for_selector("h1:has-text('Form submitted')", timeout=15000)

        # Success
        safe_name = "".join(c if c.isalnum() else "_" for c in data["name"])
        os.makedirs("screenshots", exist_ok=True)
        page.screenshot(path=f"screenshots/submitted_{safe_name}.png", full_page=True)
        
        log_result(data["name"], "SUCCESS")
        print(f"  → SUCCESS: {data['name']} ✅")

    except Exception as e:
        log_result(data["name"], "FAILED", str(e))
        print(f"  → FAILED: {data['name']} ❌ → {e}")
        # Optional: screenshot on error
        os.makedirs("screenshots/errors", exist_ok=True)
        safe_name = "".join(c if c.isalnum() else "_" for c in data["name"])
        page.screenshot(path=f"screenshots/errors/error_{safe_name}.png", full_page=True)