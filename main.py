"""The Honest Excuse entry.

Writes one line — the excuse given to a boss for missing a deadline —
to /output/entry.txt. Deterministic: same line on every run.
"""

import os

LINE = (
    "Sorry it's late: I spent three days fixing the title font and "
    "calling that momentum — the font was done Tuesday, the work "
    "started this morning."
)


def main():
    # Gate: /output/entry.txt must be 1-280 characters of UTF-8 text,
    # not only white space, and the excuse must stay on one line.
    assert 1 <= len(LINE) <= 280
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
