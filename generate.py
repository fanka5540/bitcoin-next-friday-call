"""One-number Bitcoin call for the make.fun Friday contest.

Writes a single line, at most 160 characters, naming an exact
BTC/USD price for Friday 18 December 2026 and the sharpest
reason behind it, into /output/entry.txt.
"""

import os

CALL = (
    "BTC $49,630 Fri Dec 18: daily ranges compressed "
    "$3,742→$1,346 since Dec 10 as price holds $48.1k; "
    "breaking $48,288 measures the coiled base to $49,634."
)
DESTINATION = "/output/entry.txt"


def emit(text, destination=DESTINATION):
    folder = os.path.dirname(destination)
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def run():
    assert 1 <= len(CALL) <= 160, "call over the 160 cap"
    assert "\n" not in CALL
    emit(CALL)


if __name__ == "__main__":
    run()
