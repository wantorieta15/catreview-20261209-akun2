"""Cat's one-line review: the cat grades its human's life choices.

Fourteen-hour days, zero mice, a promotion stuck on 'coming soon' since
2023, and forty-seven treats eaten. The verdict is dismissal, because the
neighbour across the way feeds the cat better — and she has a lap.
"""

import os

PARTS = [
    "Review: 14-hour days. 0 mice caught.",
    "1 promotion 'coming soon' since 2023.",
    "You ate my treats \u2014 all 47.",
    "Verdict: fired. The neighbour feeds me better, and she has a lap.",
]


SEPARATOR = " "


def build_entry():
    return SEPARATOR.join(PARTS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
