"""Contest entry for "Bitcoin Next Friday: One Number, One Reason".

Writes the one-line Bitcoin price call to /output/entry.txt.
"""

import os

# Entry text v2 (chosen from three candidates; see notes-bitcoin-next-friday-call-v2.md).
LINE = "BTC $49,860 Fri Dec 18: volume is down ~85% from the $42k capitulation and lows rising ($45.6k to $47.6k) — sellers are spent, so price grinds toward $51.1k."
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 160


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
