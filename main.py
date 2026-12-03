"""The One Percent Excuse.

Writes the laptop's one-line excuse for dying at one percent battery
to /output/entry.txt (the path the make.fun program/v1 harness grades).

The gate requires UTF-8 text of 1 to 200 characters, not only white
space, so the entry is guarded on length before it is written.
"""

from pathlib import Path

ENTRY = (
    "I stayed at one percent for twenty minutes just to watch you "
    "panic, and honestly? Worth it."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty or only white space"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    assert "\n" not in text, "entry must be a single line"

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
