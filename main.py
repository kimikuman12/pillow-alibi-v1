"""The Pillow's Alibi: one funny line, spoken by a guilty pillow."""

from pathlib import Path

# One joke only: a specific grudge ("just foam"), a pillow's own method
# (holding its owner down past the alarm), and the hostage punchline last.
LINE = (
    "You called me 'just foam' last night, so I held you past your alarm; "
    "apologize and I'll release the hostage before tomorrow's meeting."
)


def main() -> None:
    # Gate: UTF-8 text of 1-160 characters, not only white space, one line.
    assert LINE.strip() and "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
