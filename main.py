from pathlib import Path

LINE = "I'm not broken, I'm just unbalanced because of your wet towel on the spin cycle."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
