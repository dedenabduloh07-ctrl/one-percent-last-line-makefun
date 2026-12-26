"""Last words of a phone at 1 percent battery.

Draft: dying-phone voice, a will-and-testament rhythm, and the
software-update gag saved for the final beat.
"""

import os

LINE = (
    "At 1%, tell my charger I loved her, delete my browser history, "
    "and let me fade out without one last software update."
)

LIMIT = 159


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
