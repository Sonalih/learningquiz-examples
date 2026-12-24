"""Ep 4, the bug report: customers are told their lunch comes at 3 a.m.

Run: python 01_the_bug.py
"""
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

APP = Path(__file__).with_name("app")
sys.path.insert(0, str(APP))
from delivery import delivery_time  # noqa: E402

order = datetime(2026, 12, 3, 14, 0, tzinfo=timezone.utc)
print("Order placed at 14:00 in December.")
print("App tells the customer: lunch arrives at", delivery_time(order))

print("\nRunning the tests:")
r = subprocess.run([sys.executable, "-m", "unittest", "-q"], cwd=APP, capture_output=True, text=True)
for line in r.stderr.splitlines():
    if line.startswith(("FAIL:", "Ran", "FAILED", "OK", "AssertionError")):
        print("  " + line)
