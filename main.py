#!/usr/bin/env python3
"""Write the entry for 'Your Mom's Most Repeated Line'.

One line only: the sentence Mom repeats at every dinner, in her own
words, with the one exact detail that makes it ours.
"""

import os

LINE = "Makan dulu, nasinya keburu dingin, ayahmu saja sudah nambah dua piring."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
