#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes one line to /output/entry.txt: the line the rice cooker finally
delivers after years on the counter.

Deterministic, stdlib only, no network, no secrets, no input files.
The line is written verbatim, exactly as authored below.
"""

import os

# Reviewed and cleared; the rice cooker's line is untouched.
ENTRY = (
    "You press my button with your elbow, hands full, and I still make "
    "your rice perfect, but someday I will stay on warm and make you cook."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
