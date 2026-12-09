"""Your Cat's One-Line Review of Your Life Choices.

The cat files its performance review of the human: the long hours, the
zero mice, the promotion that has been 'coming soon' since 2023, and the
stolen treats. The verdict is termination — the neighbour offers a lap.
"""

import os

TEXT = (
    "Review: 14-hour days. 0 mice caught. "
    "1 promotion 'coming soon' since 2023. "
    "You ate my treats \u2014 all 47. "
    "Verdict: fired. The neighbour feeds me better, and she has a lap."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
