"""The Router's Alibi — one comedic line, written to /output/entry.txt.

The router's excuse for dropping the connection at the worst possible
moment: the call froze right as its owner said "I quit" — even the
router needed a second to process that.
"""

import os

ENTRY = "Sorry — your call froze right as you said 'I quit'. Even I needed a second to process that."


def main() -> None:
    # The gate accepts 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY[-1] in ".!?", "entry must end with a sentence terminator"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
