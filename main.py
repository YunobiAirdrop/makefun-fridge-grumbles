"""What the Fridge Grumbles at 2 AM.

Writes the refrigerator's one-line complaint to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
The fridge counts Jon's visits, remembers the price of Mom's
tiramisu, and repeats his whispered plea back as evidence.
"""

import os
from pathlib import Path

COMPLAINT = (
    "2:08 a.m., Jon: visit 7 tonight, you ate Mom's $24 tiramisu "
    "in my cold light with a sink fork, whispering 'don't tell.' "
    "Mom, it was Jon."
)

OUTPUT_NAME = "entry.txt"


def write_complaint() -> Path:
    """Write the complaint line and return where it landed."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    target.write_text(COMPLAINT, encoding="utf-8")
    return target


def main() -> None:
    # One line, no trailing explanation: the fridge has said enough.
    write_complaint()


if __name__ == "__main__":
    main()
