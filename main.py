from pathlib import Path

EXCUSE = (
    "I saw you waving at Tesco at 8:12, but yesterday you called the new tram "
    "'the love of my life,' so I drove past; I don't do rail replacement."
)


def main() -> None:
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
