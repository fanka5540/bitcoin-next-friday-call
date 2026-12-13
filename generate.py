"""Contest entry for "Bitcoin Next Friday: One Number, One Reason".

Writes the one-line Bitcoin price call to /output/entry.txt.
"""

import os

# Entry text v3 (winner of six candidates; see notes-bitcoin-next-friday-call-v3.md).
LINE = "BTC $50,180 Fri Dec 18: an ascending triangle — lows $45.6k→$46.9k→$47.6k pressing a flat $48.3k ceiling — breaks up toward $51.1k supply."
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
