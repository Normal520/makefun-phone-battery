"""Write the phone battery's one-line verdict to entry.txt."""

import os
from pathlib import Path

# The battery reports only what it witnessed: the charger stayed in the bag.
ENTRY = (
    "You carried a charger all week, left it in your bag by the door, "
    "and spent my last 3% searching how long 3% lasts."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
