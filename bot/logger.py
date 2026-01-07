# bot/logger.py
import csv
from datetime import datetime

LOG_FILE = "logs/results.csv"

def log_result(name, status, message=""):
    from pathlib import Path
    Path("logs").mkdir(exist_ok=True)
    
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        # Write header if file is empty
        if file.tell() == 0:
            writer.writerow(["timestamp", "name", "status", "message"])
        
        writer.writerow([
            datetime.now().isoformat(timespec='seconds'),
            name,
            status,
            message
        ])