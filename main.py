"""Write three steps to rescue the top layer of scorched rice to entry.txt."""

import os
from pathlib import Path

LINE = (
    "1. Off the heat, lid on, never stir — stirring drags the scorch upward. "
    "2. Spoon only the pale top layer into a warm bowl, leaving every browned grain behind. "
    "3. Lay a bread slice on top, cover 5 minutes to soak up smoke, then fluff gently."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
