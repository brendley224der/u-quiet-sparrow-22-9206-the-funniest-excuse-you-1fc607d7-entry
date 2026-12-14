"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

LINE = (
    "I dreamed I'd got up and left for work, "
    "so I stayed asleep to avoid running into myself."
)


def main():
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
