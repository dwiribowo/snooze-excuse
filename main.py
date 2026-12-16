"""Snooze excuse one-liner — make.fun bounty entry.

Writes the excuse to /output/entry.txt and prints it.
"""

import os

LINE = "My dreams were buffering at 99%, so I hit snooze to let the plot finish loading."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
