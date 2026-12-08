"""One Sentence to Grow AgentQuest.

Writes the entry's single sentence to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The sentence
proposes 5-person squad streaks: a squad's streak advances only when
at least four members check in each day, and each 30-day finish mints
a shared profile badge frame for all five members. The four-of-five
rule keeps the streak forgiving of one absence while making daily
check-ins a peer-nudged habit, and every completion produces five
badge mints instead of one.
"""

import os

SENTENCE = (
    "Add 5-person squad streaks that advance only when at least four "
    "members check in each day, minting a shared profile badge frame "
    "for all five at each 30-day finish — so teammates nudge each "
    "other daily and one streak creates five mints."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
