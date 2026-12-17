"""Midnight text from a pillow that has been flipped too often."""
import os
from pathlib import Path

TEXT = (
    "It's midnight. You've flipped me six times; pick a side, "
    "I'm a pillow, not a rotisserie chicken."
)
CHAR_LIMIT = 140  # short enough for a midnight text


def write_entry() -> str:
    assert len(TEXT) <= CHAR_LIMIT and TEXT.endswith(".")
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
