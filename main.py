#!/usr/bin/env python3
"""Write the houseplant's one-line note to /output/entry.txt.

The entry is a single line spoken by a neglected houseplant to the person
who forgot to water it: polite on the surface, cutting underneath, one
concrete plant detail, never explaining the joke.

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


def validate(text: str) -> bytes:
    """Check the entry against the gate; return its exact UTF-8 bytes."""
    if not isinstance(text, str):
        raise SystemExit("entry must be text")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    data = text.encode("utf-8")
    if data.decode("utf-8") != text:
        raise SystemExit("entry is not valid UTF-8")
    return data


def main() -> None:
    data = validate(ENTRY)
    # Never remove the output directory itself; only ensure it exists.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Read back and confirm the written bytes are exactly the entry.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("written output does not match the entry")


if __name__ == "__main__":
    main()
