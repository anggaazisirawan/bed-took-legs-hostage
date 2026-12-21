"""Snooze negotiation, conducted from under the blanket.

The alarm is treated as a negotiator; the bed, regrettably,
has already taken hostages.
"""

import os

PLEA = (
    "Five more minutes, please: the bed has taken my legs hostage "
    "and is demanding silence as ransom."
)


def deliver():
    if len(PLEA) > 200:
        raise SystemExit("plea runs long")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PLEA + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read().rstrip("\n") == PLEA
    print("ransom note delivered:", len(PLEA), "chars, blanket retained")


if __name__ == "__main__":
    deliver()
