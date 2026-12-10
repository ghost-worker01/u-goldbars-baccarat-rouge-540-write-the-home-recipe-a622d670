#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Writes a single short DIY perfume recipe to /output/entry.txt.
Deterministic: the same fixed text on every run.
"""
import os
import shutil
from pathlib import Path

ENTRY = """BACCARAT ROUGE 540 AT HOME — 50 ml EDP 20%
TOP: saffron 10% 25, jasmine 35. HEART: amberwood oil 40, ambergris 3% 20. BASE: fir balsam 25, cedarwood 25, ambroxan 10% 20, oakmoss 10% 5, ethyl maltol 10% 5. Total: 200 drops = 10 ml (1 drop = 0.05 ml).
Why it works: saffron's leathery spice lifts jasmine; amberwood + ambergris are the glowing mineral-amber spine; fir balsam and cedar ground it; ethyl maltol is the burnt-sugar sweetness.
1. Add base, then heart, then top to a 10 ml amber vial. Swirl 30 s.
2. Macerate 21 days, dark cupboard, 18-22 C, swirl daily.
3. Pour into 40 ml perfumer's alcohol 96% in a 50 ml bottle. Shake 1 min.
4. Rest 7 days, chill 24 h, filter through coffee paper. Wear once paper tests stop changing.
WEAR: 2 sprays on pulse points, lasts 8-12 h. Store dark, cool, away from children.
SAFETY: patch-test 1 drop on your forearm, wait 24 h. Alcohol flammable: no flames, away from heat, ventilate. Oakmoss sensitises skin: 5 drops only, never neat."""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clear only the entries inside /output, never /output itself.
    # Best effort: an item owned by someone else must not kill the run.
    for item in out_dir.iterdir():
        try:
            if item.is_dir() and not item.is_symlink():
                shutil.rmtree(item)
            else:
                item.unlink()
        except OSError:
            continue
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
