"""Write one line upgrading a plain egg into a seriously better breakfast.

The single smart addition is chili crisp: frying and basting in its hot
oil gives lacy-crisp whites while the runny yolk becomes the sauce.
"""

import re
from pathlib import Path

LINE = (
    "Fry one egg in a spoon of chili crisp, spooning hot oil over the "
    "whites until lacy-crisp; slide onto buttered toast so the runny "
    "yolk becomes a spicy, crunchy-edged sauce."
)
MAX_CHARS = 180  # stay safely under the 199-character gate


def validate(line: str) -> None:
    """Enforce the brief: one plain-text line, no URLs or hashtags."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) >= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; must be under {MAX_CHARS}")
    if re.search(r"https?://|www\.|#\w", line, re.IGNORECASE):
        raise ValueError("entry must not contain a URL or hashtag")


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
