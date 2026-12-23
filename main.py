"""Emit the signed-backlog call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "AI clouds hold $2.6 trillion of signed orders; "
    "Bitcoin holds only believers."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Orders signed, believers held.
    assert 1 <= len(CALL) <= 180
    directory = os.path.dirname(OUTPUT)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
