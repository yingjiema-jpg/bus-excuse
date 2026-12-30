from pathlib import Path

EXCUSE = (
    "I saw you waving, but I skipped your stop because a toddler in light-up shoes "
    "yanked my yellow stop cord eleven times in two blocks and I couldn’t let "
    "him think he was driving."
)


def main() -> None:
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
