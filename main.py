"""Grandma's funniest one-liner, for a make.fun bounty."""
import os

ENTRY = 'I joined the family chat for baby photos, not 400 pictures of soup. Anyway, I made soup. Come Sunday, love.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
