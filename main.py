#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry."""

import os

ENTRY = (
    "$48,742 on Friday 18 Dec: $571M in weekly ETF dip-buying meets $50K "
    "supply, and Thu-Fri's $238M outflows show bounces get sold, not chased."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
