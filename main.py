"""Bed-excuse entry: the bed as an unpaid sheep payroll office.

Revision after judging the draft against winner patterns: the vague
"all night" became a counted 400 sheep at a specific 2 a.m., and the
passive "you can't get up" became the bed itself holding its owner,
so the punchline lands on the last word: clears.
"""

ENTRY = (
    "You counted 400 sheep at 2 a.m. and paid none of them. "
    "I'm holding you until payroll clears."
)


GATE_MAX = 280


def emit(text):
    """Write the entry where the grader looks, echo it for humans."""
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-280 character gate")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


def main():
    emit(ENTRY)


if __name__ == "__main__":
    main()
