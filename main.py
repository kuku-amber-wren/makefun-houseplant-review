"""Entry for Your Houseplant's One-Line Review of You.

A single line, no more than 199 characters: the one-line performance
review a houseplant would write about its caretaker, in the plant's
own voice. The program validates the gate and writes the line to
/output/entry.txt.
"""

import os


MAX_CHARS = 199

ENTRY = (
    "Performance review: excellent at talking to me, needs "
    "improvement at watering me, and has redefined once a week as a "
    "purely theoretical concept."
)


def build_entry() -> str:
    """Return the plant's review: warm voice, honest about neglect."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one line, within the limit."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
