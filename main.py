#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short DIY recipe that recreates the Dior Sauvage scent at
home from its public notes to /output/entry.txt.

Deterministic, stdlib only, no network, no files read outside this repo.
"""

import os

RECIPE = """DIY SAUVAGE (inspired-by, not the original)
TOP - Calabrian bergamot oil: 12 drops (0.6 ml) - bright citrus opening.
HEART - lavender oil 10 drops (0.5 ml), Sichuan pepper CO2 extract 4 drops (0.2 ml), star anise oil 3 drops (0.15 ml) - peppered floral heart.
BASE - ambroxan 0.10 g (in 1 ml perfumer's alcohol), vanilla absolute 6 drops (0.3 ml) - warm musky drydown.
METHOD: 1. Dissolve ambroxan in the alcohol. 2. Add oils in order: bergamot, lavender, Sichuan pepper, star anise, vanilla. 3. Macerate the concentrate sealed in an amber bottle in the dark for 4 weeks, shaking once a week. 4. Dilute with 10 ml perfumer's alcohol (96%) to about 15% fragrance - an eau de parfum. Rest 48 hours, then filter and bottle.
SAFETY: Patch-test a drop on your inner arm, wait 24 hours. Alcohol is flammable - no flames or sparks, keep away from heat. Mix in a ventilated room. Bergamot is phototoxic - never apply before sun. Store upright, cool and dark, away from children.
"""


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    if os.path.getsize(path) == 0:
        raise SystemExit("entry.txt is empty")


if __name__ == "__main__":
    main()
