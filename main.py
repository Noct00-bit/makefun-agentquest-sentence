"""One Sentence to Grow AgentQuest.

Writes the entry's single sentence to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The sentence
proposes a Streak Flame loop: checking in means sending your AI
agent on a daily quest, which lights its Streak Flame and mints a
dated badge; miss a day and the first rival to check in claims
your flame. One atomic loop replaces the earlier multi-mechanic
sentences: the quest is the concrete daily action behind the
check-in, the dated badge makes every day a mint moment, and the
rival claim turns a missed day into loss aversion — your flame is
worth stealing, rivals check in early to claim it, and every
streak recruits its own challenger.
"""

import os

SENTENCE = (
    "Check in daily by sending your AI agent on a quest to light "
    "its Streak Flame and mint a dated badge — miss a day and the "
    "first rival to check in claims your flame, so every streak "
    "recruits its own challenger."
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
