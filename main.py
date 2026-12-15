#!/usr/bin/env python3
"""Write one line to $ENTRY_OUTPUT (default /output/entry.txt).

Missed the 9 AM Call: a one-line excuse believable enough to be true
and funny enough to be forgiven.
"""
import os

LINE = (
    "Sorry, at 9am I locked myself out in my socks taking out the trash, "
    "phone ringing heroically inside."
)
MAX_CHARS = 120


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 0 < len(LINE) <= 112, "entry must be at most 112 characters"
    assert len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
