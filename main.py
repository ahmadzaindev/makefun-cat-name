"""Your Cat's Name and Why It's Called That: One Line.

One line, at most 280 characters: a cat's name and why it is called
that. Candidates are scored on the brief's weights: the name and its
reason in a single line, a story rooted in a look, habit, place or
accident, one specific cat the reader can see, a line that lands in
five seconds, and short honesty over long invention.
"""

import os

GATE_MIN, GATE_MAX = 1, 280

CANDIDATES = [
    "His name is Invoice, because he arrived in a delivery box, "
    "claimed it as his office, and charges us one tuna a day to "
    "sit in it.",
    "We call her Wi-Fi because she sleeps on the warm router, "
    "appears when it blinks, and vanishes the moment guests arrive.",
    "His name is Chairman, because every meeting in this house "
    "starts when he sits on the keyboard and ends when he leaves.",
    "Her name is Biscuit, because she was found asleep in the flour "
    "tin, dusted white, still kneading the air.",
    "We call him Siren because at 3 a.m. he announces, at full "
    "volume, that his bowl has been empty for nine minutes.",
    "His name is Patch, because the white spot on his back is "
    "shaped exactly like the hole he chewed in the sofa.",
    "Her name is Monday, because she ignores everyone all week and "
    "only wants love when we are already late.",
    "We call him Tax, because he takes a small cut of every meal "
    "and cannot be negotiated with.",
    "Her name is Deadline, because she only appears at midnight, "
    "sits on the exact page I need, and leaves at dawn.",
    "His name is Landlord, because he inspects every room at 6 "
    "a.m., disapproves of the furniture, and collects rent in "
    "head scratches.",
]

# Name plus reason, in the entrant's own words.
NAME_REASON = ("name is", "call her", "call him", "because")
# One specific cat: a habit, a place, an accident of fate.
SPECIFIC = ("delivery box", "router", "keyboard", "flour tin", "3 a.m.",
            "sofa", "tuna", "bowl", "guests arrive", "already late",
            "his office", "claimed it")
# Names heard a hundred times carry no story of their own.
GENERIC_NAME = ("wi-fi", "biscuit", "patch", "fluffy", "whiskers")
# Punch endings: the whole line lands in five seconds.
PUNCH = ("sit in it.", "guests arrive.", "he leaves.", "kneading the air.",
         "nine minutes.", "the sofa.", "already late.", "negotiated with.",
         "leaves at dawn.", "head scratches.")


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in NAME_REASON)  # name and reason
    points += 4 * sum(w in low for w in SPECIFIC)     # this cat, not any cat
    points -= 4 * sum(w in low for w in GENERIC_NAME)  # a name with no story
    if text.endswith(PUNCH):
        points += 7                                   # lands at once
    if "because" in low:
        points += 4                                   # the story behind it
    if "\n" in text:
        points -= 50                                  # one line only
    if len(text) > GATE_MAX:
        points -= 100                                 # hard gate
    points -= abs(len(text) - 110) // 20              # short and honest
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert GATE_MIN <= len(best) <= GATE_MAX, f"gate: {len(best)} chars"
    assert best.strip(), "gate: blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(best)


if __name__ == "__main__":
    main()
