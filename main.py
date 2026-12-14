"""Write one funny single-sentence excuse for being late.

The line personifies the elevator: it did not merely stop at every
floor, it behaved like a politician working a crowd. That unexpected
image is the joke, and it lands in one tight clause a person could
actually say to a boss, a friend, or a date.
"""

import os

LINE = (
    "Sorry I'm late — my elevator stopped at every floor to shake hands "
    "like it was campaigning for re-election."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
