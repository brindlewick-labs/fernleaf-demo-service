"""Tiny lint check: no tabs, no trailing spaces, no line over 100 characters."""

import pathlib
import sys

problems = []
for path in sorted(pathlib.Path(".").rglob("*.py")):
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if "\t" in line:
            problems.append(f"{path}:{number}: tab")
        if line != line.rstrip():
            problems.append(f"{path}:{number}: trailing space")
        if len(line) > 100:
            problems.append(f"{path}:{number}: line is {len(line)} characters")
print("\n".join(problems) or "lint: no problems")
sys.exit(1 if problems else 0)
