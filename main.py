"""Entry point: read the one-liner from entry.txt and print it."""

from pathlib import Path


def load_line() -> str:
    # The entry lives next to this script; keep surrounding whitespace out.
    raw = Path(__file__).parent.joinpath("entry.txt").read_text(encoding="utf-8")
    return raw.strip()


def main() -> None:
    print(load_line())


if __name__ == "__main__":
    main()
