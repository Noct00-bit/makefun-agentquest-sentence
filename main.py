"""One Sentence to Grow AgentQuest.

Writes the entry's single sentence to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The sentence
proposes duo streaks: every user pairs with a friend or an AI agent,
both partners check in daily to advance the streak, every 7 days
mints matching badges for the pair, and a missed day can be saved
by minting a revive badge. A duo keeps coordination friction low,
the weekly milestone makes mints near-term and repeatable, pairing
with an AI agent removes the cold-start problem of finding a
partner, and revive-by-minting turns a broken streak into mint
demand that protects the check-in habit instead of ending it.
"""

import os

SENTENCE = (
    "Give every user a duo streak with a friend or AI agent: both "
    "check in daily to advance it, every 7 days mints matching "
    "badges for the pair, and a missed day can be saved by minting "
    "a revive badge — so partners pull each other back daily."
)


def validate(sentence: str) -> str:
    """Return ``sentence`` if it passes the entry gate, else raise.

    The gate accepts UTF-8 text of 1 to 240 characters holding one
    sentence, so guard both invariants here: a future edit that
    breaks either one fails loudly at build time instead of
    producing an invalid entry.
    """
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence is {len(sentence)} characters, gate is 1-240")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    return sentence


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(SENTENCE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
