#!/usr/bin/env python3
"""Write exactly one short excuse for sleeping through an alarm.

The joke is built like a half-asleep confession: a believable cause
(the cat chose the phone as a bed), a precise detail (the 7 a.m. alarm,
twenty minutes of buzzing), and a visual payoff at the very end.
Keeping the payoff last lets the line land in a single breath, and
keeping it under the 140-character gate leaves no wasted words.
"""

import os
from pathlib import Path

# Final excuse, tightened after a read-aloud pass: "asleep" beats
# "sleeping", the 7 a.m. / 20 minutes details make the lie feel
# specific, and "politely" gives the alarm a personality right
# before the payoff lands on the last two words.
EXCUSE = (
    "Sorry, my cat was asleep on my phone, so my 7 a.m. alarm "
    "spent 20 minutes politely buzzing her butt."
)


def output_path() -> Path:
    """Return where the entry text belongs.

    The grader reads /output/entry.txt. MAKEFUN_OUTPUT_DIR, when set,
    overrides the directory so the same program can be tested locally
    without touching the grader's path.
    """
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    # Gate checks, mirrored locally so a bad edit fails loudly here
    # instead of silently scoring zero in the sandbox.
    assert line, "excuse must not be empty"
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 140, f"excuse is {len(line)} characters"

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
