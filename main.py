"""The router explains itself at exactly ninety-nine percent.

Instead of a technical fault, the router treats the final percent
as structural: remove it and the whole download collapses. That
deadpan, almost architectural excuse turns a familiar frustration
into a tiny lesson the router claims it was teaching all along.
The line stays well under the one-hundred-eighty character cap.
"""

import os

LINE = (
    "Sorry, that last 1% was load-bearing: I dropped it to teach you "
    "the ancient art of restarting from zero, with feeling."
)


def write_entry() -> None:
    """Persist the router's excuse, preferring the output folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as out:
            out.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
