"""One line for the best perfume in the world.

The claim is proved by a small human scene instead of adjectives:
a hug at eight, and four hours later the scent is still on her coat,
recognisable enough to say a name. No notes, no luxury cliches,
no bare superlative doing the work alone.
"""

import os

LINE = (
    "The world's best perfume: she hugged me at eight; "
    "at midnight, her coat still said my name."
)


def main() -> None:
    # Gate: UTF-8 text, 1-100 characters, not only whitespace.
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
