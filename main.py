"""Toddler's One-Line Negotiation — entry writer (v2).

Writes the single funny negotiation line to /output/entry.txt.
The line trades peas for bedtime on the grounds that the moon gets tired too.
"""

import os

ENTRY = "If I eat three more peas, can I stay up until the moon gets tired too?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
