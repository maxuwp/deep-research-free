#!/usr/bin/env python3
"""Regression guard for the coverage check.

The check it guards was inert once: every row of a stacked mini-table begins with a field
name that `data_rows()` drops, so a report missing three of four columns scored PASS with
"empty cells: 0". That is the failure the whole orchestrator revision exists to prevent, so
it gets a test rather than a comment.

    python3 tests/test_score_computer_report.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCORER = ROOT / "scripts" / "score_computer_report.py"


def run(path):
    r = subprocess.run(
        [sys.executable, str(SCORER), str(path)], capture_output=True, text=True
    )
    return r.returncode, r.stdout


def main():
    failures = []

    # A stacked matrix with three of four columns empty must FAIL, and must name the holes.
    code, out = run(ROOT / "tests" / "fixtures" / "holed_stacked_matrix.md")
    if code == 0:
        failures.append("holed stacked matrix scored PASS; the coverage check is inert again")
    if "token empty for X" not in out:
        failures.append("holed report did not name the missing column")

    # The shape specimen must stay clean, hard and soft. It is a complete, correctly
    # shaped report, so any complaint against it is the scorer over-firing.
    code, out = run(ROOT / "examples" / "specimen_report_shape.md")
    if code != 0:
        failures.append("shape specimen now FAILS; the checks over-fire on a correct report")
    if "-- warn --\nnone" not in out:
        failures.append("shape specimen now raises warnings it did not raise before")

    for f in failures:
        print("FAIL:", f)
    print("ok" if not failures else f"{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
