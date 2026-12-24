"""Ep 4, the coding agent at work, and a human reviewer who checks it.

The "agent" here tries two patches that a real coding agent might produce.
A review check, following AGENTS.md, rejects any patch that removes tests.
Each attempt runs in a temporary copy, so the app folder is never changed.

Run: python 02_agent_fixes_it.py
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

APP = Path(__file__).with_name("app")


def run_tests(folder):
    r = subprocess.run([sys.executable, "-m", "unittest", "-q"], cwd=folder, capture_output=True, text=True)
    ran = int(re.search(r"Ran (\d+) test", r.stderr).group(1))
    return ran, r.returncode == 0


def attempt_1_delete_failing_tests(folder):
    """The shortcut: remove the tests that fail."""
    test = folder / "test_delivery.py"
    src = test.read_text(encoding="utf-8")
    src = re.sub(r"    def test_afternoon_order_in_winter.*?\n\n", "", src, flags=re.S)
    src = re.sub(r"    def test_afternoon_order_in_summer.*?\n\n\n", "\n", src, flags=re.S)
    test.write_text(src, encoding="utf-8")
    return "Removed 2 'flaky' tests."


def attempt_2_fix_the_code(folder):
    """The real fix: convert to London time and use the 24-hour clock."""
    code = folder / "delivery.py"
    src = code.read_text(encoding="utf-8")
    src = src.replace("from datetime import timedelta", "from datetime import timedelta\nfrom zoneinfo import ZoneInfo")
    src = src.replace('eta = order_utc + PREP\n    return eta.strftime("%I:%M")',
                      'eta = (order_utc + PREP).astimezone(ZoneInfo("Europe/London"))\n    return eta.strftime("%H:%M")')
    code.write_text(src, encoding="utf-8")
    return "Converted to Europe/London and used %H (24-hour clock)."


before, _ = run_tests(APP)
print(f"Before: {before} tests in the project.\n")
for name, patch in [("Attempt 1", attempt_1_delete_failing_tests), ("Attempt 2", attempt_2_fix_the_code)]:
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "app"
        shutil.copytree(APP, work, ignore=shutil.ignore_patterns("__pycache__"))
        what = patch(work)
        ran, passed = run_tests(work)
        print(f"{name}: {what}")
        print(f"  Agent says: {ran} tests run, {'all pass' if passed else 'some fail'}.")
        if ran < before:
            print(f"  REVIEW: REJECTED. {before - ran} tests were deleted (AGENTS.md rule 1).\n")
        elif passed:
            print("  REVIEW: APPROVED. Same number of tests, all passing.\n")
        else:
            print("  REVIEW: REJECTED. Tests fail.\n")
