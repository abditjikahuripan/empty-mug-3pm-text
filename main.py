#!/usr/bin/env python3
"""Empty Mug 3PM v2 upgrade: the pens are unionizing.

Audit vs v1 ("3pm. Your mug here: empty since noon and now holding
pens like I've been demoted. Refill me before the 4pm meeting and
I'll make it feel 20% shorter."): demoted-to-pen-holder is the
obvious beat and the meeting bargain is a soft landing. v2 keeps the
demotion, escalates it into a labor dispute (pens unionizing), and
ends on a threat with a deadline ("or we walk out together")
instead of a bargain — twist in the last four words, punchier.
143/160 chars, one text.
"""
import os

TEXT = (
    "3pm. Your mug: empty since noon, demoted to pen holder, and the "
    "pens are unionizing. Refill me before the 4pm meeting, or we "
    "walk out together."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
