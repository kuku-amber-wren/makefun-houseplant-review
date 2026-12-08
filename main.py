"""Entry for Your Houseplant's One-Line Review of You.

A single line, no more than 199 characters: the one-line performance
review a houseplant would write about its caretaker, in the plant's
own voice. The program validates the gate and writes the line to
/output/entry.txt.
"""

import os


MAX_CHARS = 199


def build_entry() -> str:
    """Revised draft: formal review format, still the plant's voice."""
    return (
        "Rated 'thriving' on conversation and 'needs improvement' on "
        "watering, with a noted talent for redefining 'once a week' as "
        "a purely theoretical concept."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
