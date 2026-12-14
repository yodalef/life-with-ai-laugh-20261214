"""Emit one kitchen-sized observation about living alongside an assistant."""

import os
from pathlib import Path


MAXIMUM_CHARACTERS = 140
# The joke stays comfortably inside the gate while leaving room to breathe.
KITCHEN_CONFESSION = (
    "Since my AI started remembering everything, I announce 'just one biscuit' "
    "to the empty kitchen, in case it is ever called as a witness."
)


def destination() -> Path:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    if not 1 <= len(KITCHEN_CONFESSION) <= MAXIMUM_CHARACTERS:
        raise ValueError("The confession escaped its character allowance.")
    destination().write_text(KITCHEN_CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
