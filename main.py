"""Write the printer's one-line defence to the entry file.

The joke is timing and belonging: the printer jams at the worst
possible moment because that is the only moment anyone gathers
around it, talks to it, and treats it like part of the meeting.
"""

import os

LINE = "Sorry — I saw 'final_final_v9' and assumed you were joking; even I need a deadline I can believe in."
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
