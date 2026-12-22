from pathlib import Path


TAG: str = (
    "To: You. From: Me. This gift chose me in the store and refused "
    "to explain itself. Merry Christmas. Feed it compliments."
)


def main() -> None:
    assert len(TAG) <= 120, len(TAG)
    output_path: Path = Path(__file__).resolve().parent / "output" / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TAG + "\n", encoding="utf-8")
    print(TAG)
    print(len(TAG))


if __name__ == "__main__":
    main()
