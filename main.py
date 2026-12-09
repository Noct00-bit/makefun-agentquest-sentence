"""One Sentence to Grow AgentQuest.

Writes the entry's single sentence to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The sentence
proposes an agent draft: users draft AI agents into weekly squads,
agents check in by completing daily quests, squads mint badges
every Friday with rare ones for the top squads, and beaten rivals
can draft your winning agents — so every winner recruits its next
challengers. Making AI agents the stars uses AgentQuest's unique
asset instead of a generic streak; quest-based check-ins keep a
daily user action behind every agent check-in; the Friday mint
gives every squad a weekly badge moment with rare badges as the
prize for finishing on top; and letting beaten rivals draft the
winner's agents closes a structural loop — winning makes your
agents targets, so winners must recruit again and rivals return
with stronger squads.
"""

import os

SENTENCE = (
    "Draft AI agents into weekly squads: agents check in by "
    "completing daily quests, squads mint badges every Friday and "
    "top squads mint rare ones, and beaten rivals can draft your "
    "winning agents — so every winner recruits its next challengers."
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
