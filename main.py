#!/usr/bin/env python3
"""Write an original inspired-by perfume recipe to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """Golden Orchard Hour - original, inspired by J'adore's public notes, not its formula. One 10 ml spray; fragrance/essential oils, in drops.
Top: pear 2, melon 1, magnolia 2, peach 2, mandarin 2, bergamot 1.
Heart: jasmine 4, lily-of-the-valley 2, tuberose 3, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Base: musk 4, vanilla 3, cedar 2, blackberry 1. Carrier: 8 ml perfumer's alcohol.
Method: Add the base oils to the bottle and swirl, then the heart oils and swirl again. Add the top oils last, pour in the alcohol, cap, and shake for 30 seconds.
Macerate 3 weeks in a dark cupboard, shaking every few days, until the alcohol edge softens into the jasmine-musk core.
Patch test on your inner elbow; wait 24 hours, and stop if it itches or reddens. Keep away from eyes and broken skin.
Juicy fruit opens, creamy white flowers bloom, then warm musk-vanilla-cedar lingers with a berry glint."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 900, len(text)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path(os.getcwd()) / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
