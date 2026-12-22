"""Write one line upgrading a plain egg into a seriously better breakfast."""

import re
from pathlib import Path

LINE = (
    "Fry one egg in a spoon of chili crisp, spooning the hot oil over "
    "the whites until lacy-crisp, then slide it onto buttered toast."
)


def main() -> None:
    if "\n" in LINE or len(LINE) >= 180:
        raise ValueError("entry must be one line under 180 characters")
    if re.search(r"https?://|www\.|#\w", LINE, re.IGNORECASE):
        raise ValueError("entry must not contain a URL or hashtag")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
