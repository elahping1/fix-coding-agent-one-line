"""Fix a coding agent in one line — make.fun entry.

Writes one line of advice to /output/entry.txt.
Python 3.13 standard library only. No network, no input, no randomness.
"""

import os

# The advice is assembled from its two beats — the habit and the stop rule —
# so each half can be tuned without touching the other.
HABIT = "Before writing any code, restate the user's goal in one sentence"
STOP_RULE = "and stop if you can't."
LINE = HABIT + " \u2014 " + STOP_RULE

MAX_CHARS = 280  # generous ceiling; the line itself is 89 chars


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
