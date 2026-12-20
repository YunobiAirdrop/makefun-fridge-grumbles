import os
from pathlib import Path

SENTENCE = "2:08 a.m., Jon: visit 7 tonight, you ate Mom's $24 tiramisu in my cold light with a sink fork, whispering 'don't tell.' Mom, it was Jon."
OUTPUT_NAME = "entry.txt"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
