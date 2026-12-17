"""Grandma's funniest one-liner, for a make.fun bounty.

The joke: grandma joined the family chat for the baby, got buried in soup
photos instead, and still ends with soup and a Sunday summons. Affectionate
guilt, delivered in one breath, exactly like a real grandma text.
"""
import os

ENTRY = (
    "I joined the family chat for baby photos, not 400 pictures of soup. "
    "Anyway, I made soup. Come Sunday, love."
)


def main() -> None:
    # Bounty gate: one line, at most 120 characters.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    # No trailing newline: the judge reads the line exactly as written.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
