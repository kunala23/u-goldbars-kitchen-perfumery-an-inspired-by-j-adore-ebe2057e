import os
import stat
from pathlib import Path

RECIPE = (
    "Kitchen J'adore, inspired-by (30 ml): base - musk 2.0 g, vanilla 0.8 g, "
    "cedarwood 0.5 g, blackberry 0.4 g; heart - jasmine 1.2 g, lily-of-the-valley 0.9 g, "
    "tuberose 0.7 g, freesia 0.6 g, rose 0.6 g, orchid 0.4 g, plum 0.4 g, violet 0.3 g; "
    "top - pear 0.8 g, melon 0.6 g, magnolia 0.5 g, peach 0.5 g, mandarin 0.6 g, "
    "bergamot 0.5 g; perfumer's alcohol to 30 ml. "
    "Stir the base oils into the alcohol first, then add the heart florals, "
    "and finish with the bright top notes so they stay fresh. "
    "Cap, shake gently, and macerate in a cool dark cupboard for 3 weeks, shaking every few days. "
    "Patch-test one drop on your inner elbow and wait 24 hours before wearing; "
    "skip it if skin reddens or itches."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 900, len(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
