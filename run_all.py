"""Run every example script in this repo and report which ones pass.

Usage:
    python run_all.py                  # every example
    python run_all.py ep3              # only paths containing "ep3"
    python run_all.py data-careers     # one tutorial
    python run_all.py python/part1     # one part of a tutorial

Each script runs from its own folder, the same way you would run it by hand.
A script marked "expect-error" stops with an error on purpose (to show the
message); it passes when it does exactly that.
"""
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT = 120  # seconds per script


def example_scripts(filters):
    scripts = list(ROOT.glob("videos/*/*/[0-9][0-9]_*.py"))
    scripts += [p for p in ROOT.glob("tutorials/**/*.py")
                if p.name.startswith(("ex", "code", "walkthrough", "sales_report"))]
    scripts += list(ROOT.glob("tutorials/java/**/Demo.java"))
    scripts += list(ROOT.glob("tutorials/data-structures/**/*.java"))
    scripts += list(ROOT.glob("tutorials/algorithms/**/*.java"))
    for script in sorted(scripts):
        rel = script.relative_to(ROOT).as_posix()
        if not filters or any(f in rel for f in filters):
            yield script


def java_version():
    """The major version of the `java` on PATH, or 0 if there is none."""
    try:
        out = subprocess.run(["java", "-version"], capture_output=True, text=True).stderr
    except FileNotFoundError:
        return 0
    m = re.search(r'version "(\d+)', out)
    return int(m.group(1)) if m else 0


def main():
    filters = sys.argv[1:]
    passed, failed, skipped = [], [], []
    jver = None
    for script in example_scripts(filters):
        rel = script.relative_to(ROOT).as_posix()
        if script.suffix == ".java":
            jver = java_version() if jver is None else jver
            need = re.search(r"// requires Java (\d+)", script.read_text(encoding="utf-8"))
            need = int(need.group(1)) if need else 17
            if jver < need:
                print(f"SKIP  {rel}  (needs Java {need}, you have {jver or 'none'})")
                skipped.append(rel)
                continue
            cmd = ["java", script.name]
        else:
            cmd = [sys.executable, "-W", "ignore", script.name]
        start = time.time()
        try:
            run = subprocess.run(
                cmd,
                cwd=script.parent,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=TIMEOUT,
                env={**os.environ, "MPLBACKEND": "Agg"},
            )
            expect_error = "expect-error:" in script.read_text(encoding="utf-8")
            ok = (run.returncode != 0) if expect_error else (run.returncode == 0)
            detail = (run.stderr or run.stdout).strip().splitlines()[-3:]
            if expect_error and not ok:
                detail = ["expected an error on purpose, but the script finished without one"]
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
    print(f"\n{len(passed)} passed, {len(failed)} failed" + (f", {len(skipped)} skipped (need a newer Java)" if skipped else ""))
    return 1 if failed or not passed else 0


if __name__ == "__main__":
    sys.exit(main())
