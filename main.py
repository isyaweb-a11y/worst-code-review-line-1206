"""Write the entry line for The Worst Sentence in a Code Review."""

from pathlib import Path

LINE = (
    "Every time I refresh this pull request, it gains a file, "
    "loses a test, and changes its story."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry line must be between 1 and 280 characters")
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
