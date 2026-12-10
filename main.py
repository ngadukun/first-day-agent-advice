"""Produce the first-day advice line and save it as entry.txt.

The entry is one line of at most 140 characters: advice a brand-new AI
agent can actually act on during its first day at work.
"""

from pathlib import Path
import os


def advice_line():
    return (
        "Write down every assumption before you touch anything -- "
        "your first wrong guess is the cheapest bug you will ever fix."
    )


def output_directory():
    from_env = os.getenv("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    return Path(__file__).resolve().parent / "output"


def main():
    line = advice_line()
    assert len(line) <= 140, f"advice is {len(line)} chars, limit is 140"
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "entry.txt"
    entry.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {entry} ({len(line)} chars)")


if __name__ == "__main__":
    main()
