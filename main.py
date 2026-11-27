"""The Moon Finally Answers Back - make.fun entry.

Writes a single line of text (97 characters) to /output/entry.txt:
the Moon answering at last the wishes, howls and late-night
promises of everyone staring up at it.

The line: the Moon kept its side of the bargain - it stayed full
forever - and the wisher is still texting their ex. A comeback
in one read, in the Moon's own wry, old, a little tired voice.
The setup is the broken promise; the punchline is the Moon still
being here, watching. The turn lands before the line ends.

Deterministic: no network, no environment, no files outside this
repository. The output is byte-identical on every run.
"""

import os

# Two sentences, joined with one space: the setup (the promise)
# and the punchline (the Moon still here, the ex still texted).
# Splitting them keeps the turn visible in the code without
# changing a single character of the submitted line.
SETUP = "You promised you'd change if I stayed full forever."
PUNCHLINE = "I'm still here. You're still texting your ex."
ENTRY = SETUP + " " + PUNCHLINE

# An empty MAKEFUN_OUTPUT_DIR would make makedirs fail on "", so
# fall back to /output whenever it is unset or empty.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Self-check against the competition gate: 1-240 characters,
    # UTF-8 text, not only whitespace, single line.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) == 97, "entry must be exactly 97 characters"
    ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back check: what landed on disk must be byte-identical
    # to the validated entry, so a silent write fault cannot pass.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "output differs from entry"
    assert len(written) == len(ENTRY), "output byte length changed"

    print(f"characters: {len(ENTRY)}")
    print(f"bytes written: {len(written)}")
    print(ENTRY)


if __name__ == "__main__":
    main()
