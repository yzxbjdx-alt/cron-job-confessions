#!/usr/bin/env python3
"""Entry for the make.fun Cron Job Confessions contest."""

from pathlib import Path

ENTRY = (
    "Sorry — I set '* * * * *' because I thought the stars were a rating. "
    "43,181 emails later, billing calls me the newsletter."
)


def validate_entry(text: str) -> str:
    """Guard the one-line entry: single line, sane length, anchors intact."""
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("entry is empty")
    if len(cleaned) > 280:
        raise ValueError(f"entry too long: {len(cleaned)} chars")
    for anchor in ("* * * * *", "43,181", "newsletter"):
        if anchor not in cleaned:
            raise ValueError(f"entry lost its anchor: {anchor!r}")
    return cleaned


def main() -> None:
    entry = validate_entry(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
