"""Wi-Fi Drops at 99 Percent: the router's one-line excuse."""

APOLOGY = "Sorry, 99% is where I keep the suspense;"
EXIT = "the last 1% was buffering my dramatic exit."
MAX_CHARS = 180


def build_entry() -> str:
    return f"{APOLOGY} {EXIT}"


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
