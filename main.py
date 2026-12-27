"""Entry: What an Empty Coffee Cup Would Text You at 3 PM.

The joke: a coffee cup, empty since noon, texts its owner at 3 PM
complaining that even the plant got watered before it, and warning
that it will be demoted to a pen holder unless it gets a refill.

Why it lands: the cup is not asking for coffee, it is filing a
grievance. "THE PLANT" in all caps is the punchline — the plant,
an object that does nothing all day, got attention first. The
threat at the end ("pen holder") is the cup accepting its fate
if the refill does not come. The 3 PM timestamp matters too: it is
late enough that the neglect is undeniable, but early enough that
a refill can still save the cup's dignity.
"""

import os

ENTRY = (
    "It's 3 PM. I've been empty since noon. "
    "The plant got watered before me. THE PLANT. "
    "Refill me before I become a pen holder."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the cup's 3 PM text message to ``path``."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
