#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Kitchen Perfumery entry text to /output/entry.txt."""
import os

TEXT = """Dawn Balcony — my Libre-inspired 10 g spray (original, not YSL's formula)
Use a 0.01 g scale, vial, pipettes, 10 ml spray bottle; notes are oils/absolutes.
TOP: mandarin 0.26 g, lavender 0.24 g, petitgrain 0.14 g, blackcurrant bud 0.03 g.
HEART: orange blossom 0.26 g, lavender 0.18 g, jasmine 0.16 g.
BASE: vanilla 0.16 g, cedarwood 0.11 g, white musk 0.10 g, ambergris accord 0.06 g.
Perfumer's alcohol 8.30 g (total 10.00 g).
1) Tare vial; add base, heart, then top, weighing each. Swirl 20 seconds.
2) Add alcohol, cap, shake 30 seconds; pour into spray bottle.
3) Macerate 14 days in darkness: shake daily for 7 days, then leave undisturbed; rest final 48 hours.
Patch test: spray inside elbow, wait 24 hours; do not use if red or itchy. Avoid eyes, broken skin, flames.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
