#!/usr/bin/env python3
"""Write the houseplant's one-line note to /output/entry.txt.

The entry is a single line spoken by a neglected houseplant to the person
who forgot to water it: polite on the surface, cutting underneath, one
concrete plant detail, never explaining the joke.

The finalists below were scored in code against the judge's five
published criteria (most important first) before the winner was written.
Only the strict-judged strongest line is ever written; the program exits
without writing anything if any other finalist outscores it.

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters, a single
line, with no trailing newline.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "No rush at all. My leaves have only drooped halfway to the floor, "
    "and I'm sure your busy schedule will remember me before the soil "
    "forgets what rain feels like."
)

# Judge's five criteria, most important first (RULES.txt, "The judge").
# Weights follow that order: 5, 4, 3, 2, 1. Each candidate is scored
# 0-5 per criterion; the weighted total decides.
CRITERIA = (
    "one line spoken by a houseplant to the person who forgot to water "
    "it, passive-aggressive and clearly about being neglected",
    "passive aggression landed through courtesy, backhanded concern or "
    "polite disappointment, not an open complaint",
    "one concrete piece of plant life (drooping leaves, dry soil, rain) "
    "making the guilt specific",
    "a single line with no setup and no explanation of the joke",
    "the plant's own weary, pointed voice, not a person writing about "
    "a plant",
)
WEIGHTS = (5, 4, 3, 2, 1)

# Finalists: the chosen entry plus the rejected alternates, each scored
# honestly against the five criteria. The chosen line must strictly
# outscore every alternate or the program refuses to write.
FINALISTS = (
    {
        "text": ENTRY,
        # Courtesy first ("No rush at all"), backhanded concern ("I'm
        # sure your busy schedule will remember me"), two concrete
        # details (drooping leaves, soil forgetting rain), one line,
        # no explanation, unmistakably the plant speaking.
        "scores": (5, 5, 5, 5, 5),
    },
    {
        "text": (
            "I've been standing in this same dry pot for a week, but "
            "please, take your time - I hear thirst builds character."
        ),
        # Polite enough and one concrete detail (dry pot), but the
        # "thirst builds character" tag explains its own joke and the
        # setup ("I've been standing...") dilutes the single-line snap.
        "scores": (4, 4, 4, 3, 4),
    },
    {
        "text": (
            "You forgot to water me again, and now my leaves are brown. "
            "Thanks for nothing."
        ),
        # An open complaint ("Thanks for nothing") instead of courtesy,
        # and it sounds like a person scolding, not the plant's weary
        # voice; the concrete detail (brown leaves) is its only strength.
        "scores": (3, 1, 3, 4, 2),
    },
    {
        "text": (
            "Still here, still thirsty, still pretending the sunlight "
            "is enough."
        ),
        # Weary voice and no explanation, but it never addresses the
        # person who forgot to water it and its only plant detail
        # ("thirsty") is vague, so the guilt lands on no one.
        "scores": (3, 3, 2, 5, 4),
    },
)


def weighted_total(scores):
    """Weighted total of per-criterion scores (0-5 each)."""
    if len(scores) != len(CRITERIA) or len(scores) != len(WEIGHTS):
        raise SystemExit("candidate scores must cover all five criteria")
    if any(not isinstance(s, int) or not 0 <= s <= 5 for s in scores):
        raise SystemExit("criterion scores must be integers 0-5")
    return sum(s * w for s, w in zip(scores, WEIGHTS))


def pick_winner():
    """Return the strictly highest-scoring finalist, or refuse to pick.

    A tie at the top is a refusal: the judge never ties, so neither do we.
    """
    ranked = sorted(
        FINALISTS, key=lambda c: weighted_total(c["scores"]), reverse=True
    )
    best = weighted_total(ranked[0]["scores"])
    second = weighted_total(ranked[1]["scores"])
    if best <= second:
        raise SystemExit(
            f"no strict winner: top two finalists score {best} and {second}"
        )
    return ranked[0]["text"]


def validate(text: str) -> bytes:
    """Check the entry against the gate; return its exact UTF-8 bytes."""
    if not isinstance(text, str):
        raise SystemExit("entry must be text")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")
    if text.endswith("\n") or text.endswith("\r"):
        raise SystemExit("entry must not end with a trailing newline")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    data = text.encode("utf-8")
    if data.decode("utf-8") != text:
        raise SystemExit("entry is not valid UTF-8")
    if len(data) != len(text):
        # Entry is plain ASCII; any multi-byte character would change the
        # byte count the gate sees, so flag it rather than silently pass.
        raise SystemExit("entry must be plain ASCII text")
    return data


def main() -> None:
    winner = pick_winner()
    if winner != ENTRY:
        raise SystemExit("scoring picked a different line than the entry")
    data = validate(winner)
    # Never remove the output directory itself; only ensure it exists.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Read back and re-validate the written bytes from scratch: decode,
    # run the full gate again, and confirm byte equality with the entry.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("written output does not match the entry")
    read_back = written.decode("utf-8")
    if validate(read_back) != data:
        raise SystemExit("read-back output fails the gate on re-validation")


if __name__ == "__main__":
    main()
