"""Write the Friday 5 PM hotfix commit line to /output/entry.txt.

One line, 67 characters: what broke (checkout, via the Friday 5pm
deploy), that it is fixed (reverted), and the hour's own wit — the
fix landed before the weekend.
"""

import os

LINE = "fix: Friday 5pm deploy broke checkout; reverted before the weekend"


def main():
    # Gate self-check: exactly one line, 1-100 chars, not only whitespace.
    assert 1 <= len(LINE) <= 100, "line must be 1-100 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
