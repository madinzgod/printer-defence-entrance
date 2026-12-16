"""Write the printer's one-line defence to the entry file.

Version 7 widens the defence to a full courtroom plea: a clean
record of 39 pages, a last-minute submission, three ignored
toner warnings, and the closing claim that a printer cannot
serve as anyone's alibi.
"""

import os

LINE = "Your Honour, 39 pages printed flawlessly; page 40 jammed after you queued it at 11:59, ignored three toner warnings, and trusted a driver from 2014 — I'm a printer, not an alibi with a paper tray."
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
