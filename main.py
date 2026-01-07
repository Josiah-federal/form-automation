# main.py
from bot.browser import start_browser, close_browser
from bot.runner import run_from_csv
from bot.login import login

login(page, "client@email.com", "clientpassword")
def main():
    playwright, browser, page = start_browser(headless=True)
    
    try:
        run_from_csv(page, "data/form_data.csv")
        print("\n🎉 All done! Check logs/results.csv and screenshots/ for proof.")
    finally:
        close_browser(playwright, browser)

if __name__ == "__main__":
    main()