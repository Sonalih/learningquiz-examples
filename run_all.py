"""Run every example script in this repo and report which ones pass.

Usage:
    python run_all.py              # every example
    python run_all.py ep3          # only folders whose path contains "ep3"

Each script runs from its own folder, the same way you would run it by hand.
"""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT = 120  # seconds per script


def example_scripts(filters):
    for script in sorted(ROOT.glob("videos/*/*/[0-9][0-9]_*.py")):
        rel = script.relative_to(ROOT).as_posix()
        if not filters or any(f in rel for f in filters):
            yield script


def main():
    filters = sys.argv[1:]
    passed, failed = [], []
    for script in example_scripts(filters):
        rel = script.relative_to(ROOT).as_posix()
        start = time.time()
        try:
            run = subprocess.run(
                [sys.executable, script.name],
                cwd=script.parent,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=TIMEOUT,
            )
            ok = run.returncode == 0
            detail = (run.stderr or run.stdout).strip().splitlines()[-3:]
        except subprocess.TimeoutExpired:
            ok, detail = False, [f"timed out after {TIMEOUT} s"]
        took = time.time() - start
        print(f"{'PASS' if ok else 'FAIL'}  {rel}  ({took:.1f} s)")
        if ok:
            passed.append(rel)
        else:
            failed.append(rel)
            for line in detail:
                print(f"      {line}")
    print(f"\n{len(passed)} passed, {len(failed)} failed")
    return 1 if failed or not passed else 0


if __name__ == "__main__":
    sys.exit(main())
