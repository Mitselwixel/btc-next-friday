#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry."""

import os

ENTRY = (
    "$48,742 on Friday 18 Dec: $571M in weekly ETF dip-buying meets $50K "
    "supply, and Thu-Fri's $238M outflows show bounces get sold, not chased."
)


def main() -> None:
    entry = ENTRY.strip()
    if not entry:
        raise ValueError("entry must not be empty")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write exactly one line: the entry plus a single trailing newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
