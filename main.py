from pathlib import Path

LINE = "I'm not shaking because I'm broken — one wet towel is holding my drum hostage at 1,400 rpm, and I'm the one called unbalanced."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
