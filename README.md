# CSV Form Automation Bot

A Playwright-powered automation bot that submits web forms using data from a CSV file.

## Features
- Headless browser automation
- CSV-driven input (Excel friendly)
- Screenshot proof for each submission
- WSL/Linux/Windows support

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install-deps
playwright install
Usage
bash
Copy code
python main.py
Use Cases
Bulk form submission

Lead automation

QA testing

Data entry automation