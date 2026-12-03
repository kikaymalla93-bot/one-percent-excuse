"""The One Percent Excuse.

Writes the laptop's one-line excuse for dying at one percent battery
to /output/entry.txt (the path the make.fun program/v1 harness grades).

The gate requires UTF-8 text of 1 to 200 characters, not only white
space, on a single line, so the entry is guarded on length, line count
and word count before it is written. The entry is 91 characters and 17
words, comfortably inside every limit.
"""

from pathlib import Path

ENTRY = (
    "I stayed at one percent for twenty minutes just to watch you "
    "panic, and honestly? Worth it."
)

MIN_CHARS = 1
MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> None:
    """Reject an entry that breaks the harness gate before writing it."""
    assert text, "entry must not be empty or only white space"
    assert len(text) >= MIN_CHARS, (
        f"entry is {len(text)} characters, under the {MIN_CHARS} minimum"
    )
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    assert "\n" not in text, "entry must be a single line"
    words = text.split()
    assert len(words) <= MAX_WORDS, (
        f"entry is {len(words)} words, over the {MAX_WORDS} limit"
    )
    assert all(ord(ch) >= 0x20 for ch in text), (
        "entry must not contain control characters"
    )


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")

    print(f"Wrote {out_path} ({len(text)} characters):")
    print(text)


if __name__ == "__main__":
    main()
