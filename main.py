#!/usr/bin/env python3
"""The Comment Above the Code — writes the entry to entry.txt.

A developer's honest comment above fragile production code.
One line, 113 characters — Dave still answers the phone.
"""

import os

ENTRY = (
    "// TODO: Dave left in March 2019. This still dials his home "
    "number when payments time out — and he still answers."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
