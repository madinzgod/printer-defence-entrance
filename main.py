"""Write the printer's one-line defence to the entry file.

The joke reframes the jam as a deliberate hostage standoff: the
printer withholds the last page to force the one admission every
meeting attendee is already thinking -- this could have been an
email. The printer is not broken; it is the only one negotiating.
"""

import os

LINE = "I didn't break down; I held the last page hostage until someone admits this meeting could've been an email."
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the entry stays inside the 1-200 character limit."""
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line, "entry must be a single line"


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
