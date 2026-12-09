# SPDX-License-Identifier: MIT
"""Write a one-line Yelp review, as told by a dog, to entry.txt."""

import os
from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Park squirrel still undefeated, belly rubs ended early, "
    "snack was just a pill in cheese: my humans are running a long con."
)


def main() -> None:
    # Gate: one line, at most 200 characters.
    assert "\n" not in REVIEW and len(REVIEW) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
