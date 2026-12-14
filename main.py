"""Write one honest excuse for a missed deadline."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I finished the easy 90% on Monday, then spent four days "
    "avoiding the last 10% because it meant asking you the question "
    "I should have asked on Monday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
