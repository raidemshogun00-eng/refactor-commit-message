"""Entry for make.fun bounty: The 3 A.M. Refactor Commit Message, in One Line.

Writes exactly one sentence (at most 160 characters) to /output/entry.txt:
the commit message, flawless except for the 31-day months.
"""

import os

LINE = (
    "Replaced the legacy date library with my own implementation, which "
    "flawlessly handles every month except the ones with 31 days."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
