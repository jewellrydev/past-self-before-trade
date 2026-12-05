#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes the entry line to /output/entry.txt (hardcoded path per the kit contract).
"""

import os

ENTRY = "It's you from tomorrow: cancel that 03:12 market buy of $FROG at $0.0041 \u2014 the dev dumps his 40% at 03:19, and by Friday you're selling your PS5 to pay the electric bill."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
