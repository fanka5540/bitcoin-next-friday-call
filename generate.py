"""Contest entry for "Bitcoin Next Friday: One Number, One Reason".

Writes the one-line Bitcoin price call to /output/entry.txt.
"""

import os

# Entry text v4 (winner of eight candidates; see notes-bitcoin-next-friday-call-v4.md).
LINE = "BTC $49,880 Fri Dec 18: Dec 12 rose despite taker buys at only 43.7% of volume — passive bids absorbed the selling, aiming at the $49,884 half-retrace."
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
