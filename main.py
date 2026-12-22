"""Write one line upgrading a plain egg into a seriously better breakfast."""

from pathlib import Path

LINE = (
    "Fry one egg in chili crisp and serve it on buttered toast "
    "for crisp edges, a runny yolk, and spicy sauce in every bite."
)


def main() -> None:
    if "\n" in LINE or len(LINE) >= 180:
        raise ValueError("entry must be one line under 180 characters")
    if "http" in LINE.lower() or "www." in LINE.lower() or "#" in LINE:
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
