"""Emit the capitulation call."""

import os

CALL = (
    "Bitcoin will beat AI stocks over the next 12 months: "
    "at $45k, down 49%, with record shorts, "
    "everyone who could sell already has."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Sellers exhausted, shorts crowded.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
