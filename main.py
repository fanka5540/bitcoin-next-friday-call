"""Contest entry for "Bitcoin Next Friday: One Number, One Reason".

Writes the one-line Bitcoin price call to /output/entry.txt.
"""

import os

# Entry text (chosen from three candidates; see round notes).
LINE = "BTC $49,180 next Friday (Dec 18): the $42k capitulation low held, spot is reclaiming $48k, and crowded crash shorts face monthly options expiry."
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
