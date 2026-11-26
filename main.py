"""Write the competition entry to entry.txt.

The entry is a single comment line left above a piece of payment
code that nobody dares to touch. It stays exactly as written:
no trailing newline, no extra whitespace.
"""

import os

# No trailing newline on purpose: the entry is the comment itself,
# and anything appended after it would change the character count.
ENTRY_LINE = "// TODO: Dave left in March 2019. This still dials his home number when payments time out — and he still answers."


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    write_entry()
