#!/usr/bin/env python3
import json
import requests
from pathlib import Path

def check_status():
    gateway_url = "http://127.0.0.1:18789/health"
    try:
        r = requests.get(gateway_url)
        gateway = r.json().get("status", "unknown")
    except:
        gateway = "offline"

    print(f"--- Jules System Status ---")
    print(f"Gateway: {gateway}")
    print(f"Persona: Jules (Gemini Cloud Agent)")
    print(f"RAM Usage: (Check free -h manually)")

if __name__ == '__main__':
    check_status()
