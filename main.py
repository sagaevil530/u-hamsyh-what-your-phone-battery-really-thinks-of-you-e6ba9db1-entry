#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt."""

import os

LINE = (
    "I'm at 3% because you watched a stranger organize his fridge "
    "while your charger enjoyed a quiet evening in the next room."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
