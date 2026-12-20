from pathlib import Path

ENTRY = "2 AM again—open me one more time and I'm telling the leftovers you called them 'meal prep.'"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
