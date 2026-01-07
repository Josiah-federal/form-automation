# bot/utils.py
import random
import time

def human_delay(min_ms=1000, max_ms=3000):
    """Simulate human typing/thinking delay"""
    delay = random.randint(min_ms, max_ms) / 1000
    time.sleep(delay)