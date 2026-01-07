# bot/runner.py
import csv
from bot.fill_form import fill_demo_form

def run_from_csv(page, csv_path="data/form_data.csv", form_url):
    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        
        for i, row in enumerate(reader, start=1):
            print(f"\nSubmission {i}: {row.get('name', 'Unknown')}")
            fill_demo_form(page, row, form_url)