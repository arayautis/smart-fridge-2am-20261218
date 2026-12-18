#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one sentence (at most 180 characters) to /output/entry.txt: the
message a smart fridge drops in the family group chat after the fourth
2 AM door opening. One concrete detail (leftover rice, one cold meatball
over the sink), one absurd ceremony (the apology, the whispered pact),
and the punchline saved for the final words.
"""

import os

# The joke is the witness: he thinks the pact is private, but the fridge
# is posting it to the group chat. "Sir, this is the group chat" lands
# last, so the laugh hits at the end of the chat message.
LINE = (
    "Fourth opening, 2:07 AM: he apologized to the leftover rice, ate "
    "one cold meatball over the sink, and whispered 'we never speak of "
    "this' — sir, this is the group chat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
