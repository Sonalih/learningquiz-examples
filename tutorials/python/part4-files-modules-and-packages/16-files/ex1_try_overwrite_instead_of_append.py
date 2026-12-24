# Python tutorial, lesson 16: Reading and writing files with with and pathlib
# Example 1, try this change: Overwrite instead of append.
# Learn it step by step on https://learningquiz.in

from pathlib import Path

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("tea\n")
    f.write("jam\n")

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("honey\n")

with open("notes.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.rstrip("\n"))

path = Path("notes.txt")
print(path.exists(), path.suffix, path.stem, len(path.read_text(encoding="utf-8").splitlines()))
print(Path("data") / "2026" / "report.csv")
