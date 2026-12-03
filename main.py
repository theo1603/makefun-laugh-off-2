"""One-Line Laugh-Off entry.

Writes one original funny line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``). Python 3.13 standard library only; no network,
no randomness, no input read.
"""

import os

# v2 (revised): the reward is now a concrete trophy, and the punch lands
# as its own short sentence -- a setup beat, then the reveal. Tighter,
# more visual, and the twist ("I spent the day on a plane") hits harder
# than the flat "I was on a plane" after a generic "congratulated me".
LINE = "My smartwatch gave me a trophy for 10,000 steps. I spent the day on a plane."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
