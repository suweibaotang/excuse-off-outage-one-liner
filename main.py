"""Print the one-line entry for this micro competition."""

from pathlib import Path


def main() -> None:
    line = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
    print(line)


if __name__ == "__main__":
    main()
