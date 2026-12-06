"""The Worst Sentence in a Code Review.

Writes the single worst sentence you could hear in a code review
to entry.txt in the make.fun output directory.
"""

import os

LINE = (
    "Your variable is called `data_final_v2_REAL`, "
    "so I've decided to simply never touch this file again."
)

MAX_CHARS = 280


def build_entry() -> str:
    """Return the entry text, exactly one line plus a trailing newline."""
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    return text + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
