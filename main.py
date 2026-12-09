"""Dropped Cheese, Floor Seasoning — syukuran.

Anchor quoted before first write:
makefun anchor d7b2127a6445e4cbb1709abbf6b94c236236761a round 34660595

Dog logic: dropped cheese is judged purely as a snack delivery
system — no menu, no waiting, seasoned by the floor itself.
The chef and the dog both keep up the polite fiction, which
re-reads the five stars: this was never an accident, it was
the house special, served at floor level for one loyal guest.
"""

import os

REVIEW = (
    "★★★★★ Dropped cheese: no menu, no waiting, perfect floor "
    "seasoning. Chef pretended it was an accident; "
    "I pretended to believe him."
)


def check_gate(text):
    """Gate: UTF-8 text, 1-200 characters, one line, not blank.

    Five stars are the joke: the floor outranks the kitchen
    because the cheese arrived instantly and already seasoned.
    """
    if not 1 <= len(text) <= 200:
        return False
    if "\n" in text or text != text.strip():
        return False
    return bool(text.strip())


def main():
    assert check_gate(REVIEW), len(REVIEW)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
