"""Write three steps to rescue the top layer of scorched rice to entry.txt."""

import os
from pathlib import Path

LINE = (
    "1. Take the pot off the heat and do not stir. "
    "2. Spoon the pale top layer into a bowl, leaving the scorched bottom behind. "
    "3. Cover the bowl with a towel for five minutes, then fluff gently and serve."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
