# SPDX-License-Identifier: MIT
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "The Goo Goo Dolls' 'Iris': three winters of night-bus rides in "
    "the same headphones, and I restart it ten seconds before the "
    "end so it never finishes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters,", len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
