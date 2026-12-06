"""The worst sentence in a code review, as a one-line entry.

This program writes a single line — the worst sentence someone could
hear in a code review — to entry.txt in the output directory given by
MAKEFUN_OUTPUT_DIR. The line is written exactly as-is, with no trailing
newline, so the entry is judged on the sentence alone.

The sentence is a reviewer's confession: an approval given without
reading the diff, earned only by nice variable names. It is the kind of
line that makes the author wonder whether anyone looked at the code at
all, which is exactly why it stings in a review.
"""

import os

LINE = "LGTM, but I didn't actually read it — I just liked the variable names."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
