"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

LINE = (
    "I dreamed I'd got up and left for work, "
    "so I stayed asleep to avoid running into myself."
)


def check_line(line):
    """Guard the brief's hard limits (revision after a local run).

    One line of 1-120 characters, no surrounding whitespace, no
    double spaces, and the false-awakening twist intact — fail
    loudly rather than enter an ineligible line after a future edit.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 120, "must fit the 1-120 character gate"
    assert "  " not in line, "no double spaces"
    assert line.endswith("running into myself."), "keep the twist"
    assert len(line.encode("utf-8")) <= 120, "UTF-8 form fits the gate"


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
