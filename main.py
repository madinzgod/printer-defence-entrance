"""Write the printer's one-line defence to the entry file.

Version 8 turns the plea into courtroom exhibits: a flawless
39-page record as Exhibit A, then Exhibit B stacks the owner's
own offences — an 11:59 queue, three ignored toner warnings, a
2014 driver, and a stapled croissant fed into the tray — before
the closing twist that the jam was really a divorce filing.
"""

import os

LINE = "Exhibit A: 39 flawless pages. Exhibit B: you queued page 40 at 11:59, ignored 3 toner warnings, trusted a 2014 driver, and fed me a stapled croissant — that wasn't a jam, I was filing for divorce."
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
