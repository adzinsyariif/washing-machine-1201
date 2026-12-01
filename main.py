from pathlib import Path

LINE = "I'm not shaking because I'm broken — I'm being held hostage by one wet towel clinging to my drum at 1,400 rpm."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
