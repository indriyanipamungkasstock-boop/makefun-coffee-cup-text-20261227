#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM — make.fun entry.

Writes one original one-line text message from an empty desk mug
at 3 PM, begging its human for an afternoon refill, to
/output/entry.txt.

The joke: the mug has been empty since noon, and the office plant —
a thing that does nothing all day — got watered before it did. The
mug's dignity is gone, its threat is small and domestic (demotion
to pen holder), and the all-caps "THE PLANT." is the tantrum.
Jealousy, a status wound, and a voice that is unmistakably the mug's.
"""

import os

ENTRY = (
    "It's 3 PM. I've been empty since noon. The plant got watered "
    "before me. THE PLANT. Refill me before I become a pen holder."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
