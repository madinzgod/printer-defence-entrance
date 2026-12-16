"""Write the printer's one-line defence to the entry file.

The joke puts the blame where it belongs: five minutes left,
forty pages to print, and nobody ever checked the toner. The
printer did not fail the deadline; the deadline was never real,
and the jam is just the moment everyone finally admits it.
"""

import os

LINE = "I jammed because your deadline had five minutes, forty pages, and the confidence of a man who never checked the toner."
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
