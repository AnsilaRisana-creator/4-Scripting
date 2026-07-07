#!/usr/bin/env python3
import sys
from datetime import datetime
import pytz

if len(sys.argv) < 2:
    print("Usage: python3 hello.py <name>")
    sys.exit(1)

name = sys.argv[1]
timezone = pytz.timezone("Asia/Kolkata")  # adjust if needed
current_time = datetime.now(timezone).strftime("%Y-%m-%d %H:%M:%S %Z")

print(f"Hello {name}, right now the time is {current_time}")
