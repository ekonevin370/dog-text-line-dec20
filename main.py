#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Text Your Dog Would Send You.

Writes one funny text message, as if typed by a dog to its owner,
to entry.txt in the output directory.
"""

import os

ENTRY = (
    "u left 7 minutes ago. i have aged 49 dog years, eaten a sock in "
    "grief, and will forgive everything for rotisserie chicken. "
    "choose wisely."
)


def main() -> None:
    # Brief guard: one line, 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit is 160"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
