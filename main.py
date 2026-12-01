"""Placard from 3026: a single-sentence museum wall card for a 2026
household object, written to <output>/entry.txt.

Design: the placard text is one constant, printed verbatim. The object is
a video doorbell: a real 2026 household device whose habits (filming every
visitor, delivery and neighbour's cat, then reporting to a phone its owner
checks while hiding from the door) are specific, true, and quietly absurd
when stated in the flat voice of a gallery label. One sentence, no padding,
no wink. Verified locally: 169 characters, inside the 1-280 gate, and the
same bytes on repeated runs. The output directory comes from
MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

PLACARD = (
    "Video Doorbell, 2026: a doorbell that filmed every visitor, delivery, "
    "and neighbour's cat, then sent the footage to a phone its owner "
    "checked while hiding from the door."
)


def main() -> None:
    # The gate only accepts 1-280 characters of non-whitespace UTF-8 text.
    text = PLACARD.strip()
    assert 1 <= len(text) <= 280, f"placard is {len(text)} chars, gate needs 1-280"
    assert text.strip(), "placard must not be only whitespace"
    assert text.count(".") == 1, "placard must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
