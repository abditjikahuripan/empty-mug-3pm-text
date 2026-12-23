#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text from the mug itself, under 160 characters.

The joke is built from three concrete desk details instead of a generic
"need coffee" plea: the mug has been dry since noon, it has been demoted
to holding pens, and it bargains with the one thing its owner wants at
3 PM -- a 4 PM meeting that feels shorter.
"""
import os

# 149 characters: dry since noon, demoted to pen holder, one bargain.
TEXT = (
    "3pm. Your mug here: empty since noon and now holding pens like "
    "I've been demoted. Refill me before the 4pm meeting and I'll "
    "make it feel 20% shorter."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
