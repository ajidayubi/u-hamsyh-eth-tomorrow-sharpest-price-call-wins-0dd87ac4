"""Write one sharp ETH price call for the next trading day.

The call commits to a direction and an exact target, names the single
catalyst behind the move, and states the exact price level that would
invalidate it. Vague or hedged wording is rejected by the checks below
before anything is written.
"""

import os
import re
import sys

CALL = (
    "ETH falls from $1,432 to $1,368 tomorrow as the FOMC's hawkish dot "
    "plot lifts real yields and triggers forced selling through the "
    "$1,407 low. Invalidated by a daily close above $1,468."
)

MAX_CHARS = 240


def validate(text):
    """Return a list of problems with the call; empty means it ships."""
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if "  " in text or "\t" in text:
        problems.append("double space or tab")
    enders = sum(text.count(mark) for mark in ".!?")
    if not 1 <= enders <= 2:
        problems.append(f"{enders} sentence enders, want 1-2")
    if len(re.findall(r"\$[\d,]+", text)) < 3:
        problems.append("want at least 3 dollar levels: now, target, invalidation")
    if not re.search(r"invalidat", text, re.IGNORECASE):
        problems.append("no invalidation level stated")
    if not re.search(r"\b(falls|drops|rises|climbs|breaks| rallies)\b", text):
        problems.append("no committed direction verb")
    hedges = re.findall(r"\b(maybe|might|could|possibly|perhaps)\b", text, re.I)
    if hedges:
        problems.append(f"hedged wording: {', '.join(hedges)}")
    return problems


def output_path():
    """Prefer the grader's /output directory, else a local entry.txt."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    problems = validate(CALL)
    if problems:
        for problem in problems:
            print(f"invalid call: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(CALL)
    print(CALL)
    print(f"wrote {len(CALL)} chars to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
