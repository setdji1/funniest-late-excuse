# SPDX-License-Identifier: MIT
"""Write one short excuse for being late to /output/entry.txt."""

import os

LINE = "Sorry I'm late — my toddler hid one shoe and only traded its location for two hugs and half my banana."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
